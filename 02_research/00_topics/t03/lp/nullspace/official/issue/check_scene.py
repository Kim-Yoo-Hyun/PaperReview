# libero_spatial, first Robot task of each of the 10 base tasks, first saved state: where the objects are after the 10 no-op steps.
#   check_scene.py <out.npz>          dump, and print the bowl against the ramekin for "on the ramekin"
#   check_scene.py <a.npz> <b.npz>    compare two environments
# Why: from MuJoCo 3.4.0 on the bowl does not seat on the ramekin (huggingface/lerobot#4390: 1.45 cm before, 3.72 cm after).
import os, re, sys, numpy as np
if len(sys.argv) == 3:
    a, b = np.load(sys.argv[1]), np.load(sys.argv[2])
    for k in a.files:
        if k.endswith("|names"): continue
        d, n = 100 * (a[k] - b[k]), a[k + "|names"]; assert (n == b[k + "|names"]).all()
        o = sorted(range(len(n)), key=lambda j: -np.linalg.norm(d[j]))[:2]
        print(f"C {k:42s} largest differences: " + "; ".join(f"{n[j]} horizontal {np.linalg.norm(d[j][:2]):.2f} cm, height {abs(d[j][2]):.2f} cm" for j in o))
    sys.exit()
from libero.libero import benchmark, get_libero_path
from libero.libero.envs.env_wrapper import ControlEnv
s = benchmark.get_benchmark_dict()["libero_spatial"](); first = {}
for i in range(s.n_tasks):
    m = re.match(r"pick_up_the_black_bowl_(.*)_and_place_it_on_the_plate_view_0_0_100_0_0_initstate_[1-9]\d*$", s.get_task(i).name)
    if m: first.setdefault(m[1], i)
out = {}
for base, i in first.items():
    t = s.get_task(i)
    e = ControlEnv(bddl_file_name=os.path.join(get_libero_path("bddl_files"), t.problem_folder, t.bddl_file), has_renderer=False, has_offscreen_renderer=False, use_camera_obs=False)
    e.reset(); e.set_init_state(s.get_task_init_states(i)[0]); ids = e.env.obj_body_id
    for _ in range(10): e.step([0, 0, 0, 0, 0, 0, -1])
    p = {k: np.array(e.env.sim.data.body_xpos[ids[k]]) for k in sorted(ids)}; out[base] = np.array(list(p.values())); out[base + "|names"] = np.array(list(p))
    if base == "on_the_ramekin":
        r = next(v for k, v in p.items() if "ramekin" in k); print("B bowl - ramekin, horizontal: %.2f cm" % (100 * min(np.linalg.norm((v - r)[:2]) for k, v in p.items() if "bowl" in k)))
np.savez(sys.argv[1], **out); print("B base tasks", len(first))
