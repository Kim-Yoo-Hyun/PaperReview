"""CPU only: what changed between the April and the current demo archive?  compare_demos.py <official_dir>"""
import sys, collections
from pathlib import Path
import numpy as np, pandas as pd
O = Path(sys.argv[1]); T = "G1WholebodyLocomotionPickBetweenTablesTeleop-v0"
load = lambda d: [pd.read_parquet(p) for p in sorted((O / "demos" / d / T / "data").rglob("*.parquet"))]
a, b = load("2026-04-08"), load("2026-11-12")
print("columns only in April", sorted(set(a[0]) - set(b[0])), "only now", sorted(set(b[0]) - set(a[0])))
extra = collections.Counter(len(y) - len(x) for x, y in zip(a, b)); print("extra rows per demo", dict(extra))
for k in ("action", "states"):
    best = []; dims = np.zeros(np.stack(a[0][k]).shape[1])
    for x, y in zip(a, b):
        X, Y = np.stack(x[k]).astype(float), np.stack(y[k]).astype(float); n = len(X)
        off = min(range(0, max(1, len(Y) - n + 1)), key=lambda o: np.abs(X[: min(n, len(Y) - o)] - Y[o:o + n][: min(n, len(Y) - o)]).mean())
        m = min(n, len(Y) - off); d = np.abs(X[:m] - Y[off:off + m]); dims = np.maximum(dims, d.max(0)); best.append((off, float(d.max()), float(d.mean())))
    print(k, "best offsets", dict(collections.Counter(o for o, _, _ in best)), "max diff median/max over demos", np.median([m for _, m, _ in best]), max(m for _, m, _ in best),
          "demos identical", sum(m < 1e-5 for _, m, _ in best), "dims that differ", np.nonzero(dims > 1e-5)[0].tolist())
