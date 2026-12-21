"""(c) The one change under test: after LIBERO-Plus set_init_state, set the OSC null-space
target to the restored joint pose.

[observed in code, image t03-lp:0.1.5, robosuite 1.4.1]
- Robot.reset() puts the arm at the robot model's init_qpos (for a Robot Initial States task
  this is the perturbed pose of MountedPanda<k>) and then builds the controller
  (robots/robot.py 141-144), so OSC's null-space target `initial_joint` is that pose
  (controllers/base_controller.py 91; used in controllers/osc.py 350-351).
- LIBERO-Plus set_init_state only overwrites the simulator state (envs/env_wrapper.py 380-389),
  so after the saved standard state is restored the target is still the perturbed pose.
- robosuite already has the call to change it: OSC.update_initial_joints (osc.py 359-364),
  which also resets the goal to the current pose.
"""
import numpy as np


def sync_null_target(env):
    """Set every robot's null-space target to its current joint positions.

    `env` is a LIBERO-Plus ControlEnv (or its inner robosuite env). Returns, per robot, the
    largest joint gap |old target - restored pose| in rad, before the change.
    """
    inner = getattr(env, "env", env)
    gaps = []
    for robot in inner.robots:
        ctrl = robot.controller
        q = np.array(robot._joint_positions, dtype=float)
        gaps.append(float(np.max(np.abs(np.asarray(ctrl.initial_joint, dtype=float) - q))))
        ctrl.update(force=True)  # refresh the controller's state readout after the restore
        ctrl.update_initial_joints(q)
    return gaps


def null_target_gap(env):
    """Largest |null-space target - current joint pose| per robot, in rad (no change)."""
    inner = getattr(env, "env", env)
    return [float(np.max(np.abs(np.asarray(r.controller.initial_joint, dtype=float)
                                - np.array(r._joint_positions, dtype=float))))
            for r in inner.robots]
