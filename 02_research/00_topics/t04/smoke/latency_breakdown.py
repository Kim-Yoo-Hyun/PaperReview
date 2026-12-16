#!/usr/bin/env python3
"""t04 exploratory measurement (NOT pre-registered; written 2026-12-16 after stage 0 a stopped, before
it ran). It does not change the t04 verdict; the result is information for the real-time node (T2-B).

Where does SmolVLA's per-call fixed cost come from, and how much is left under compilation?
Same observation as latency.py (LIBERO-10 task 0, initial state 0, after the 10 no-op steps), batch 1,
the same `candidates` path (VLM prefix once, N noises through the expert), RTX 5090.

1. eager: each call split into stages with torch.cuda.synchronize() between them
   - pre:     flip/to-tensor, the checkpoint's preprocessor (rename, normalize, tokenizer, device),
              prepare_images (resize with pad, scale) and prepare_state
   - prefix:  embed_prefix + the VLM forward that fills the KV cache (batch 1)
   - denoise: repeat the cache N times, draw noise, the 10 flow steps through the action expert
   - post:    trim to the action dim, the checkpoint's postprocessor (unnormalize), copy to host
   plus a torch.profiler pass at N=1: CUDA kernels per call and their summed GPU time.
2. compiled: the same stages with prefix and denoise each wrapped in torch.compile
   (mode "reduce-overhead", i.e. CUDA graphs; one compile per N). pre and post stay eager.
   A fixed-noise check compares compiled and eager chunks (max |diff| after unnormalization).
For each (mode, N): warm-up, then 200 timed calls; p50/p95 per stage and of the total.
Writes breakdown.json and breakdown_calls.csv.

  python latency_breakdown.py --out /out --n 1,16,32
"""
import argparse
import csv
import json
import sys
import time
from pathlib import Path

import numpy as np

import common


