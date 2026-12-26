"""Start an authors' server script with another random seed: serve_seed.py <seed> <script> <arguments>

serve_psi0_simple.py seeds itself with 42 at every start, so repeated runs would draw the same noise in the same order.
A request that carries history["noise_seed"] (sim_eval.py --noise-seed, first query of an episode) restarts the noise from it.
"""
import runpy, sys
import torch
import psi.deploy.helpers as h
import psi.utils as u

seed, sys.argv = int(sys.argv[1]), sys.argv[2:]
f, d = u.seed_everything, h.RequestMessage.deserialize.__func__
u.seed_everything = lambda *a, **k: (print("seed", seed, flush=True), f(seed))[1]


def deserialize(cls, response):
    r = d(cls, response); s = r.history.pop("noise_seed", None) if isinstance(r.history, dict) else None
    if s is not None:
        torch.manual_seed(int(s)); print("noise seed", int(s), flush=True)
    return r


h.RequestMessage.deserialize = classmethod(deserialize)
runpy.run_path(sys.argv[0], run_name="__main__")
