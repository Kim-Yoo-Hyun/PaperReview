"""Start an authors' server script with another random seed: serve_seed.py <seed> <script> <arguments>

serve_psi0_simple.py seeds itself with 42 at every start, so repeated runs would draw the same noise in the same order.
"""
import runpy, sys
import psi.utils as u

seed, sys.argv = int(sys.argv[1]), sys.argv[2:]
f = u.seed_everything
u.seed_everything = lambda *a, **k: (print("seed", seed, flush=True), f(seed))[1]
runpy.run_path(sys.argv[0], run_name="__main__")