def pct(xs, q):
    return float(np.percentile(np.asarray(xs) * 1e3, q))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--n", default="1,16,32")
    ap.add_argument("--calls", type=int, default=200)
    ap.add_argument("--warmup", type=int, default=10)
    ap.add_argument("--compile-mode", default="reduce-overhead")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    import torch
    from lerobot.policies.smolvla.modeling_smolvla import make_att_2d_masks

    seed = common.OFFICIAL_SEED["smolvla"]
    np.random.seed(seed)
    torch.manual_seed(seed)
    bench = common.suite()
    task = bench.get_task(0)
    env = common.make_env(bench, 0, seed)
    obs = common.start_episode(env, bench.get_task_init_states(0)[0])
    env.close()

    sv = common.SmolVLA()
    pol, model = sv.policy, sv.policy.model
    cfg = model.config
    sync = torch.cuda.synchronize

    def pre():
        b = pol._prepare_batch(sv.pre(sv.batch(obs, task.language)))
        images, img_masks = pol.prepare_images(b)
        st = pol.prepare_state(b)
        return images, img_masks, b["observation.language.tokens"], b["observation.language.attention_mask"], st

    def prefix(images, img_masks, lt, lm, st):
        embs, pad, att = model.embed_prefix(images, img_masks, lt, lm, state=st)
        _, kv = model.vlm_with_expert.forward(
            attention_mask=make_att_2d_masks(pad, att), position_ids=torch.cumsum(pad, dim=1) - 1,
            past_key_values=None, inputs_embeds=[embs, None], use_cache=cfg.use_cache, fill_kv_cache=True)
        return pad, kv

    def make_denoise(n):
        def denoise(pad, kv, noise):
            kv = {i: {k: v.repeat_interleave(n, dim=0) for k, v in layer.items()} for i, layer in kv.items()}
            pad = pad.repeat_interleave(n, dim=0)
            x = noise
            dt = -1.0 / cfg.num_steps
            for step in range(cfg.num_steps):
                t = torch.full((n,), 1.0 + step * dt, dtype=torch.float32, device=noise.device)
                x = x + dt * model.denoise_step(x_t=x, prefix_pad_masks=pad, past_key_values=kv, timestep=t)
            return x
        return denoise

    def post(x):
        x = x[:, :, : pol.config.action_feature.shape[0]]
        return sv.post(x).to("cpu").float().numpy()

    def one_call(n, prefix_fn, denoise_fn, noise=None, mark=None):
        """One timed call; returns (chunks, {stage: seconds})."""
        t = {}
        sync(); t0 = time.perf_counter()
        if mark:
            mark()
        inp = pre(); sync(); t1 = time.perf_counter()
        pad, kv = prefix_fn(*inp); sync(); t2 = time.perf_counter()
        if noise is None:
            noise = model.sample_noise((n, cfg.chunk_size, cfg.max_action_dim), inp[4].device)
        x = denoise_fn(pad, kv, noise); sync(); t3 = time.perf_counter()
        out = post(x.clone()); t4 = time.perf_counter()
        t.update(pre=t1 - t0, prefix=t2 - t1, denoise=t3 - t2, post=t4 - t3, total=t4 - t0)
        return out, t

    ns = [int(x) for x in args.n.split(",")]
    result = {"exploratory": True, "pre_registered": False, "seed": seed, "task": task.name,
              "obs": "LIBERO-10 task 0, initial state 0, after 10 no-op steps", "calls": args.calls,
              "warmup": args.warmup, "describe": sv.describe(), "torch": torch.__version__,
              "device": torch.cuda.get_device_name(0), "L_ms_pi05_p95_stage0": 61.54427176224999,
              "modes": {}}
    rows = []

    def measure(mode, n, prefix_fn, denoise_fn, mark=None):
        with torch.inference_mode():
            for _ in range(args.warmup):
                one_call(n, prefix_fn, denoise_fn, mark=mark)
            times = []
            for i in range(args.calls):
                _, t = one_call(n, prefix_fn, denoise_fn, mark=mark)
                times.append(t)
                rows.append({"mode": mode, "n": n, "call": i, **{k: round(v * 1e3, 3) for k, v in t.items()}})
        stages = {k: {"p50_ms": pct([t[k] for t in times], 50), "p95_ms": pct([t[k] for t in times], 95)}
                  for k in ("pre", "prefix", "denoise", "post", "total")}
        result["modes"].setdefault(mode, {})[str(n)] = stages
        print(mode, n, json.dumps({k: round(v["p50_ms"], 1) for k, v in stages.items()}),
              "total p95", round(stages["total"]["p95_ms"], 1), flush=True)

    # 1. eager
    for n in ns:
        measure("eager", n, prefix, make_denoise(n))

    # eager profile at N=1: kernels per call and summed GPU kernel time
    try:
        from torch.profiler import ProfilerActivity, profile
        k = 20
        with torch.inference_mode(), profile(activities=[ProfilerActivity.CPU, ProfilerActivity.CUDA]) as prof:
            for _ in range(k):
                one_call(1, prefix, make_denoise(1))
        kern = [e for e in prof.events() if str(getattr(e, "device_type", "")).endswith("CUDA")]
        gpu_us = sum(e.time_range.elapsed_us() for e in kern)  # device events: kernel/memcpy span
        result["eager_profile_n1"] = {"calls": k, "cuda_events_per_call": len(kern) / k,
                                      "cuda_time_ms_per_call": gpu_us / 1e3 / k}
        print("profile", json.dumps(result["eager_profile_n1"]), flush=True)
    except Exception as e:  # noqa: BLE001 - the profile is optional
        result["eager_profile_n1"] = {"error": repr(e)}
        print("profile failed", repr(e), flush=True)

    # 2. compiled (CUDA graphs); fixed-noise check against eager first
    mark = getattr(torch.compiler, "cudagraph_mark_step_begin", None)
    cprefix = torch.compile(prefix, mode=args.compile_mode, dynamic=False)
    result["compile_mode"] = args.compile_mode
    for n in ns:
        cden = torch.compile(make_denoise(n), mode=args.compile_mode, dynamic=False)
        try:
            with torch.inference_mode():
                t0 = time.perf_counter()
                for _ in range(3):
                    one_call(n, cprefix, cden, mark=mark)
                compile_s = time.perf_counter() - t0
                g = torch.Generator(device="cuda").manual_seed(seed + n)
                noise = torch.randn((n, cfg.chunk_size, cfg.max_action_dim), generator=g, device="cuda")
                a, _ = one_call(n, prefix, make_denoise(n), noise=noise.clone())
                b, _ = one_call(n, cprefix, cden, noise=noise.clone(), mark=mark)
            result.setdefault("compile_check", {})[str(n)] = {
                "first_3_calls_s": round(compile_s, 1), "max_abs_diff": float(np.abs(a - b).max()),
                "max_abs_eager": float(np.abs(a).max())}
            print("compile check", n, json.dumps(result["compile_check"][str(n)]), flush=True)
            measure(f"compiled-{args.compile_mode}", n, cprefix, cden, mark=mark)
        except Exception as e:  # noqa: BLE001 - record and go on to the next N
            result.setdefault("compile_errors", {})[str(n)] = repr(e)[:2000]
            print("compile failed", n, repr(e)[:500], flush=True)

    with open(args.out / "breakdown_calls.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["mode", "n", "call", "pre", "prefix", "denoise", "post", "total"])
        w.writeheader()
        w.writerows(rows)
    (args.out / "breakdown.json").write_text(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
