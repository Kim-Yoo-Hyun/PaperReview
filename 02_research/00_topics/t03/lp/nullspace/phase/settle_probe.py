"""CPU probe, before the two split evaluations (../README.md section 3): where is the arm after
the 15 settling steps, and which of the two stale controller targets took it there?

[observed in code, robosuite 1.4.1] After LIBERO-Plus set_init_state two OSC targets still
belong to the perturbed reset pose: the null-space joint target `initial_joint`, and the goal
orientation `goal_ori` (set_goal keeps the old goal_ori when the orientation action is zero,
controllers/osc.py, and the settling action is zero). ../null_target.sync_null_target (condition
U) resets both, because update_initial_joints also calls reset_goal.
Variants, each: env.reset(); set_init_state(init[0]); change; 15 zero actions (gripper open).
  N none | U both | J only initial_joint | G only the goal (reset_goal)
Exploration only: no policy, no success rate. Every 7th Robot task (50 of 350), trial 0, seed 0.
Usage (t03-lp container, CPU): python settle_probe.py <spatial_categories.csv> <out.json> [workers]
"""
import csv
import json
import os
import statistics as st
import sys
from multiprocessing import get_context

import numpy as np

os.environ.setdefault("MUJOCO_GL", "osmesa")
sys.path.insert(0, "/lp/nullspace")
from null_target import sync_null_target  # noqa: E402


def rot_deg(a, b):
    return float(np.degrees(np.arccos(np.clip((np.trace(a.T @ b) - 1) / 2, -1, 1))))


def job(tid):
    from liberoplus.liberoplus import benchmark, get_libero_path
    from liberoplus.liberoplus.envs.env_wrapper import ControlEnv
    suite = benchmark.get_benchmark_dict()["libero_spatial"]()
    task = suite.get_task(tid)
    env = ControlEnv(bddl_file_name=f"{get_libero_path('bddl_files')}/{task.problem_folder}/{task.bddl_file}",
                     use_camera_obs=False, has_offscreen_renderer=False, ignore_done=True)
    env.seed(0)
    init = suite.get_task_init_states(tid)[0]
    rec = {"task_id": tid}
    for v in "NUJG":
        env.reset()
        env.set_init_state(init)
        r = env.env.robots[0]
        c = r.controller
        q0 = np.array(r._joint_positions, dtype=float)
        stale = np.array(c.initial_joint, dtype=float)
        ori_stale = np.array(c.goal_ori, dtype=float)
        c.update(force=True)
        p0, R0 = np.array(c.ee_pos), np.array(c.ee_ori_mat)
        if v == "U":
            sync_null_target(env)
        elif v == "J":
            c.initial_joint = q0.copy()
        elif v == "G":
            c.reset_goal()
        a = np.zeros(7)
        a[6] = -1
        for _ in range(15):
            env.step(a)
        c.update(force=True)
        q = np.array(r._joint_positions, dtype=float)
        rec[v] = {"from_restored_rad": float(np.max(np.abs(q - q0))), "from_perturbed_rad": float(np.max(np.abs(q - stale))),
                  "ee_cm": float(100 * np.linalg.norm(c.ee_pos - p0)), "ee_deg": rot_deg(R0, c.ee_ori_mat)}
        rec["gap_joint_rad"] = float(np.max(np.abs(stale - q0)))
        rec["gap_ori_deg"] = rot_deg(R0, ori_stale)
    env.close()
    return rec


if __name__ == "__main__":
    ids = [int(r["task_id"]) for r in csv.DictReader(open(sys.argv[1], newline="")) if r["category"] == "Robot Initial States"]
    ids = ids[::7]
    with get_context("spawn").Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 12) as pool:
        recs = pool.map(job, ids, chunksize=1)
    med = {"n": len(recs), "gap_joint_rad": st.median(r["gap_joint_rad"] for r in recs),
           "gap_ori_deg": st.median(r["gap_ori_deg"] for r in recs)}
    for v in "NUJG":
        med[v] = {k: round(st.median(r[v][k] for r in recs), 4) for k in recs[0][v]}
    json.dump({"median": med, "tasks": recs}, open(sys.argv[2], "w"), indent=1)
    print(json.dumps(med, indent=1))
