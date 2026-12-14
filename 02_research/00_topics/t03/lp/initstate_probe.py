"""t03 LIBERO-Plus initial-state probe: what does restoring the saved initial state change?

Runs in the t03-lp image on CPU (OSMesa); no policy, no RLinf. For a few Spatial tasks per
category it builds the LIBERO-Plus env directly (as the Evo-1 client does) and compares
  A  reset only, env seed 0 and 5        (what the RLinf v0.4 plus path does: no set_init_state)
  B  reset, then set_init_state(init[0]) (what the Evo-1 client does), env seed 0 and 5
It records robot joint positions, end-effector position and every object position, and
whether the saved state has the size of the simulator state. Positions are read right
after reset / set_init_state (no settling steps), so A vs B shows only what the restore sets.

Usage (inside the container):
  python initstate_probe.py <spatial_categories.csv> <out.json> <task_id> [<task_id> ...]
  python initstate_probe.py <spatial_categories.csv> <out.json> --sizes <category>
The --sizes form only checks, for every task of the category, that set_init_state(init[0])
runs and that the saved state has the simulator's state size.
"""
import csv
import json
import sys

import numpy as np


def snap(obs):
    keep = {"robot0_joint_pos", "robot0_eef_pos"}
    return {k: np.asarray(v, dtype=float).ravel() for k, v in obs.items()
            if k in keep or (k.endswith("_pos") and not k.startswith("robot0_") and "_to_" not in k)}


def maxdiff(a, b):
    keys = sorted(set(a) & set(b))
    return {k: round(float(np.max(np.abs(a[k] - b[k]))), 4) for k in keys}


def main():
    cats, out = sys.argv[1], sys.argv[2]
    rows = {int(r["task_id"]): r for r in csv.DictReader(open(cats, newline=""))}
    from liberoplus.liberoplus import benchmark, get_libero_path
    from liberoplus.liberoplus.envs import OffScreenRenderEnv

    suite = benchmark.get_benchmark_dict()["libero_spatial"]()
    root = get_libero_path("bddl_files")
    res = []
    if sys.argv[3] == "--sizes":
        for tid in sorted(t for t, r in rows.items() if r["category"] == sys.argv[4]):
            task = suite.get_task(tid)
            rec = {"task_id": tid, "name": task.name}
            try:
                env = OffScreenRenderEnv(bddl_file_name=f"{root}/{task.problem_folder}/{task.bddl_file}",
                                         camera_heights=128, camera_widths=128)
                init = suite.get_task_init_states(tid)
                env.seed(0)
                env.reset()
                env.set_init_state(init[0])
                rec.update(n_init_states=len(init), init_state_len=int(np.asarray(init[0]).size),
                           sim_state_len=int(env.env.sim.get_state().flatten().size), error="")
                env.close()
            except Exception as e:  # noqa: BLE001
                rec["error"] = f"{type(e).__name__}: {e}"[:300]
            rec["ok"] = not rec["error"] and rec["init_state_len"] == rec["sim_state_len"]
            res.append(rec)
        bad = [r for r in res if not r["ok"]]
        print(json.dumps({"category": sys.argv[4], "tasks": len(res), "not_ok": len(bad), "first_bad": bad[:3]}))
        json.dump(res, open(out, "w"), indent=1)
        return
    ids = [int(x) for x in sys.argv[3:]]
    for tid in ids:
        task = suite.get_task(tid)
        assert task.name == rows[tid]["name"], (tid, task.name)
        env = OffScreenRenderEnv(bddl_file_name=f"{root}/{task.problem_folder}/{task.bddl_file}",
                                 camera_heights=128, camera_widths=128)
        init = suite.get_task_init_states(tid)
        a, b = {}, {}
        for seed in (0, 5):
            env.seed(seed)
            a[seed] = snap(env.reset())
            env.seed(seed)
            env.reset()
            b[seed] = snap(env.set_init_state(init[0]))
        res.append({
            "task_id": tid, "category": rows[tid]["category"], "name": task.name,
            "robot_class": type(env.env.robots[0].robot_model).__name__,
            "n_init_states": len(init), "init_state_len": int(np.asarray(init[0]).size),
            "sim_state_len": int(env.env.sim.get_state().flatten().size),
            "A_seed0_vs_seed5": maxdiff(a[0], a[5]),
            "B_seed0_vs_seed5": maxdiff(b[0], b[5]),
            "A_vs_B_seed0": maxdiff(a[0], b[0]),
            "A_joint_pos_seed0": [round(float(x), 4) for x in a[0]["robot0_joint_pos"]],
            "B_joint_pos_seed0": [round(float(x), 4) for x in b[0]["robot0_joint_pos"]],
        })
        print(json.dumps(res[-1]), flush=True)
        env.close()
    json.dump(res, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
