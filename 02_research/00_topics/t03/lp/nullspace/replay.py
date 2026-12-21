"""(c) CPU replay: does the stale OSC null-space target change the motion of a fixed action
sequence? Pre-registered in README.md of this folder. No policy, no RLinf, no GPU.

For each task, trial 0, env seed 0, the LIBERO-Plus env is built without cameras and run as
RLinf's reset does (env.reset(); set_init_state(init[0]); 15 steps of zero action with the
gripper open), then a fixed action sequence of 350 steps, under two conditions:
  N  as now: the null-space target stays what reset set (the perturbed pose for Robot tasks)
  U  sync_null_target() right after set_init_state, before the 15 settling steps
Sequences: Z hold (zero action, gripper open); S scripted delta-EE moves with one grasp.
Per step the joint positions (7) and end-effector position are recorded; the outputs are
N-U differences. N is run twice on control tasks to check that a repeat is identical.

Usage (inside the t03-lp container, CPU):
  python replay.py <spatial_categories.csv> <out_dir> [--only control|robot] [--limit K] [--workers W]
"""
import argparse
import csv
import json
import os
import sys
import time
from multiprocessing import get_context
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from null_target import null_target_gap, sync_null_target  # noqa: E402

SETTLE, STEPS = 15, 350
STEM = "_and_place_it_on_the_plate"


def seq_S():
    """Scripted delta-EE actions (OSC_POSE input in [-1, 1]; gripper -1 open, +1 close)."""
    a = np.zeros((STEPS, 7))
    a[:, 6] = -1
    a[0:50, 0] = 0.3      # forward
    a[50:100, 2] = -0.3   # down
    a[100:120, 6] = 1     # close
    a[120:, 6] = 1
    a[120:170, 2] = 0.3   # up
    a[170:240, 1] = 0.3   # sideways
    a[240:290, 2] = -0.2  # down
    a[290:, 6] = -1       # open
    a[310:350, 2] = 0.3   # up
    return a


def seq_Z():
    a = np.zeros((STEPS, 7))
    a[:, 6] = -1
    return a


SEQS = {"Z": seq_Z(), "S": seq_S()}


def run_one(env, init, sync, actions):
    from_reset = env.reset()  # noqa: F841  (hard reset, rebuilds the robot and its controller)
    env.set_init_state(init)
    gap = null_target_gap(env)[0]
    if sync:
        sync_null_target(env)
    gap_after = null_target_gap(env)[0]
    robot = env.env.robots[0]
    q, ee = [], []
    settle = np.zeros(7)
    settle[6] = -1
    for _ in range(SETTLE):
        obs, *_ = env.step(settle)
    q_settle = np.array(robot._joint_positions, dtype=float)
    for act in actions:
        obs, *_ = env.step(act)
        q.append(np.array(robot._joint_positions, dtype=float))
        ee.append(np.asarray(obs["robot0_eef_pos"], dtype=float))
    return gap, gap_after, q_settle, np.array(q), np.array(ee)


def task_job(args):
    tid, name, category, repeat = args
    from liberoplus.liberoplus import benchmark, get_libero_path
    from liberoplus.liberoplus.envs.env_wrapper import ControlEnv

    t0 = time.time()
    suite = benchmark.get_benchmark_dict()["libero_spatial"]()
    task = suite.get_task(tid)
    root = get_libero_path("bddl_files")
    env = ControlEnv(bddl_file_name=f"{root}/{task.problem_folder}/{task.bddl_file}",
                     use_camera_obs=False, has_offscreen_renderer=False, ignore_done=True)
    env.seed(0)
    init = suite.get_task_init_states(tid)[0]
    rec = {"task_id": tid, "name": name, "category": category,
           "base": name.split(STEM)[0].replace("pick_up_the_black_bowl_", ""), "seqs": {}}
    curves = {}
    for s, acts in SEQS.items():
        gN, _, qsN, qN, eN = run_one(env, init, False, acts)
        gU, gU_after, qsU, qU, eU = run_one(env, init, True, acts)
        dq = np.max(np.abs(qN - qU), axis=1)            # per step, max over joints (rad)
        de = np.linalg.norm(eN - eU, axis=1) * 100      # per step (cm)
        r = {"gap_target_rad": round(gN, 4), "gap_after_sync_rad": round(gU_after, 4),
             "dq_settle_rad": round(float(np.max(np.abs(qsN - qsU))), 4),
             "dq_max_rad": round(float(dq.max()), 4), "dq_end_rad": round(float(dq[-1]), 4),
             "dee_max_cm": round(float(de.max()), 3), "dee_end_cm": round(float(de[-1]), 3)}
        if repeat:
            _, _, _, qN2, eN2 = run_one(env, init, False, acts)
            r["repeat_dq_max_rad"] = float(np.max(np.abs(qN - qN2)))
            r["repeat_dee_max_cm"] = float(np.max(np.linalg.norm(eN - eN2, axis=1)) * 100)
        rec["seqs"][s] = r
        curves[s] = np.stack([dq, de]).astype(np.float32)
    env.close()
    rec["seconds"] = round(time.time() - t0, 1)
    return rec, curves


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cats")
    ap.add_argument("out")
    ap.add_argument("--only", choices=("control", "robot"))
    ap.add_argument("--limit", type=int)
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    rows = list(csv.DictReader(open(a.cats, newline="")))
    robot = [r for r in rows if r["category"] == "Robot Initial States"]
    control, seen = [], set()
    for r in rows:  # first Light Conditions task of each base task: standard Panda, saved state
        b = r["name"].split(STEM)[0]
        if r["category"] == "Light Conditions" and b not in seen:
            seen.add(b)
            control.append(r)
    jobs = [(int(r["task_id"]), r["name"], r["category"], True) for r in control]
    jobs += [(int(r["task_id"]), r["name"], r["category"], False) for r in robot]
    if a.only == "control":
        jobs = jobs[:len(control)]
    elif a.only == "robot":
        jobs = jobs[len(control):]
    if a.limit:
        jobs = jobs[:a.limit]
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    curves = {}
    with open(out / "replay.jsonl", "w") as f, get_context("spawn").Pool(a.workers) as pool:
        for rec, cv in pool.imap(task_job, jobs):
            f.write(json.dumps(rec) + "\n")
            f.flush()
            for s, arr in cv.items():
                curves[f"{rec['task_id']}_{s}"] = arr
            print(f"{rec['task_id']} {rec['category'][:6]} {rec['seconds']}s", flush=True)
    np.savez_compressed(out / "curves.npz", **curves)  # [dq_rad, dee_cm] x step per task_seq


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "osmesa")
    main()
