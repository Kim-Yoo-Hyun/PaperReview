# mode orig|fix|I ; 2 Robot tasks per suite: arm pose vs named pose after reset / restore / 10 no-op steps; dump the state after restore
import os, sys, json, re, numpy as np, libero.libero.envs.env_wrapper as w
from libero.libero import benchmark, get_libero_path
from robosuite.models.robots.robot_model import REGISTERED_ROBOTS
mode, out = sys.argv[1], sys.argv[2]
if mode == "fix":
    ns = {}; exec(open("/i/fix.py").read(), ns); w.ControlEnv.set_init_state = ns["set_init_state"]
dump = {}
for sn in ("libero_spatial", "libero_object", "libero_goal", "libero_10"):
    s = benchmark.get_benchmark_dict()[sn]()
    names = [s.get_task(i).name for i in range(s.n_tasks)]
    rob = [i for i, n in enumerate(names) if re.search(r"_view_0_0_100_0_0_initstate_[1-9]\d*$", n)]
    for i in (rob[len(rob) // 4], rob[3 * len(rob) // 4]):
        t = s.get_task(i)
        e = w.ControlEnv(bddl_file_name=os.path.join(get_libero_path("bddl_files"), t.problem_folder, t.bddl_file), has_renderer=False, has_offscreen_renderer=False, use_camera_obs=False)
        r = e.env.robots[0]; a = np.array(r._ref_joint_pos_indexes)
        q = lambda: np.array(e.env.sim.data.qpos)
        g = lambda: np.abs(q()[a] - r.init_qpos).max()
        e.reset(); r = e.env.robots[0]; g0 = g()
        st = np.asarray(s.get_task_init_states(i)[0]); e.set_init_state(st); r = e.env.robots[0]; g1 = g(); q1 = q(); c = r.controller
        dump[f"{sn}|{names[i]}"] = np.concatenate([q1, np.array(e.env.sim.data.qvel), np.ravel(c.goal_ori), np.ravel(c.goal_pos), np.ravel(c.initial_joint), np.ravel(c.ee_pos)])
        for _ in range(10): e.step([0, 0, 0, 0, 0, 0, -1])
        g2 = g()
        rest = np.abs(np.delete(q1 - st[1:1 + len(q1)], a)).max()
        print(f"R {mode:4s} {sn:14s} {type(r.robot_model).__name__:20s} arm idx {a.min()}-{a.max()} |q-init_qpos| reset {g0:.4f} restored {g1:.4f} +10 {g2:.4f}  rest-saved {rest:.1e}", flush=True)
        e.close()
np.savez(out, **dump)
