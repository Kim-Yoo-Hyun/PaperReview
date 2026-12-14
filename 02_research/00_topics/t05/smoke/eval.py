#!/usr/bin/env python3
"""Closed-loop evaluation of a fine-tuned SmolVLA in unmodified LIBERO-Object, with the grasp offset.

For every task the 50 fixed LIBERO initial states are run once (500 episodes). Each episode records
success (LIBERO check_success within 280 steps, the LeRobot limit for libero_object) and the state at
the policy's first gripper close: the first step whose gripper command is > 0 for 3 steps in a row,
the same rule render.py uses for t_g. There it stores d = p_grip - p_obj (grip site minus the grasp
object's body origin), in world and object frames, and d·u with the task's u from render.py.
d·u is the same in either frame when u is rotated along. analyze.py turns d·u into k̂.

Observation preprocessing matches convert.py: frames rotated 180°, state = eef pos + axis-angle + finger qpos.

  python eval.py --checkpoint /derived/train/<run>/checkpoints/last/pretrained_model \
      --render-summary /smoke/results/<date>-render-i/summary.json --seed 0 --out /out
"""

from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

MAX_STEPS = 280      # LeRobot TASK_SUITE_MAX_STEPS["libero_object"]
WAIT_STEPS = 10      # LeRobot LiberoEnv num_steps_wait: dummy actions after reset
DUMMY = [0.0] * 6 + [-1.0]
MIN_HOLD = 3         # offset.first_close_step
SUCCESS_CRITERION = "LIBERO check_success() within 280 steps (rlinf-libero 0.1.3)"


def task_meta(render_summary: dict) -> dict:
    """u and the grasp object of each task, as render.py found them in the original demos."""
    out = {}
    for name, t in render_summary["tasks"].items():
        objs = collections.Counter(d["grasp_object"] for d in t["demos"].values())
        obj, n = objs.most_common(1)[0]
        out[name] = {"u": np.asarray(t["u"], float), "grasp_object": obj, "agree": n / sum(objs.values())}
    return out


def policy_inputs(obs: dict, language: str, device: str) -> dict:
    import robosuite.utils.transform_utils as T
    import torch

    def image(key):
        img = np.ascontiguousarray(obs[key][::-1, ::-1])  # 180°, as convert.py stored the training frames
        return torch.from_numpy(img).permute(2, 0, 1)[None].float().div(255).to(device)

    state = np.concatenate([obs["robot0_eef_pos"], T.quat2axisangle(np.asarray(obs["robot0_eef_quat"], float)),
                            obs["robot0_gripper_qpos"]]).astype(np.float32)
    return {"observation.images.image": image("agentview_image"),
            "observation.images.image2": image("robot0_eye_in_hand_image"),
            "observation.state": torch.from_numpy(state)[None].to(device), "task": [language]}


