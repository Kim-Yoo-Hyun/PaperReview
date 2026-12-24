import os
import numpy as np
from libero.libero import benchmark, get_libero_path
from libero.libero.envs.env_wrapper import ControlEnv

suite = benchmark.get_benchmark_dict()["libero_spatial"]()
name = "pick_up_the_black_bowl_on_the_ramekin_and_place_it_on_the_plate_view_0_0_100_0_0_initstate_236"
i = next(i for i in range(suite.n_tasks) if suite.get_task(i).name == name)
task = suite.get_task(i)
env = ControlEnv(bddl_file_name=os.path.join(get_libero_path("bddl_files"), task.problem_folder, task.bddl_file),
                 has_renderer=False, has_offscreen_renderer=False, use_camera_obs=False)
robot = env.env.robots[0]

def show(label):
    c = env.env.robots[0].controller
    c.update(force=True)
    q = np.array(env.env.robots[0]._joint_positions)
    angle = np.degrees(np.arccos(np.clip((np.trace(c.goal_ori.T @ c.ee_ori_mat) - 1) / 2, -1, 1)))
    print(f"{label:22s} |q - init_qpos| {np.abs(q - robot.init_qpos).max():.3f} rad   hand {np.round(c.ee_pos, 3)}   "
          f"hand vs. controller goal {angle:4.1f} deg")

print(type(robot.robot_model).__name__)
env.reset();                                         show("after reset()")
env.set_init_state(suite.get_task_init_states(i)[0]); show("after set_init_state()")
for _ in range(10):
    env.step([0, 0, 0, 0, 0, 0, -1])
show("after 10 no-op steps")
