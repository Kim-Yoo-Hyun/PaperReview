# Fixtures (cabinet, stove) are placed at reset() and are not part of the saved state. Were they the same in every task of one
# base task in the evaluations? As in both clients: env.seed(seed), reset, set_init_state(first saved state).
#   check_fixtures.py <seed> <k> <shards>    all 40 Robot tasks of the drawer base task, 4 of each other one
# Output: checks-fixtures.txt (2026-12-24; image t03-lpo:0.1, no network, seeds 0 (Evo-1) and 1000 (SmolVLA), 8 shards each, positions compared in cm)
import os, re, sys, numpy as np
from libero.libero import benchmark, get_libero_path
from libero.libero.envs.env_wrapper import ControlEnv
seed, k, n = map(int, sys.argv[1:]); s = benchmark.get_benchmark_dict()["libero_spatial"](); g = {}
for i in range(s.n_tasks):
    m = re.match(r"pick_up_the_black_bowl_(.*)_and_place_it_on_the_plate_view_0_0_100_0_0_initstate_[1-9]\d*$", s.get_task(i).name)
    if m: g.setdefault(m[1], []).append(i)
todo = [(b, i) for b, v in g.items() for i in (v if "drawer" in b else v[:: len(v) // 4][:4])]
for b, i in todo[k::n]:
    t = s.get_task(i)
    e = ControlEnv(bddl_file_name=os.path.join(get_libero_path("bddl_files"), t.problem_folder, t.bddl_file), has_renderer=False, has_offscreen_renderer=False, use_camera_obs=False)
    e.seed(seed); e.reset(); e.set_init_state(s.get_task_init_states(i)[0]); x = e.env.sim.data.body_xpos
    print("F", seed, b, " ".join(f"{o}={np.round(x[j], 6).tolist()}".replace(", ", ",") for o, j in sorted(e.env.obj_body_id.items())), flush=True); e.close()