def grasp_record(env, obj: str, u: np.ndarray) -> dict:
    sim = env.env.sim
    p_grip = np.array(sim.data.get_site_xpos(env.env.robots[0].controller.eef_name))
    bid = env.env.obj_body_id[obj]
    p_obj, r_obj = np.array(sim.data.body_xpos[bid]), np.array(sim.data.body_xmat[bid]).reshape(3, 3)
    d = p_grip - p_obj
    d_obj = r_obj.T @ d
    return {"d_u_mm": float(d @ u) * 1e3, **{f"d{a}_mm": float(v) * 1e3 for a, v in zip("xyz", d)},
            **{f"dobj_{a}_mm": float(v) * 1e3 for a, v in zip("xyz", d_obj)}}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--checkpoint", required=True, type=Path, help="…/checkpoints/<step>/pretrained_model")
    ap.add_argument("--render-summary", required=True, type=Path, help="render.py summary.json (u, grasp object)")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--seed", type=int, default=0, help="torch seed (flow-matching noise) and env seed")
    ap.add_argument("--tasks", default="all", help="'all' or comma-separated task indices")
    ap.add_argument("--episodes-per-task", type=int, default=50, help="first N of the 50 fixed initial states")
    # Fixed 2026-12-14 before any evaluation: pr-0915 Table 13 (LIBERO, executed steps before new
    # observations) gives Object 94/94/91/70 for 1/10/30/50; 10 has the best 4-suite mean (82.8).
    ap.add_argument("--n-action-steps", type=int, default=10, help="0 = keep the trained policy's value (50)")
    ap.add_argument("--size", type=int, default=256, help="camera size; must match render.py --size")
    args = ap.parse_args()

    import torch
    from libero.libero import benchmark
    from libero.libero.envs import OffScreenRenderEnv
    from lerobot.policies.factory import make_pre_post_processors
    from lerobot.policies.smolvla.modeling_smolvla import SmolVLAPolicy

    device = "cuda"
    torch.manual_seed(args.seed)
    policy = SmolVLAPolicy.from_pretrained(str(args.checkpoint))
    if args.n_action_steps:
        policy.config.n_action_steps = args.n_action_steps
    policy.to(device).eval()
    pre, post = make_pre_post_processors(policy.config, pretrained_path=str(args.checkpoint),
                                         preprocessor_overrides={"device_processor": {"device": device}})
    meta = task_meta(json.loads(args.render_summary.read_text()))

    bench = benchmark.get_benchmark("libero_object")()
    indices = range(bench.get_num_tasks()) if args.tasks == "all" else [int(x) for x in args.tasks.split(",")]
    rows, per_task = [], {}
    for i in indices:
        task = bench.get_task(i)
        m = meta[task.name]
        env = OffScreenRenderEnv(bddl_file_name=bench.get_task_bddl_file_path(i),
                                 camera_heights=args.size, camera_widths=args.size)
        env.seed(args.seed)
        init_states = bench.get_task_init_states(i)
        for k in range(min(args.episodes_per_task, len(init_states))):
            env.reset()
            obs = env.set_init_state(init_states[k])
            for _ in range(WAIT_STEPS):
                obs, _, _, _ = env.step(DUMMY)
            policy.reset()
            success, steps, run, pending, grasp = False, 0, 0, None, None
            for steps in range(1, MAX_STEPS + 1):
                with torch.inference_mode():
                    action = post(policy.select_action(pre(policy_inputs(obs, task.language, device))))
                a = action.to("cpu").numpy().reshape(-1)
                if grasp is None:
                    if a[-1] > 0:
                        if run == 0:
                            pending = (steps - 1, grasp_record(env, m["grasp_object"], m["u"]))
                        run += 1
                        if run >= MIN_HOLD:
                            grasp = pending
                    else:
                        run = 0
                obs, _, _, _ = env.step(a.tolist())
                if env.check_success():
                    success = True
                    break
            row = {"task_id": i, "task": task.name, "init_state": k, "seed": args.seed, "success": int(success),
                   "steps": steps, "closed": int(grasp is not None),
                   "close_step": grasp[0] if grasp else "", "grasp_object": m["grasp_object"],
                   **({key: round(v, 3) for key, v in grasp[1].items()} if grasp else {}),
                   "success_criterion": SUCCESS_CRITERION, "failure_code": ""}
            rows.append(row)
        env.close()
        done = [r for r in rows if r["task_id"] == i]
        closed = [r["d_u_mm"] for r in done if r["closed"]]
        per_task[task.name] = {"success": sum(r["success"] for r in done) / len(done), "n": len(done),
                               "closed": len(closed), "mean_d_u_mm": float(np.mean(closed)) if closed else None,
                               "grasp_object": m["grasp_object"], "grasp_object_agree": m["agree"]}
        print(f"{task.name}: {json.dumps(per_task[task.name])}", flush=True)

    keys = ["task_id", "task", "init_state", "seed", "success", "steps", "closed", "close_step", "grasp_object",
            "d_u_mm", "dx_mm", "dy_mm", "dz_mm", "dobj_x_mm", "dobj_y_mm", "dobj_z_mm",
            "success_criterion", "failure_code"]
    with open(args.out / "episodes.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)
    weights = args.checkpoint / "model.safetensors"
    summary = {"checkpoint": str(args.checkpoint),
               "model_sha256": hashlib.sha256(weights.read_bytes()).hexdigest(),
               "render_summary": str(args.render_summary), "seed": args.seed, "size": args.size,
               "n_action_steps": policy.config.n_action_steps, "chunk_size": policy.config.chunk_size,
               "max_steps": MAX_STEPS, "wait_steps": WAIT_STEPS, "success_criterion": SUCCESS_CRITERION,
               "episodes": len(rows), "success": sum(r["success"] for r in rows) / len(rows),
               "failure_code_note": "SYSTEMATIC_GRASP_OFFSET is judged per condition in analyze.py",
               "finished": dt.datetime.now().astimezone().isoformat(timespec="seconds"), "tasks": per_task}
    (args.out / "summary.json").write_text(json.dumps(summary, indent=2))
    print(f"success {summary['success']:.3f} over {len(rows)} episodes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
