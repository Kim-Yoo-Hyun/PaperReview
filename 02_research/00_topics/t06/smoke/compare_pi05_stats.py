"""CPU only: pi0.5 normalisation values. Which demo release and which script do they match?

compare_pi05_stats.py <official_dir> <used norm_stats.json> <third-party LPBT/model dir> <out.json>   (psi:sm120 image, no GPU)
openpi's own quantiles come from a running histogram, the released stats.json from the exact quantile; both are
compared. pi0.5 normalises with q01/q99 (use_quantile_norm), so q01/q99 are the values that matter.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

O, used, third, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
T = "G1WholebodyLocomotionPickBetweenTablesTeleop-v0"
KEYS = ("q01", "q99", "mean", "std")


def load(p):
    j = json.loads(Path(p).read_text())
    j = j.get("norm_stats", j)
    pick = lambda *n: next(j[k] for k in n if k in j)
    return {"state": pick("state", "states"), "actions": pick("actions", "action")}


src = {"used in stage 0": load(used), "third party norm_stats": load(third / "assets/norm_stats.json"),
       "third party stats.json": load(third / "normalizer/meta/stats.json")}
for d in sorted((O / "demos").iterdir()):
    src[f"demos {d.name} stats.json"] = load(d / T / "meta/stats.json")
    if d.name in ("2026-04-08", "2026-11-12"):   # recomputed from the rows, not read from the release
        fr = [pd.read_parquet(p, columns=["states", "action"]) for p in sorted((d / T / "data").rglob("*.parquet"))]
        rec = {}
        for name, col in (("state", "states"), ("actions", "action")):
            a = np.concatenate([np.stack(f[col].to_numpy()) for f in fr]).astype(np.float64)
            rec[name] = {"q01": np.quantile(a, .01, 0).tolist(), "q99": np.quantile(a, .99, 0).tolist(), "mean": a.mean(0).tolist(), "std": a.std(0).tolist()}
        src[f"demos {d.name} recomputed"] = rec
res = {}
ref = src["demos 2026-04-08 stats.json"]
for n, s in src.items():
    r = {}
    for part in ("state", "actions"):
        for k in KEYS:
            if k not in s[part] or k not in ref[part]:
                r[f"{part}.{k}"] = "missing"; continue
            a, b = np.ravel(s[part][k]).astype(float), np.ravel(ref[part][k]).astype(float)
            m = min(len(a), len(b)); e = np.abs(a[:m] - b[:m])
            span = np.ravel(ref[part]["q99"]).astype(float)[:m] - np.ravel(ref[part]["q01"]).astype(float)[:m]
            r[f"{part}.{k}"] = dict(n=[len(a), len(b)], equal_1e6=int((e < 1e-6).sum()), max=float(e.max()), argmax=int(e.argmax()),
                                    max_rel_span=float((e / np.maximum(span, 1e-6)).max()))
    res[n] = r
out.write_text(json.dumps(dict(against="demos 2026-04-08 stats.json", result=res, values={n: {p: {k: s[p].get(k) for k in KEYS} for p in s} for n, s in src.items()}), indent=1))
for n, r in res.items():
    print(n)
    for k, v in r.items():
        print("   ", k, v if isinstance(v, str) else f"n={v['n']} equal={v['equal_1e6']} max={v['max']:.5f} (dim {v['argmax']}) rel_span={v['max_rel_span']:.4f}")
