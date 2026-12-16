#!/usr/bin/env python3
"""BS-002 §7 stage 0 b (O0) and d: N=1 closed-loop success on LIBERO-10 and time per simulation step.

Each policy runs in its own official LIBERO setting (common.py): 10 tasks × the 50 fixed initial
states × 1 seed = 500 episodes. Every episode records success, steps, policy calls, the mean time of
env.step (simulation + rendering, stage 0 d) and the time spent in the policy.
Writes episodes.csv and summary.json (per-task success, which stage0.sh uses for G and for c's tasks).

  python eval_libero.py --policy smolvla --out /out
  python eval_libero.py --policy pi05 --out /out
"""
import argparse
import csv
import datetime as dt
import json
import sys
import time
from pathlib import Path

import numpy as np

import common


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--policy", choices=["smolvla", "pi05"], required=True)
    ap.add_argument("--seed", type=int, default=None, help="default: the policy's official seed (common.py)")
    ap.add_argument("--tasks", default="all", help="'all' or comma-separated task indices")
    ap.add_argument("--episodes-per-task", type=int, default=50)
    ap.add_argument("--n-action-steps", type=int, default=0, help="smolvla only; 0 = the checkpoint's config.json")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    seed = common.OFFICIAL_SEED[args.policy] if args.seed is None else args.seed
    np.random.seed(seed)
    if args.policy == "smolvla":
        import torch
        torch.manual_seed(seed)
        pol = common.SmolVLA(n_action_steps=args.n_action_steps or None)
    else:
        pol = common.Pi05()

    bench = common.suite()
    ids = range(bench.get_num_tasks()) if args.tasks == "all" else [int(x) for x in args.tasks.split(",")]
    rows, per_task, t_start = [], {}, time.time()
    for i in ids:
        task = bench.get_task(i)
        env = common.make_env(bench, i, seed)
        inits = bench.get_task_init_states(i)
        for k in range(min(args.episodes_per_task, len(inits))):
            r = common.run_episode(pol, env, inits[k], task.language)
            rows.append({"task_id": i, "task": task.name, "init_state": k, "seed": seed, **r,
                         "success_criterion": common.SUCCESS_CRITERION, "failure_code": ""})
        env.close()
        done = [r for r in rows if r["task_id"] == i]
        per_task[str(i)] = {"name": task.name, "n": len(done), "success": sum(r["success"] for r in done) / len(done)}
        print(f"task {i} {task.name}: {per_task[str(i)]['success']:.2f} ({len(done)})", flush=True)

    keys = ["task_id", "task", "init_state", "seed", "success", "steps", "policy_calls", "sim_step_ms", "policy_s",
            "success_criterion", "failure_code"]
    with open(args.out / "episodes.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)
    steps = sum(r["steps"] for r in rows)
    summary = {"policy": args.policy, "describe": pol.describe(), "seed": seed, "suite": common.SUITE,
               "max_steps": common.MAX_STEPS, "wait_steps": common.WAIT_STEPS, "resolution": common.RES,
               "success_criterion": common.SUCCESS_CRITERION, "episodes": len(rows),
               "success": sum(r["success"] for r in rows) / len(rows), "tasks": per_task,
               "sim_step_ms_mean": float(sum(r["sim_step_ms"] * r["steps"] for r in rows) / steps),
               "policy_s_per_call": float(sum(r["policy_s"] for r in rows) / max(1, sum(r["policy_calls"] for r in rows))),
               "wall_s": round(time.time() - t_start, 1),
               "finished": dt.datetime.now().astimezone().isoformat(timespec="seconds")}
    (args.out / "summary.json").write_text(json.dumps(summary, indent=2))
    print(f"success {summary['success']:.3f} over {len(rows)} episodes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
