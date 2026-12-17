"""CPU only, no policy: per LIBERO-Object task, spread of object start positions in the 50 demos
(state at t=0) and in the 50 eval init states, and the target's position relative to the basket.

Basis of BS-003 §7 stage R (2026-12-17): how much the training layouts already vary. First run by hand
in the t05 image the same day; rerun through run.sh for run_meta.json:
  ./run.sh layout libero-object        -> results/<date>-layout-libero-object/layout_spread.json
"""
import json, sys
import numpy as np, h5py
sys.path.insert(0, "/smoke")
from render import Scene
from libero.libero import benchmark
bench = benchmark.get_benchmark("libero_object")()
summ = json.load(open("/smoke/results/20261214-render-i/summary.json"))
out = {}
for i in range(bench.get_num_tasks()):
    task = bench.get_task(i)
    scene = Scene(bench.get_task_bddl_file_path(i), 128, False)
    demos = summ["tasks"][task.name]["demos"]
    target = next(iter(demos.values()))["grasp_object"]
    names = [n for n in scene.env.objects_dict]
    def positions(flat):
        scene.set_state(flat)
        return {n: np.array(scene.sim.data.body_xpos[scene.env.obj_body_id[n]][:2]) for n in names}
    with h5py.File(f"/data/libero/{bench.get_task_demonstration(i)}") as f:
        demo_pos = [positions(f[f"data/{d}/states"][0]) for d in sorted(f["data"].keys(), key=lambda n: int(n.split('_')[1]))]
    eval_pos = [positions(s) for s in bench.get_task_init_states(i)[:50]]
    basket = next(n for n in names if n.startswith("basket"))
    def stats(P):
        tgt = np.stack([p[target] for p in P]); rel = np.stack([p[target] - p[basket] for p in P])
        others = [n for n in names if n not in (target, basket)]
        oth = np.stack([np.stack([p[n] for n in others]) for p in P])  # (N, K, 2)
        nn = np.array([np.min(np.linalg.norm(oth[k] - tgt[k], axis=1)) for k in range(len(P))])
        return {"target_std_mm": (tgt.std(0) * 1e3).round(1).tolist(),
                "target_range_mm": ((tgt.max(0) - tgt.min(0)) * 1e3).round(1).tolist(),
                "target_minus_basket_std_mm": (rel.std(0) * 1e3).round(1).tolist(),
                "nearest_other_object_mm_min_median": [round(float(nn.min() * 1e3), 1), round(float(np.median(nn) * 1e3), 1)],
                "target_mean_m": tgt.mean(0).round(4).tolist()}
    d, e = stats(demo_pos), stats(eval_pos)
    tgt_d = np.stack([p[target] for p in demo_pos]); tgt_e = np.stack([p[target] for p in eval_pos])
    nn_demo = [float(np.min(np.linalg.norm(tgt_d - x, axis=1)) * 1e3) for x in tgt_e]
    out[task.name] = {"target": target, "basket": basket, "n_objects": len(names), "u": summ["tasks"][task.name]["u"],
                      "demos": d, "eval": e,
                      "eval_target_to_nearest_demo_target_mm_median_max": [round(float(np.median(nn_demo)), 1), round(float(max(nn_demo)), 1)]}
    print(task.name, target, json.dumps({"demo": d, "eval": e, "eval_to_demo": out[task.name]["eval_target_to_nearest_demo_target_mm_median_max"]}), flush=True)
json.dump(out, open("/out/layout_spread.json", "w"), indent=1)
