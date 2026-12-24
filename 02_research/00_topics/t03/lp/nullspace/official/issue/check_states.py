# every Robot Initial States task of the four suites: arm pose in all saved states vs the named pose (no simulator)
import json, os, re, numpy as np
from pathlib import Path
from libero.libero import benchmark, get_libero_path
import libero.libero.envs.env_wrapper
from robosuite.models.robots.robot_model import REGISTERED_ROBOTS as R
tc = json.load(open(Path(get_libero_path("benchmark_root")) / "benchmark" / "task_classification.json"))
for sn, rows in tc.items():
    s = benchmark.get_benchmark_dict()[sn](); idx = {s.get_task(i).name: i for i in range(s.n_tasks)}
    near, std, n, bad = [], [], 0, 0
    first = set()
    for r in rows:
        if "robot" not in r["category"].lower(): continue
        k = re.search(r"_initstate_(\d+)", r["name"]).group(1)
        if k == "0" or r["name"] not in idx: bad += 1; continue
        st = np.asarray(s.get_task_init_states(idx[r["name"]])); n += 1
        q = st[:, 1:8]; first.add(st[0].tobytes())
        cl = [c for c in (f"MountedPanda{k}", f"OnTheGroundPanda{k}") if c in R]
        near.append(min(np.abs(q - R[c]().init_qpos).max(1).min() for c in cl))
        std.append(np.abs(q - R["MountedPanda"]().init_qpos).max())
    print(f"A {sn:14s} tasks {n} skipped {bad} | min over states of |saved arm - named pose|: min {min(near):.4f} median {np.median(near):.4f} max {max(near):.4f} | max |saved arm - standard pose| {max(std):.4f} | distinct first states {len(first)}", flush=True)
