"""CPU only: which demo archive were the weights trained on, and how do the eval scenes relate to the demos?

inspect_versions.py <official_dir> <out.json>   (psi:sm120 image, no network, no GPU)
"""
import glob, hashlib, json, sys
from pathlib import Path
import numpy as np, pandas as pd

O = Path(sys.argv[1]); T = "G1WholebodyLocomotionPickBetweenTablesTeleop-v0"
out = {}


def episodes(root):
    eps = [json.loads(l) for l in (root / "meta/episodes.jsonl").read_text().splitlines() if l.strip()]
    for e in eps:
        c = e.get("environment_config")
        e["conf"] = json.loads(c) if isinstance(c, str) else c
    return sorted(eps, key=lambda e: e["episode_index"])


def parquet_hash(root):
    h = hashlib.sha256()
    for p in sorted((root / "data").rglob("*.parquet")):
        d = pd.read_parquet(p)
        for k in ("action", "states"):
            if k in d:
                h.update(np.stack(d[k].to_numpy()).astype(np.float32).tobytes())
    return h.hexdigest()[:16]


def spatial(conf):
    s = conf["dr_state_dict"].get("spatial") or {}
    return {k: [*np.round(v["position"], 6).tolist(), *np.round(v["quaternion"], 6).tolist()] for k, v in s.items()
            if isinstance(v, dict) and v.get("position") is not None and v.get("quaternion") is not None}


# (a) normalisation constants saved in the checkpoints against every demo archive
field = {}
for name, pat in (("psi0", "weights/psi0/simple-checkpoints/*/run_config.json"), ("act", "weights/act/act-g1-simple/*/run_config.json")):
    c = json.loads(Path(glob.glob(str(O / pat))[0]).read_text())
    f = c["data"]["transform"]["field"]
    field[name] = f
    out.setdefault("run_config_field_keys", {})[name] = {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in f.items()}
vers = {}
for d in sorted((O / "demos").iterdir()):
    root = d / T
    info = json.loads((root / "meta/info.json").read_text())
    st = json.loads((root / "meta/stats_psi0.json").read_text())
    v = dict(episodes=info["total_episodes"], frames=info["total_frames"], fps=info["fps"], data_hash=parquet_hash(root),
             stats_keys={k: sorted(x) for k, x in st.items() if isinstance(x, dict)})
    for name, f in field.items():
        for part, key, lo, hi in (("action", "action", "action_min", "action_max"), ("states", "states", "state_min", "state_max")):
            if f.get(lo) is None or key not in st:
                continue
            a = np.r_[np.ravel(f[lo]), np.ravel(f[hi])]
            b = np.r_[np.ravel(st[key]["min"]), np.ravel(st[key]["max"])]
            n = len(np.ravel(st[key]["min"])); m = len(np.ravel(f[lo])); k = min(n, m)
            diff = np.abs(np.r_[np.ravel(f[lo])[:k] - np.ravel(st[key]["min"])[:k], np.ravel(f[hi])[:k] - np.ravel(st[key]["max"])[:k]])
            v[f"{name}_{part}_maxdiff"] = float(diff.max()); v[f"{name}_{part}_n_equal"] = f"{int((diff < 1e-6).sum())}/{2 * k}"
    vers[d.name] = v
out["demos"] = vers

# (b) scenes: demos vs eval levels, current and earlier eval archives
demo = {d.name: episodes(d / T) for d in sorted((O / "demos").iterdir())}
cur = demo["2026-11-12"]
out["demo_spatial_keys"] = sorted({k for e in cur for k in spatial(e["conf"])})
out["example_conf"] = cur[0]["conf"]
sets = {("current", l): O / "SIMPLE-eval" / T / l for l in sorted(p.name for p in (O / "SIMPLE-eval" / T).iterdir() if p.is_dir())}
for d in sorted((O / "eval_history").iterdir()):
    for p in sorted((d / T).rglob("episodes.jsonl")):
        sets[(d.name, str(p.parent.parent.relative_to(d / T)))] = p.parent.parent
res = {}
for (tag, lvl), root in sets.items():
    eps = episodes(root)
    sp = [spatial(e["conf"]) for e in eps]
    r = dict(n=len(eps), distinct=len({json.dumps(s, sort_keys=True) for s in sp}))
    for dname in ("2026-04-08", "2026-11-12"):
        ds = [spatial(e["conf"]) for e in demo[dname]]
        same_idx = near = 0; mind = []
        for i, s in enumerate(sp):
            objs = [k for k in s if not k.startswith("g1")]
            full = [all(k in t and np.allclose(s[k], t[k], atol=1e-4) for k in objs) for t in ds]
            near += any(full); same_idx += i < len(full) and full[i]
        r[f"object_pose_in_demos_{dname}"] = f"{near}/{len(sp)}"; r[f"same_index_{dname}"] = same_idx
    r["pos"] = [{k: v[:2] for k, v in s.items()} for s in sp]
    r["key"] = [hashlib.md5(json.dumps(s, sort_keys=True).encode()).hexdigest()[:8] for s in sp]
    r["non_spatial"] = {k: len({json.dumps(e["conf"]["dr_state_dict"].get(k), sort_keys=True) for e in eps}) for k in eps[0]["conf"]["dr_state_dict"]}
    res[f"{tag}/{lvl}"] = r
out["eval"] = res
Path(sys.argv[2]).write_text(json.dumps(out, indent=1))
for k, v in vers.items():
    print(k, {a: b for a, b in v.items() if a != "stats_keys"})
print(out["run_config_field_keys"]); print(out["demo_spatial_keys"])
for k, r in res.items():
    print(k, {a: b for a, b in r.items() if a not in ("pos",)})
