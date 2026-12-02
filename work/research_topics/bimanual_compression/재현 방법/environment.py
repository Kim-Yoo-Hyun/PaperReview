"""Native single-environment setup, with observable resets and controller calls."""
import json
import random
from pathlib import Path

from prepare import digest, write_json


class SeedSubstitution(BaseException):
    """Escape upstream retry loops instead of changing the declared seed."""


def make_env(seed, attempts):
    import numpy as np
    import tensorflow as tf
    # TensorFlow is used only for image cropping. Never let it reserve GPU RAM.
    tf.config.set_visible_devices([], "GPU")
    from omegaconf import OmegaConf
    from envs.lift_pot import lift_pot
    from rlinf.envs.sim.robotwin.robotwin_env import RoboTwinEnv

    original = getattr(lift_pot, "_paperreview_original_setup", lift_pot.setup_demo)
    lift_pot._paperreview_original_setup = original

    def checked_setup(task, *args, **kwargs):
        row = {"requested_seed": seed, "actual_seed": kwargs.get("seed"), "status": "started"}
        attempts.append(row)
        if kwargs.get("seed") != seed:
            row["status"] = "substitution_rejected"
            raise SeedSubstitution(json.dumps(row))
        try:
            result = original(task, *args, **kwargs)
            row["status"] = "pass"
            return result
        except Exception as exc:
            row.update(status="fail", error=f"{type(exc).__name__}: {exc}")
            raise

    lift_pot.setup_demo = checked_setup
    config_path = Path("/data/sources/RLinf/examples/embodiment/config/env/robotwin_lift_pot.yaml")
    cfg = OmegaConf.load(config_path)
    seed_path = Path("/data/runtime/seed.json")
    write_json(seed_path, {"lift_pot": {"success_seeds": [seed]}})
    cfg.seed = seed
    cfg.seeds_path = str(seed_path)
    cfg.assets_path = "/data/sources/RoboTwin"
    cfg.total_num_envs = 1
    cfg.is_eval = True
    cfg.auto_reset = False
    cfg.ignore_terminations = False
    cfg.use_fixed_reset_state_ids = True
    cfg.video_cfg = {"save_video": False, "info_on_video": False, "video_base_dir": "/data/runtime/video"}
    cfg.task_config.save_path = "/data/runtime/env"
    np.random.seed(seed)
    random.seed(seed)
    env = RoboTwinEnv(cfg, num_envs=1, seed_offset=0, total_num_processes=1,
                      worker_info=None)
    return env, OmegaConf.to_container(cfg, resolve=True)


def snapshot(env, obs):
    import numpy as np
    task = env.venv.envs[0].task
    robot = task.robot
    pose = task.pot.get_pose()
    return {
        "state_drive_targets": obs["states"][0].tolist(),
        "physical_joint_state": [float(x) for x in robot.get_left_arm_real_jointState() + robot.get_right_arm_real_jointState()],
        "physical_joint_state_note": "12 measured arm joints plus two commanded grippers; actual grippers are separate",
        "physical_grippers": [float(x) for x in robot.get_normal_real_gripper_val()],
        "pot_pose_wxyz": np.r_[pose.p, pose.q].tolist(),
        "pot_model_id": int(task.model_id),
        "left_tcp_world_wxyz": [float(x) for x in robot.get_left_tcp_pose()],
        "right_tcp_world_wxyz": [float(x) for x in robot.get_right_tcp_pose()],
        "left_joint_names": robot.left_arm_joints_name,
        "right_joint_names": robot.right_arm_joints_name,
        "left_urdf_sha256": digest(robot.left_urdf_path),
        "right_urdf_sha256": digest(robot.right_urdf_path),
        "physics_dt_s": float(task.scene.get_timestep()),
        "native_success": bool(task.check_success()),
        "instruction": obs["task_descriptions"][0],
        "native_scene_info": task.get_info(),
    }


class SceneCounter:
    def __init__(self, scene):
        self.scene = scene
        self.steps = 0

    def step(self):
        self.steps += 1
        return self.scene.step()

    def __getattr__(self, name):
        return getattr(self.scene, name)


def instrument_controller(env, rows):
    task = env.venv.envs[0].task
    task.scene = SceneCounter(task.scene)
    for arm in ("left", "right"):
        planner = getattr(task.robot, arm + "_mplib_planner")
        original = planner.TOPP

        def observed(path, *args, _original=original, _arm=arm, **kwargs):
            row = {"arm": _arm, "input_points": len(path)}
            rows.append(row)
            try:
                output = _original(path, *args, **kwargs)
                row.update(status="pass", generated_points=len(output[1]), duration_s=float(output[-1]))
                return output
            except Exception as exc:
                row.update(status="fail", error=f"{type(exc).__name__}: {exc}")
                raise
        planner.TOPP = observed
    return task.scene


def close_env(env):
    if env is not None:
        env.venv.close()
        env.venv.env_thread_pool.shutdown(wait=True)
