"""Start the authors' pi0.5 server script with three additions: serve_pi05.py <script> <arguments>

1. The released server never sets a seed, and seeding torch does not fix the noise because it is drawn inside compiled code.
   After a request with "noise_seed" (sim_eval.py --noise-seed, first query of an episode) the same standard normal noise is
   drawn here from that seed and handed over through the authors' own argument (Policy.infer(noise=...)).
2. The first request after a start is answered twice and the first answer dropped. The authors' Normalize overwrites its own
   constants (q99[ill_mask] = 1.0), so state values that never change in the demos enter as 0 in the first call and as about -1
   in all later ones. Training used the later form (all but the first sample of each data worker).
3. OpenTrashCan has no entry in the authors' training configs. It gets the entry of LocomotionPickBetweenTables with another
   name; all SIMPLE tasks there differ only in name and data path. Its normalisation values come from the checkpoint's own
   assets/norm_stats.json (third-party weights, ErvinZzz/simple-baselines-finetuned).
"""
import dataclasses, runpy, sys
import numpy as np
import openpi.policies.policy as P
import openpi.training.config as C

A, B = "G1WholebodyLocomotionPickBetweenTablesTeleop-v0", "G1WholebodyOpenTrashCanTeleop-v0"
a = C._CONFIGS_DICT[A]
assert B not in C._CONFIGS_DICT
C._CONFIGS_DICT[B] = dataclasses.replace(a, name=B, policy_metadata={"dataset": B},
                                         data=dataclasses.replace(a.data, repo_id=a.data.repo_id.replace(A, B), assets=C.AssetsConfig(asset_id=".")))
infer0 = P.Policy.infer
rng, first = None, True


def infer(self, obs, **k):
    global rng, first
    obs = dict(obs); s = obs.pop("noise_seed", None)
    if s is not None:
        rng = np.random.default_rng(int(s)); print("noise seed", int(s), flush=True)
    if rng is not None:
        c = self._model.config; k["noise"] = rng.standard_normal((c.action_horizon, c.action_dim), dtype=np.float32)
    if first:
        first = False; infer0(self, obs, **k)
    return infer0(self, obs, **k)


P.Policy.infer = infer
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")
