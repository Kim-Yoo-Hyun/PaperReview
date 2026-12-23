# README.md section 4 shim. On PYTHONPATH of the simulator clients only (../inside.sh); nothing in the
# image is modified. Wraps LIBERO-Plus ControlEnv (libero/libero/envs/env_wrapper.py), the class both
# clients create through OffScreenRenderEnv:
#   LPO_COND=N   as the official code: set_init_state writes the simulator state, controller targets stay
#   LPO_COND=U   the same, then ../../null_target.sync_null_target (unchanged from section 2)
#   LPO_COND=I   (section 5) the intended perturbation: the state is restored, then the seven arm joints go
#                back to the pose they had after reset() (MountedPanda<k>.init_qpos, no noise), at rest, and
#                sync_null_target sets the targets to that pose. Only the start pose differs from U.
# N and U go through this file too, so the sync call is the only difference between them.
# One JSON line per episode is appended to $LPO_LOG when the settling steps (LPO_SETTLE, all-zero arm
# action) are over: the target gap before/after, and how far the arm is from the restored pose at the
# moment the policy takes over (joints, hand rotation, hand position).
import importlib.abc
import importlib.util
import json
import os
import sys

COND, LOG = os.environ.get("LPO_COND"), os.environ.get("LPO_LOG")
SETTLE = int(os.environ.get("LPO_SETTLE", "10"))
NAME = "libero.libero.envs.env_wrapper"
if COND not in ("N", "U", "I") or not LOG:
    raise SystemExit(f"[t03 official shim] bad LPO_COND={COND!r} LPO_LOG={LOG!r}")


def _patch(mod):
    import numpy as np

    spec = importlib.util.spec_from_file_location("t03_null_target", "/ns/null_target.py")
    nt = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(nt)
    cls = mod.ControlEnv
    orig_set, orig_step = cls.set_init_state, cls.step

    def pose(env):
        robot = env.env.robots[0]
        robot.controller.update(force=True)
        return (np.array(robot._joint_positions, dtype=float), np.array(robot.controller.ee_pos, dtype=float),
                np.array(robot.controller.ee_ori_mat, dtype=float))

    def between(a, b):
        cos = np.clip((np.trace(a[2].T @ b[2]) - 1) / 2, -1, 1)
        return {"joint": float(np.max(np.abs(b[0] - a[0]))), "deg": float(np.degrees(np.arccos(cos))),
                "cm": float(100 * np.linalg.norm(b[1] - a[1]))}

    def keep_perturbed_pose(self, q_reset):
        robot, sim = self.env.robots[0], self.env.sim
        qi, vi = robot._ref_joint_pos_indexes, robot._ref_joint_vel_indexes
        saved, before = pose(self), np.array(sim.data.qpos)
        sim.data.qpos[qi], sim.data.qvel[vi] = q_reset, 0.0
        sim.forward()
        nt.sync_null_target(self)
        named = np.array(robot.robot_model.init_qpos, dtype=float)
        moved = np.delete(np.array(sim.data.qpos) - before, qi)
        touch = []  # arm or gripper against anything that is not the robot
        for c in sim.data.contact[:sim.data.ncon]:
            g = [sim.model.geom_id2name(x) or str(x) for x in (c.geom1, c.geom2)]
            own = [x.startswith(("robot0_", "gripper0_", "mount0_")) for x in g]
            if own[0] != own[1] and not g[own.index(True)].startswith("mount0_"):
                touch.append([*g, round(float(c.dist), 5)])
        self._t03.update(named_gap=float(np.max(np.abs(pose(self)[0] - named))), others_moved=float(np.max(np.abs(moved))),
                         start_vs_saved=between(saved, pose(self)), touch=touch)
        self.check_success()  # from here as in regenerate_obs_from_state
        self._post_process()
        self._update_observables(force=True)
        return self.env._get_observations()

    def set_init_state(self, init_state):
        q_reset = np.array(self.env.robots[0]._joint_positions, dtype=float)
        obs = orig_set(self, init_state)
        robot = self.env.robots[0]
        self._t03 = {"robot": getattr(robot, "name", "?"), "model": type(robot.robot_model).__name__, "cond": COND,
                     "gap_before": nt.null_target_gap(self)[0]}
        if COND == "U":
            nt.sync_null_target(self)
        elif COND == "I":
            obs = keep_perturbed_pose(self, q_reset)
        self._t03["gap_after"] = nt.null_target_gap(self)[0]
        self._t03_pose, self._t03_n, self._t03_zero = pose(self), 0, True
        return obs

    def step(self, action):
        n = getattr(self, "_t03_n", None)
        if n is not None and n < SETTLE:
            self._t03_zero &= bool(np.all(np.asarray(action, dtype=float).ravel()[:6] == 0))
        elif n == SETTLE:  # the policy's first action
            q, p, r = pose(self)
            q0, p0, r0 = self._t03_pose
            cos = np.clip((np.trace(r0.T @ r) - 1) / 2, -1, 1)
            self._t03.update(
                settle_zero=self._t03_zero, joint_move=float(np.max(np.abs(q - q0))),
                hand_deg=float(np.degrees(np.arccos(cos))), hand_cm=float(100 * np.linalg.norm(p - p0)),
                first_rot=float(np.max(np.abs(np.asarray(action, dtype=float).ravel()[3:6]))), pid=os.getpid())
            with open(LOG, "a") as f:
                f.write(json.dumps(self._t03) + "\n")
        if n is not None:
            self._t03_n = n + 1
        return orig_step(self, action)

    cls.set_init_state, cls.step = set_init_state, step


class _Finder(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path, target=None):
        if name != NAME:
            return None
        sys.meta_path.remove(self)
        spec = importlib.util.find_spec(name)
        exec_module = spec.loader.exec_module

        def exec_and_patch(module):
            exec_module(module)
            _patch(module)

        spec.loader.exec_module = exec_and_patch
        return spec


sys.meta_path.insert(0, _Finder())
