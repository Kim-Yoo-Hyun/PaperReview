"""Bounded, evaluation-only BF16 gate. Never replaces a failed reset seed."""
import argparse
import gc
import json
import shutil
import subprocess
import time
from pathlib import Path

from environment import make_env, snapshot, instrument_controller, close_env
from policy import load_policy, predict
from prepare import digest, write_json


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", choices=["smoke", "fp_gate", "explore"], required=True)
    ap.add_argument("--device", choices=["cuda", "cpu"], default="cuda")
    ap.add_argument("--checkpoint", choices=["sft", "rl"], default="sft")
    ap.add_argument("--variant", choices=["bf16", "text_rtn8", "text_rtn4"], default="bf16")
    args = ap.parse_args()
    if args.stage == "explore":
        assert args.checkpoint == "rl" and args.device == "cuda"
    else:
        assert args.variant == "bf16", "The legacy gate remains uncompressed"
    if args.device == "cpu" and args.stage != "smoke":
        raise ValueError("CPU is only a plumbing smoke check; the declared gate uses CUDA.")
    assert Path("/.dockerenv").exists()
    import numpy as np
    import torch
    from PIL import Image

    protocol_file = Path(__file__).with_name("exploration_protocol.json" if args.stage == "explore" else "protocol.json")
    protocol = json.loads(protocol_file.read_text())
    root = Path("/data/results") / (args.stage + ("_cpu" if args.device == "cpu" else "") + ("-rl" if args.checkpoint == "rl" else ""))
    if args.stage == "explore":
        root = Path("/data/results/exploration-v2") / args.variant
    root.mkdir(parents=True, exist_ok=True)
    # Do not overwrite completed or partial runs. Explicit review is required
    # before a fresh attempt so infrastructure failures remain visible.
    report_path = root / "evaluation.json"
    if report_path.exists():
        raise FileExistsError(f"Existing attempt retained: {report_path}")
    frozen = root / "recipe"
    frozen.mkdir()
    for source in Path(__file__).parent.iterdir():
        if source.suffix in {".py", ".json"} or source.name == "Dockerfile":
            shutil.copyfile(source, frozen / source.name)
    started = time.time()
    report = {"stage": args.stage, "device": args.device, "checkpoint": args.checkpoint, "status": "started", "started_unix": started,
              "protocol_sha256": digest(protocol_file), "declared_seeds": protocol[args.stage],
              "recipe_sha256": {p.name: digest(p) for p in sorted(Path(__file__).parent.glob("*.py"))},
              "episodes": [], "scope": "BF16 capability qualification, not compression or efficiency evidence"}
    if args.stage == "explore":
        report.update(variant=args.variant, scope=protocol["scope"])
    budget_s = protocol["run_budget_s"] if args.stage == "explore" else protocol["first_gpu_budget_hours"] * 3600
    try:
        free = int(subprocess.check_output(["nvidia-smi", "--query-gpu=memory.free", "--format=csv,noheader,nounits"]).decode().strip())
        required_free = 24576 if args.device == "cuda" else 8192
        if free < required_free:
            raise RuntimeError(f"Require >={required_free} MiB free before this run; got {free} MiB")
        torch.set_num_threads(4)
        torch.manual_seed(1234)
        torch.backends.cuda.matmul.allow_tf32 = False
        torch.backends.cudnn.allow_tf32 = False
        model_path = Path("/data/model-rl" if args.checkpoint == "rl" else "/data/model")
        report["model_manifest_sha256"] = digest(Path("/data/manifests") / ("model-rl.json" if args.checkpoint == "rl" else "model.json"))
        model, loading = load_policy(model_path=model_path, device=args.device)
        report["loading"] = loading
        if args.stage == "explore":
            from explore import perturb, same_input
            report["perturbation"] = perturb(model, args.variant)
            write_json(report_path, report)
            if args.variant != "bf16":
                baseline = root.parent / "bf16"
                baseline_report = json.loads((baseline / "evaluation.json").read_text())
                assert baseline_report["status"] == "completed" and baseline_report["completed"] == len(protocol["explore"])
                diagnostic = root / "same_input"
                diagnostic.mkdir()
                report["same_input"] = same_input(model, baseline, diagnostic)
        for seed in protocol[args.stage]:
            if time.time() - started > budget_s:
                report["status"] = "time_budget_exhausted"
                break
            episode = {"seed": seed, "reset_attempts": [], "controller": [], "chunks": [], "status": "started"}
            report["episodes"].append(episode)
            env = None
            begin = time.time()
            try:
                env, cfg = make_env(seed, episode["reset_attempts"])
                obs, _ = env.reset(env_seeds=[seed])
                episode["initial"] = snapshot(env, obs)
                episode["config"] = cfg
                Image.fromarray(obs["main_images"][0].numpy()).save(root / f"{seed}-initial.png")
                counter = instrument_controller(env, episode["controller"])
                for chunk in range(protocol["max_action_waypoints"] // protocol["execute"]):
                    if args.device == "cuda":
                        torch.cuda.synchronize()
                    t = time.time()
                    actions, _ = predict(model, obs)
                    if args.device == "cuda":
                        torch.cuda.synchronize()
                    infer_seconds = time.time() - t
                    raw = actions.numpy()
                    np.savez_compressed(root / f"{seed}-chunk{chunk:02d}.npz",
                                        image=obs["main_images"].numpy(), state=obs["states"].numpy(),
                                        instruction=np.array(obs["task_descriptions"]), actions=raw)
                    physics_before = counter.steps
                    obs, _, term, trunc, info = env.step(raw, auto_reset=False)
                    current = snapshot(env, obs)
                    episode["chunks"].append({"chunk": chunk, "infer_s": infer_seconds,
                                               "physics_steps": counter.steps - physics_before,
                                               "terminated": bool(term.item()), "truncated": bool(trunc.item()),
                                               "state": current})
                    if bool(term.item()) or bool(trunc.item()):
                        break
                episode.update(status="completed", success=bool(snapshot(env, obs)["native_success"]),
                               physics_steps=counter.steps,
                               controller_failures=sum(r["status"] == "fail" for r in episode["controller"]))
                Image.fromarray(obs["main_images"][0].numpy()).save(root / f"{seed}-final.png")
            except BaseException as exc:
                episode.update(status="infrastructure_failure", error=f"{type(exc).__name__}: {exc}")
                raise
            finally:
                episode["elapsed_s"] = time.time() - begin
                write_json(report_path, report)
                close_env(env)
                del env
                gc.collect()
            print(json.dumps({"seed": seed, "success": episode["success"],
                              "chunks": len(episode["chunks"]), "elapsed_s": episode["elapsed_s"]}), flush=True)
        else:
            report["status"] = "completed"
        completed = [r for r in report["episodes"] if r["status"] == "completed"]
        successes = sum(r["success"] for r in completed)
        report.update(completed=len(completed), successes=successes,
                      declared_denominator=len(protocol[args.stage]))
        if args.stage == "fp_gate":
            report["gate_passed"] = len(completed) == 30 and successes >= protocol["fp_gate_min_success"]
    except BaseException as exc:
        report.update(status="incomplete", error=f"{type(exc).__name__}: {exc}")
        raise
    finally:
        report["elapsed_s"] = time.time() - started
        write_json(report_path, report)
        print(json.dumps({k: v for k, v in report.items() if k in {"status", "successes", "completed", "gate_passed", "elapsed_s"}}), flush=True)


if __name__ == "__main__":
    main()
