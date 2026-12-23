"""CPU cross-check of shim/: the same four conditions written a second time, without the shim
and without RLinf, on the action sequence of shimcheck.py (README.md section 3, shim check).

Per task: ControlEnv, env.reset(); set_init_state(init[0]); 15 zero actions; 60 fixed actions.
  N nothing changed | U both targets set to the restored pose before settling
  S both targets set to the current pose after settling | P as U, then the null-space target
  set back to the perturbed pose after settling
The targets are written directly (initial_joint, goal_pos, goal_ori), not through null_target.py.
Tasks: 258-261 (those shimcheck.py resets, compared value by value) and every 7th Robot task
(size of the change over the whole range of gaps). N is run twice (repeat difference).
Usage (t03-lp container, CPU): python switch_probe.py <spatial_categories.csv> <out.json> [workers]
"""
import csv
import json
import os
import statistics as st
import sys
from multiprocessing import get_context

import numpy as np

os.environ.setdefault("MUJOCO_GL", "osmesa")
SETTLE, ACTIONS, CHECK = 15, 60, (258, 259, 260, 261)


def job(tid):
    from liberoplus.liberoplus import benchmark, get_libero_path
    from liberoplus.liberoplus.envs.env_wrapper import ControlEnv
    suite = benchmark.get_benchmark_dict()["libero_spatial"]()
    task = suite.get_task(tid)
    env = ControlEnv(bddl_file_name=f"{get_libero_path('bddl_files')}/{task.problem_folder}/{task.bddl_file}",
                     use_camera_obs=False, has_offscreen_renderer=False, ignore_done=True)
    env.seed(0)
    init = suite.get_task_init_states(tid)[0]
    zero, act = np.array([0, 0, 0, 0, 0, 0, -1.0]), np.array([0.3, 0, 0, 0, 0.05, 0, -1.0])

    def run(cond):
        env.reset()
        env.set_init_state(init)
        r = env.env.robots[0]
        c = r.controller
        stale = np.array(c.initial_joint)

        def aim():
            c.update(force=True)
            c.initial_joint = np.array(c.joint_pos)
            c.goal_pos, c.goal_ori = np.array(c.ee_pos), np.array(c.ee_ori_mat)

        gap = float(np.max(np.abs(stale - np.array(r._joint_positions))))
        if cond in "UP":
            aim()
        for _ in range(SETTLE):
            env.step(zero)
        if cond == "S":
            aim()
        elif cond == "P":
            c.initial_joint = stale
        for _ in range(ACTIONS):
            obs, *_ = env.step(act)
        return np.array(r._joint_positions), np.array(obs["robot0_eef_pos"]), gap

    out = {k: run(k) for k in "NUSP"}
    again = run("N")
    env.close()
    d = lambda a, b: float(np.max(np.abs(a[0] - b[0])))  # noqa: E731
    e = lambda a, b: float(100 * np.linalg.norm(a[1] - b[1]))  # noqa: E731
    return {"task_id": tid, "gap_joint_rad": out["N"][2], "repeat_N_rad": d(out["N"], again),
            "S_N_rad": d(out["S"], out["N"]), "P_U_rad": d(out["P"], out["U"]), "N_U_rad": d(out["N"], out["U"]),
            "S_N_ee_cm": e(out["S"], out["N"]), "P_U_ee_cm": e(out["P"], out["U"]), "N_U_ee_cm": e(out["N"], out["U"])}


if __name__ == "__main__":
    robot = [int(r["task_id"]) for r in csv.DictReader(open(sys.argv[1], newline="")) if r["category"] == "Robot Initial States"]
    ids = list(CHECK) + [t for t in robot[::7] if t not in CHECK]
    with get_context("spawn").Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 12) as pool:
        recs = pool.map(job, ids, chunksize=1)
    med = {k: round(st.median(r[k] for r in recs), 5) for k in recs[0] if k != "task_id"}
    json.dump({"median": med, "tasks": recs}, open(sys.argv[2], "w"), indent=1)
