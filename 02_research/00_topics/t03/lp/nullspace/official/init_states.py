"""Which arm pose do the saved states of the Robot tasks hold? (README.md section 4; CPU, no simulation)
Compares trial 0 of every Robot task with the Light Conditions task of the same original task, and its seven
arm joints with the pose of the robot model the task names (MountedPanda<k>.init_qpos).
Usage: /opt/venv/lpo/bin/python init_states.py <out.json>"""
import json
import statistics as st
import sys
from pathlib import Path

import numpy as np
from libero.libero import benchmark, get_libero_path
from libero.libero.envs import robots  # noqa: F401  (registers the MountedPanda<k> classes)
from robosuite.models.robots.robot_model import REGISTERED_ROBOTS

suite = benchmark.get_benchmark_dict()["libero_spatial"]()
rows = json.load(open(Path(get_libero_path("benchmark_root")) / "benchmark" / "task_classification.json"))["libero_spatial"]
base = lambda n: n.split("_on_the_plate")[0]
light = {base(r["name"]): suite.get_task_init_states(r["id"] - 1)[0] for r in rows if "light" in r["category"].lower()}
std = np.array(REGISTERED_ROBOTS["MountedPanda"]().init_qpos)
out, cache = [], {}
for r in rows:
    if "robot" not in r["category"].lower():
        continue
    s, k = suite.get_task_init_states(r["id"] - 1)[0], r["name"].rsplit("_", 1)[1]
    named = np.array(REGISTERED_ROBOTS[f"MountedPanda{k}"]().init_qpos)
    q = np.asarray(s[1:8])  # flattened MuJoCo state: time, qpos (arm joints first), qvel
    out.append({"task_id": r["id"] - 1, "k": int(k), "same_state_as_light_task": bool(np.array_equal(s, light[base(r["name"])])),
                "saved_vs_standard_rad": float(np.abs(q - std).max()), "saved_vs_named_rad": float(np.abs(q - named).max()),
                "named_vs_standard_rad": float(np.abs(named - std).max())})
med = {x: st.median(o[x] for o in out) for x in ("saved_vs_standard_rad", "saved_vs_named_rad", "named_vs_standard_rad")}
summary = {"tasks": len(out), "same_state_as_light_task": sum(o["same_state_as_light_task"] for o in out), "median": med,
           "max_saved_vs_standard_rad": max(o["saved_vs_standard_rad"] for o in out)}
json.dump({"summary": summary, "tasks": out}, open(sys.argv[1], "w"), indent=0)
print(json.dumps(summary))
