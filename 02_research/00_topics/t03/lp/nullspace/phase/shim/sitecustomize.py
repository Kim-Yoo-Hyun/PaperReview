# t03 (c) section 3 shim: apply the stale controller targets only while settling (S) or only
# while the policy acts (P). Used only by ../inside.sh. Loads ../../shim/sitecustomize.py
# unchanged (which loads initshim and /smoke/pyshim), then adds one switch per episode.
#
#   LP_PHASE  settling 15 steps   policy steps                      LP_NULLSPACE (inner shim)
#   N         stale               stale                             0   (as eval-N, no switch)
#   U         synced              synced to the restored pose       1   (as eval-U, no switch)
#   S         stale               synced to the pose at policy start 0  sync_null_target after step 15
#   P         synced              null-space target stale again     1   initial_joint := stale after step 15
# "stale" = what robosuite's reset left, i.e. the perturbed pose of MountedPanda<k>.
# The switch runs in the env worker right after the 15th step() that follows set_init_state
# (RLinf's settling steps, libero_env.py 847-853), so it moves no joint and changes no observation.
# P does not touch goal_ori: set_goal overwrites it at the first action with a rotation part
# (osc.py); the "first" log line below records that this is the case.
# Log lines (stderr), per episode:
#   [t03 phase] switch cond= robot= settle_zero= moved= to_stale= to_restored= to_now= pid=
#   [t03 phase] first cond= rot= pid=            first policy action, max |rotation part|
#   [t03 phase] probe cond= to_stale= to_restored= to_start= pid=   after 50 policy steps
import importlib.abc
import importlib.util
import os
import sys

COND = os.environ.get("LP_PHASE")
WANT = {"N": "0", "U": "1", "S": "0", "P": "1"}
if COND not in WANT or os.environ.get("LP_NULLSPACE") != WANT[COND]:
    raise SystemExit(f"[t03 phase shim] bad LP_PHASE={COND!r} LP_NULLSPACE={os.environ.get('LP_NULLSPACE')!r}")

_spec = importlib.util.spec_from_file_location("t03_nullspace_shim", "/lp/nullspace/shim/sitecustomize.py")
_inner = importlib.util.module_from_spec(_spec)
sys.modules["t03_nullspace_shim"] = _inner
_spec.loader.exec_module(_inner)

SETTLE, PROBE = 15, 50


def _patch_env_wrapper(mod):
    import numpy as np

    cls = mod.ControlEnv
    inner_set, inner_step = cls.set_init_state, cls.step

    def joints(env):
        return np.array(env.env.robots[0]._joint_positions, dtype=float)

    def gap(a, b):
        return float(np.max(np.abs(np.asarray(a, dtype=float) - np.asarray(b, dtype=float))))

    def say(kind, text):
        print(f"[t03 phase] {kind} cond={COND} {text} pid={os.getpid()}", file=sys.stderr, flush=True)

    def set_init_state(self, init_state):
        # set_init_state writes only the simulator state, so this is still reset's target.
        self._ph_stale = np.array(self.env.robots[0].controller.initial_joint, dtype=float)
        obs = inner_set(self, init_state)
        self._ph_restored, self._ph_n, self._ph_zero = joints(self), 0, True
        return obs

    def step(self, action):
        n = getattr(self, "_ph_n", None)
        if n is None:
            return inner_step(self, action)
        act = np.asarray(action, dtype=float).ravel()
        if n < SETTLE:
            self._ph_zero &= bool(np.all(act[:6] == 0))
        elif n == SETTLE:
            say("first", f"rot={float(np.max(np.abs(act[3:6]))):.6f}")
        out = inner_step(self, action)
        self._ph_n = n = n + 1
        ctrl = self.env.robots[0].controller
        if n == SETTLE:
            if COND == "S":
                _inner._nt.sync_null_target(self)
            elif COND == "P":
                ctrl.initial_joint = self._ph_stale.copy()
            q = self._ph_start = joints(self)
            t = ctrl.initial_joint
            say("switch", f"robot={getattr(self.env.robots[0], 'name', '?')} settle_zero={int(self._ph_zero)} "
                          f"moved={gap(q, self._ph_restored):.4f} to_stale={gap(t, self._ph_stale):.4f} "
                          f"to_restored={gap(t, self._ph_restored):.4f} to_now={gap(t, q):.4f}")
        elif n == SETTLE + PROBE:
            t = ctrl.initial_joint
            say("probe", f"to_stale={gap(t, self._ph_stale):.4f} to_restored={gap(t, self._ph_restored):.4f} "
                         f"to_start={gap(t, self._ph_start):.4f}")
        return out

    cls.set_init_state, cls.step = set_init_state, step


class _PhasePatcher(importlib.abc.MetaPathFinder):
    """In front of the inner shim's finder, so this patch is applied after its patch."""

    NAME = "liberoplus.liberoplus.envs.env_wrapper"

    def find_spec(self, name, path, target=None):
        if name != self.NAME:
            return None
        sys.meta_path.remove(self)
        try:
            spec = importlib.util.find_spec(name)
        finally:
            sys.meta_path.insert(0, self)
        if spec is None or spec.loader is None:
            return spec
        exec_module = spec.loader.exec_module

        def exec_and_patch(module):
            exec_module(module)
            _patch_env_wrapper(module)

        spec.loader.exec_module = exec_and_patch
        return spec


sys.meta_path.insert(0, _PhasePatcher())
