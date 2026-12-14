# t03 LIBERO-Plus initial-state shim. Used only when lp/inside.sh is run with
# LP_INITSTATE=1, which puts this directory before /smoke/pyshim on PYTHONPATH.
# Nothing in the image, in the RLinf checkout or in ../smoke is modified.
#
# 1) Loads the smoke shim (/smoke/pyshim/sitecustomize.py) unchanged, so every
#    stage 1' patch applies as before.
# 2) RLinf v0.4 LiberoEnv._reconfigure (libero_env.py 815-817) restores the saved
#    initial state of the (task, trial) only when LIBERO_TYPE is not "plus". With
#    LIBERO_TYPE=plus the scene comes from env.reset() with the env's own seed, so
#    the envs of one GRPO group place the objects differently (check 1: 2.5-8 cm) and
#    the scene differs from the one the Evo-1 client evaluates (it calls
#    env.reset(); env.set_init_state(initial_states[episode])). This patch makes the
#    plus path call the same two lines as the standard path, after the original
#    _reconfigure: _get_reset_states() reads task_suite.get_task_init_states(task)[trial],
#    i.e. LIBERO-Plus's own mapping of each perturbed task to its saved states.
#    The 15 settling steps in reset() follow, as for standard LIBERO.
import importlib.abc
import importlib.util
import os
import sys

_SMOKE = "/smoke/pyshim/sitecustomize.py"
_spec = importlib.util.spec_from_file_location("t03_smoke_pyshim", _SMOKE)
_smoke = importlib.util.module_from_spec(_spec)
sys.modules["t03_smoke_pyshim"] = _smoke
_spec.loader.exec_module(_smoke)


def _patch_libero_env(mod):
    cls = mod.LiberoEnv
    orig = cls._reconfigure

    def _reconfigure(self, reset_state_ids, env_idx):
        orig(self, reset_state_ids, env_idx)
        if os.environ.get("LIBERO_TYPE") != "plus":
            return  # the original already restored the state
        init_state = self._get_reset_states(env_idx=env_idx)
        self.env.set_init_state(init_state=init_state, id=env_idx)
        if not getattr(cls, "_t03_initstate_logged", False):
            cls._t03_initstate_logged = True
            print("[t03 lp initshim] plus: saved initial state restored after reset", file=sys.stderr, flush=True)

    cls._reconfigure = _reconfigure


class _PostImportPatcher(importlib.abc.MetaPathFinder):
    NAME = "rlinf.envs.sim.libero.libero_env"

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
            _patch_libero_env(module)

        spec.loader.exec_module = exec_and_patch
        return spec


sys.meta_path.insert(0, _PostImportPatcher())
