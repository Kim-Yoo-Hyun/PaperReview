#!/usr/bin/env python3
"""BS-002 §7 stage 0 a (O1): policy-call latency on the RTX 5090, batch 1, preprocessing included.

One real LIBERO-10 observation (task 0, initial state 0, after the 10 no-op steps) is fed repeatedly.
- pi05: client preprocessing (flip, resize with padding to 224) + `policy.infer` (input transforms,
  sampling, output transforms) + host copy, 200 timed calls after warm-up.
  L = its p95.
- smolvla: for each N, `candidates(obs, N)` (checkpoint preprocessing, VLM prefix once, N noises through
  the action expert, unnormalization), 200 timed calls after warm-up, with peak GPU memory.
  N* = the largest N with p95 <= L and peak memory <= 8 GB (computed by stage0.sh from both outputs).
Writes latency.json and latency_calls.csv (every call's time).

  python latency.py --policy pi05 --out /out
  python latency.py --policy smolvla --n 1,2,4,8,16,32 --out /out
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
    ap.add_argument("--policy", choices=["smolvla", "pi05"], required=True)
    ap.add_argument("--n", default="1", help="comma-separated candidate counts (smolvla)")
    ap.add_argument("--calls", type=int, default=200)
    ap.add_argument("--warmup", type=int, default=10)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    seed = common.OFFICIAL_SEED[args.policy]
    np.random.seed(seed)
    bench = common.suite()
    task = bench.get_task(0)
    env = common.make_env(bench, 0, seed)
    obs = common.start_episode(env, bench.get_task_init_states(0)[0])

    rows, result = [], {"policy": args.policy, "seed": seed, "task": task.name, "calls": args.calls,
                        "warmup": args.warmup, "obs": "LIBERO-10 task 0, initial state 0, after 10 no-op steps"}
    if args.policy == "pi05":
        pol = common.Pi05()
        result["describe"] = pol.describe()
        el = pol.element(obs, task.language)
        for _ in range(args.warmup):
            pol.policy.infer(el)
        ts = []
        for i in range(args.calls):
            t0 = time.perf_counter()
            el = pol.element(obs, task.language)  # flip + resize with padding: the client's preprocessing
            out = pol.policy.infer(el)
            np.asarray(out["actions"])  # host copy, as the client receives it
            ts.append(time.perf_counter() - t0)
            rows.append({"n": 1, "call": i, "ms": round(ts[-1] * 1e3, 3)})
        result["per_n"] = {"1": {"p50_ms": pct(ts, 50), "p95_ms": pct(ts, 95), "mean_ms": float(np.mean(ts) * 1e3)}}
        try:
            import jax
            stats = jax.local_devices()[0].memory_stats() or {}
            result["per_n"]["1"]["peak_gpu_bytes"] = stats.get("peak_bytes_in_use")
        except Exception as e:  # noqa: BLE001 - memory stats are optional on some backends
            result["per_n"]["1"]["peak_gpu_bytes_error"] = repr(e)
    else:
        import torch
        torch.manual_seed(seed)
        pol = common.SmolVLA()
        result["describe"] = pol.describe()
        result["per_n"] = {}
        for n in [int(x) for x in args.n.split(",")]:
            for _ in range(args.warmup):
                pol.candidates(obs, task.language, n)
            torch.cuda.synchronize()
            torch.cuda.reset_peak_memory_stats()
            ts = []
            for i in range(args.calls):
                t0 = time.perf_counter()
                pol.candidates(obs, task.language, n)  # returns host numpy: includes the device sync
                ts.append(time.perf_counter() - t0)
                rows.append({"n": n, "call": i, "ms": round(ts[-1] * 1e3, 3)})
            result["per_n"][str(n)] = {"p50_ms": pct(ts, 50), "p95_ms": pct(ts, 95), "mean_ms": float(np.mean(ts) * 1e3),
                                       "peak_gpu_allocated_bytes": torch.cuda.max_memory_allocated(),
                                       "peak_gpu_reserved_bytes": torch.cuda.max_memory_reserved()}
            print(n, json.dumps(result["per_n"][str(n)]), flush=True)
    env.close()
    with open(args.out / "latency_calls.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["n", "call", "ms"])
        w.writeheader()
        w.writerows(rows)
    (args.out / "latency.json").write_text(json.dumps(result, indent=2))
    print(json.dumps(result["per_n"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
