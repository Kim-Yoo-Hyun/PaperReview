# Robot Initial States: `set_init_state` moves the arm back to the standard pose, so the perturbed pose is not what gets evaluated

---

Hi, thank you for LIBERO-Plus. I think the Robot Initial States category currently does not start policies from the perturbed arm pose. Could you check whether I read the intent correctly?

### What happens

With the usual evaluation order (`env.reset()` → `set_init_state()` → 10 no-op steps → policy):

1. `env.reset()` puts the arm at the perturbed pose, `MountedPanda<k>.init_qpos` ([env_wrapper.py L207-L220](https://github.com/sylvestf/LIBERO-plus/blob/4976dc30028e805ff8094b55501d532c48fec182/libero/libero/envs/env_wrapper.py#L207-L220), [mounted_panda.py L121-L129](https://github.com/sylvestf/LIBERO-plus/blob/4976dc30028e805ff8094b55501d532c48fec182/libero/libero/envs/robots/mounted_panda.py#L121-L129)).
2. `set_init_state()` overwrites the full simulator state, arm joints included ([env_wrapper.py L383-L392](https://github.com/sylvestf/LIBERO-plus/blob/4976dc30028e805ff8094b55501d532c48fec182/libero/libero/envs/env_wrapper.py#L383-L392)). The state comes from the original LIBERO init file ([benchmark/\_\_init\_\_.py L199-L204](https://github.com/sylvestf/LIBERO-plus/blob/4976dc30028e805ff8094b55501d532c48fec182/libero/libero/benchmark/__init__.py#L199-L204)), so the arm returns to roughly the standard pose and the perturbation is lost.
3. The OSC controller still holds the targets it got at `reset()`: the hand orientation goal and the null-space joint reference of the perturbed pose. During the no-op steps it pulls the arm toward them.

The policy therefore starts from a pose that is neither the standard one nor the perturbed one. Over the 350 `libero_spatial` Robot tasks, the hand is a median of 17° (max 40°) and 1.2 cm (max 14 cm) away from the saved pose when the policy takes over. The perturbed pose itself is a median of 17.7° and 11.9 cm away from the saved pose.

The answers in #18 and #26 say that the init files contain only "object placements and scene configurations" and that robot states are not included. In the released files the saved states also contain the arm joints. In all 1,550 Robot tasks of the four suites, no saved state matches the perturbed pose of its task (smallest gap 0.022 rad, median about 0.18-0.19 rad per suite), and all of them are within 0.082 rad of the standard pose.

**Credit:** the underlying cause in step 3, controller state that stays stale after `set_state_from_flattened`, was reported first in ARISE-Initiative/robosuite#868, which also describes LIBERO's reset → `set_init_state` → no-op order. That PR is still open, as a draft. What is specific to LIBERO-Plus is that the restore also removes the perturbation, and that the stale targets are those of the perturbed pose, so the drift is larger (that PR measured 0.43-0.65 cm on four unperturbed `libero_spatial` tasks).

### How to reproduce

CPU only, no policy and no rendering. I ran this on an unmodified checkout of this repository at 4976dc30028e805ff8094b55501d532c48fec182 (latest `main` on 2026-12-24):

```python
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
```

Output:

```text
MountedPanda236
after reset()          |q - init_qpos| 0.000 rad   hand [-0.161  0.091  1.24 ]   hand vs. controller goal  0.0 deg
after set_init_state() |q - init_qpos| 0.208 rad   hand [-0.215  0.007  1.164]   hand vs. controller goal 14.8 deg
after 10 no-op steps   |q - init_qpos| 0.228 rad   hand [-0.206  0.007  1.171]   hand vs. controller goal  0.4 deg
```

The output is identical in two environments: an install from `requirements.txt` with Python 3.8 and PyTorch 1.11 (robosuite 1.4.0, MuJoCo 3.2.3), and Python 3.10 with PyTorch 2.9.1 (robosuite 1.4.0, MuJoCo 3.4.0). With PyTorch 2.6 or later, `torch.load` in `benchmark/__init__.py` rejects the init files, so set `TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1` before running the script.

### Effect on success rates

All 350 Robot Initial States tasks of `libero_spatial`, one episode each, with the same tasks and saved states in every row:

| Start of the episode | Evo-1 | SmolVLA |
|---|---|---|
| Current code | 190/350 (54.3%) | 203/350 (58.0%) |
| Perturbed pose kept, controller targets set to it (the fix below) | 117/350 (33.4%) | 120/350 (34.3%) |
| No arm perturbation: saved pose, controller targets set to it | 322/350 (92.0%) | 269/350 (76.9%) |

- For both policies, the current code gives a higher score than the perturbed pose: +20.9 points for Evo-1 and +23.7 for SmolVLA (exact McNemar test, p = 2e-10 and 3e-13).
- The current code also gives a lower score than an unperturbed start, so it measures neither condition.
- Evo-1 was run with its official LIBERO-Plus client and `MINT-SJTU/Evo1_LIBERO`. The current-code score is 5.2 points above the 49.14% in the Evo-1 README.
- SmolVLA is `lerobot/smolvla_libero` with LeRobot 0.4.4 settings. I gave it the original task sentence, without the `view ... initstate ...` suffix (see #64 and #65), so its scores are not official LIBERO-Plus scores.

### Limits

- Two policies, one suite and one episode per task. The 350 tasks share only 10 distinct saved states (one per base task), so the p-values hold for these 10 scenes only.
- By base task, the current code scores higher than the perturbed pose in 9 of 10 for Evo-1 (lower in 1) and in 9 of 10 for SmolVLA (equal in 1).
- For the other three suites I checked the saved states and ran the simulator on two Robot tasks each. The same thing happens there, but I did not measure success rates.
- I did not run other leaderboard models. Any evaluation that uses this order should be affected, but I do not know by how much.
- In 3 of the 350 tasks (`task_id` 479, 516 and 518, counting from 0) the gripper overlaps a bowl by up to 1 cm when the perturbed pose is kept. Leaving them out changes the differences between rows by at most 0.5 points.
- The Evo-1 instructions pin MuJoCo 3.4.0. From that version on, the bowl does not seat properly on the ramekin in one base task (huggingface/lerobot#4390), which affects 32 of the 350 tasks. Without them the three rows are 56.3%, 33.0% and 93.7% for Evo-1 and 62.9%, 36.8% and 84.3% for SmolVLA, so the differences do not come from that problem.
- The success rates were measured with the LIBERO-Plus fork and patch that the Evo-1 instructions use (LinqingZhong/LIBERO-plus@5234ffb), robosuite 1.4.0 and MuJoCo 3.4.0, not with this repository directly. The code linked above works the same way in that fork, and the script above prints the same output. Evo-1 ran with standard attention instead of flash-attn because of my GPU.

### Possible fix

Replace `ControlEnv.set_init_state` in `env_wrapper.py` with:

```python
def set_init_state(self, init_state):
    self.regenerate_obs_from_state(init_state)
    sim = self.env.sim
    for robot in self.env.robots:
        if robot.name[-1].isdigit():  # Robot Initial States task: keep the perturbed arm pose
            sim.data.qpos[robot._ref_joint_pos_indexes] = robot.init_qpos
            sim.data.qvel[robot._ref_joint_vel_indexes] = 0
    sim.forward()
    for robot in self.env.robots:  # all tasks: no controller targets left over from reset()
        robot.controller.update(force=True)
        robot.controller.update_initial_joints(robot._joint_positions)
    self._post_process()
    self._update_observables(force=True)
    return self.env._get_observations()
```

I applied this to the same commit (4976dc3) and ran it in both environments. The script above then prints 0.000 rad and 0.0 deg at all three points. On two Robot tasks from each of the four suites, the arm stays at `init_qpos` and everything else stays at the saved state.

Two things to consider:

- The second loop also runs for the other categories, where it removes a smaller drift. I did not measure its effect on their scores. To leave those categories unchanged, restrict it to the Robot tasks.
- Robot Initial States scores from before and after the fix would not be comparable, so a note or a version number would help.

Is `init_qpos` the start pose you intended for this category?
