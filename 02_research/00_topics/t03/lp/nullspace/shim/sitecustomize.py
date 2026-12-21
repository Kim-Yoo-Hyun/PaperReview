# t03 (c) null-space shim for the GPU evaluation of README.md section 2. Used only by
# ../inside.sh, which puts this directory first on PYTHONPATH. Nothing in the image, the
# RLinf checkout, ../../initshim or ../../../smoke is modified.
#
# 1) Loads ../../initshim/sitecustomize.py unchanged (it loads /smoke/pyshim itself), so the
#    A path (LP_INITSTATE=1: saved initial state restored after reset) applies as before.
# 2) LiberoPlus ControlEnv.set_init_state (env_wrapper.py 388-389) is wrapped in every
#    process, the spawned env workers included (RLinf venv.py 168-169 calls it there):
#    after the original, it logs the gap between the OSC null-space target and the restored
#    joints, and with LP_NULLSPACE=1 calls ../null_target.sync_null_target (condition U).
#    LP_NULLSPACE=0 (condition N) only logs. The 15 settling steps follow in both.
# 3) With env.eval.task_id_filter set, RLinf v0.4 builds the eval pool task by task, every
#    trial of the first task before the next task (libero_env.py 481-505 and
#    get_reset_state_ids_all), so 352 episodes would cover only the first few tasks. The
#    pool is reordered trial-major over the filtered tasks, as the unfiltered pool is
#    (utils.build_interleaved_eval_reset_state_ids): trial 0 of every filtered task first.
import importlib.abc
import importlib.util
import os
import sys

_INIT = "/lp/initshim/sitecustomize.py"
_spec = importlib.util.spec_from_file_location("t03_lp_initshim", _INIT)
_initshim = importlib.util.module_from_spec(_spec)
sys.modules["t03_lp_initshim"] = _initshim
_spec.loader.exec_module(_initshim)

_NT = "/lp/nullspace/null_target.py"
_spec = importlib.util.spec_from_file_location("t03_null_target", _NT)
_nt = importlib.util.module_from_spec(_spec)
sys.modules["t03_null_target"] = _nt
_spec.loader.exec_module(_nt)

MODE = os.environ.get("LP_NULLSPACE")
if MODE not in ("0", "1"):
    print(f"[t03 nullspace shim] LP_NULLSPACE must be 0 or 1, got {MODE!r}; shim not applied",
          file=sys.stderr, flush=True)


def _patch_env_wrapper(mod):
    cls = mod.ControlEnv
    orig = cls.set_init_state

    def set_init_state(self, init_state):
        obs = orig(self, init_state)
        before = _nt.null_target_gap(self)[0]
        if MODE == "1":
            _nt.sync_null_target(self)
            # observations do not change: the sync moves no joint, it resets controller targets
        after = _nt.null_target_gap(self)[0]
        robot = getattr(self.env.robots[0], "name", "?")
        print(f"[t03 nullspace] sync={MODE} robot={robot} gap_before={before:.4f} "
              f"gap_after={after:.4f} pid={os.getpid()}", file=sys.stderr, flush=True)
        return obs

    cls.set_init_state = set_init_state


def _patch_libero_env(mod):
    import numpy as np

    cls = mod.LiberoEnv
    orig = cls._compute_total_num_group_envs

    def _compute_total_num_group_envs(self):
        orig(self)
        if not (self.is_eval and self._valid_reset_state_ids is not None):
            return
        tids = sorted({int(t) for t in self.task_id_filter})
        bins, cum = self.trial_id_bins, self.cumsum_trial_id_bins
        pool = [(int(cum[t - 1]) if t > 0 else 0) + k
                for k in range(max(bins[t] for t in tids)) for t in tids if k < bins[t]]
        self._valid_reset_state_ids = np.array(pool, dtype=np.int64)
        print(f"[t03 nullspace shim] eval pool trial-major over {len(tids)} filtered tasks "
              f"({len(pool)} states)", file=sys.stderr, flush=True)

    cls._compute_total_num_group_envs = _compute_total_num_group_envs


_PATCHES = {"liberoplus.liberoplus.envs.env_wrapper": _patch_env_wrapper,
            "rlinf.envs.sim.libero.libero_env": _patch_libero_env}


class _ChainPatcher(importlib.abc.MetaPathFinder):
    """Runs after any earlier finder's patch (the initshim also patches libero_env)."""

    def find_spec(self, name, path, target=None):
        patch = _PATCHES.get(name)
        if patch is None:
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
            patch(module)

        spec.loader.exec_module = exec_and_patch
        return spec


if MODE in ("0", "1"):
    sys.meta_path.insert(0, _ChainPatcher())
