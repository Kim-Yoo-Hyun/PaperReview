"""Start of every Robot task without a policy (README.md section 5; CPU, no cameras). One shard.
reset -> set_init_state(first saved state) -> 10 zero steps, as both clients do, through ../shim (LPO_COND).
The values below are measured here, not taken from the shim: the arm against the pose class MountedPanda<k>
names, and everything that is not the arm against the saved state and after the settling steps.
Usage: LPO_COND=U|I LPO_LOG=<shim.jsonl> /opt/venv/lpo/bin/python poses.py <k> <shards> <out.jsonl>"""
import json
import sys
from pathlib import Path

import numpy as np
from libero.libero import benchmark, get_libero_path
from libero.libero.envs.env_wrapper import ControlEnv
from robosuite.models.robots.robot_model import REGISTERED_ROBOTS

shard, shards, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
suite = benchmark.get_benchmark_dict()["libero_spatial"]()
rows = json.load(open(Path(get_libero_path("benchmark_root")) / "benchmark" / "task_classification.json"))["libero_spatial"]
for i in [r["id"] - 1 for r in rows if "robot" in r["category"].lower()][shard::shards]:
    task = suite.get_task(i)
    k = task.name.rsplit("_", 1)[1]
    named = np.array(REGISTERED_ROBOTS[f"MountedPanda{k}"]().init_qpos)
    env = ControlEnv(bddl_file_name=str(Path(get_libero_path("bddl_files")) / task.problem_folder / task.bddl_file),
                     has_renderer=False, has_offscreen_renderer=False, use_camera_obs=False)
    env.seed(0)
    env.reset()
    s = np.asarray(suite.get_task_init_states(i)[0])
    env.set_init_state(s)
    sim, robot = env.env.sim, env.env.robots[0]
    arm = np.array(robot._ref_joint_pos_indexes)
    q0 = np.array(sim.data.qpos)
    saved = s[1:1 + len(q0)]
    rest = np.setdiff1d(np.arange(len(q0)), arm)
    for _ in range(10):
        env.step([0.0] * 6 + [-1.0])
    q1 = np.array(env.env.sim.data.qpos)
    env.step([0.0] * 6 + [-1.0])  # the shim writes its line at the first step after the settling
    env.close()
    with open(out, "a") as f:
        f.write(json.dumps({"task_id": i, "k": int(k), "name": task.name,
                            "arm_vs_named": float(np.abs(q0[arm] - named).max()), "arm_vs_saved": float(np.abs(q0[arm] - saved[arm]).max()),
                            "rest_vs_saved": float(np.abs(q0[rest] - saved[rest]).max()),
                            "arm_after_settle_vs_start": float(np.abs(q1[arm] - q0[arm]).max()),
                            "rest_after_settle": [round(float(x), 6) for x in q1[rest]]}) + "\n")
