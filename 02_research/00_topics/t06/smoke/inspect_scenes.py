"""CPU only: target and container placement in the demos and in every eval archive.

inspect_scenes.py <official_dir> <out.json>
"""
import json, sys
from pathlib import Path
import numpy as np

O = Path(sys.argv[1]); T = "G1WholebodyLocomotionPickBetweenTablesTeleop-v0"


def load(root):
    eps = [json.loads(l) for l in (root / "meta/episodes.jsonl").read_text().splitlines() if l.strip()]
    eps.sort(key=lambda e: e["episode_index"])
    rows = []
    for e in eps:
        c = e["environment_config"]; c = json.loads(c) if isinstance(c, str) else c
        d = c["dr_state_dict"]; s = d["spatial"]
        rows.append(dict(idx=e["episode_index"], length=e.get("length"),
                         target=s["0"]["position"] + s["0"]["quaternion"], container=s["container_0"]["position"] + s["container_0"]["quaternion"],
                         robot=[*(s.get("g1_sonic") or {}).get("position", []), *((s.get("g1_sonic") or {}).get("quaternion") or [])],
                         scene=d["scene"].get("uid") if isinstance(d.get("scene"), dict) else None,
                         distractors=sorted(k for k in s if k not in ("0", "container_0", "g1_sonic"))))
    return rows


def yaw(q):
    w, x, y, z = q
    return float(np.degrees(np.arctan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z))))


demos = {d.name: load(d / T) for d in sorted((O / "demos").iterdir())}
sets = {f"current/{p.name}": load(p) for p in sorted((O / "SIMPLE-eval" / T).iterdir()) if p.is_dir()}
for d in sorted((O / "eval_history").iterdir()):
    for p in sorted((d / T).rglob("episodes.jsonl")):
        sets[f"{d.name}/{p.parent.parent.name}"] = load(p.parent.parent)
out = {}
ref = demos["2026-11-12"]


def box(rows, k):
    a = np.array([r[k][:3] for r in rows])
    return dict(x=[round(float(a[:, 0].min()), 3), round(float(a[:, 0].max()), 3)], y=[round(float(a[:, 1].min()), 3), round(float(a[:, 1].max()), 3)],
                z=[round(float(a[:, 2].min()), 3), round(float(a[:, 2].max()), 3)], yaw=[round(min(yaw(r[k][3:]) for r in rows)), round(max(yaw(r[k][3:]) for r in rows))])


for n, r in demos.items():
    same = sum(np.allclose(a["target"], b["target"], atol=1e-6) and np.allclose(a["container"], b["container"], atol=1e-6) for a, b in zip(r, ref))
    out[f"demos/{n}"] = dict(n=len(r), distinct=len({tuple(np.round(x["target"] + x["container"], 5)) for x in r}), same_as_current_by_index=same, target=box(r, "target"), container=box(r, "container"),
                             scenes=sorted({str(x["scene"]) for x in r}), length=[min(x["length"] for x in r), max(x["length"] for x in r)])
for n, rows in sets.items():
    m = []
    for x in rows:
        dt = [np.linalg.norm(np.subtract(x["target"][:2], d["target"][:2])) for d in ref]
        dc = [np.linalg.norm(np.subtract(x["container"][:2], d["container"][:2])) for d in ref]
        both = np.maximum(dt, dc); j = int(np.argmin(both))
        qd = abs(float(np.dot(x["target"][3:], ref[j]["target"][3:])))
        m.append(dict(nearest_demo=ref[j]["idx"], both_cm=round(100 * float(both[j]), 3), quat_dot=round(qd, 5), target_cm=round(100 * float(min(dt)), 3), container_cm=round(100 * float(min(dc)), 3)))
    out[n] = dict(n=len(rows), exact=sum(a["both_cm"] < 0.01 and a["quat_dot"] > 0.9999 for a in m), match=m, target=box(rows, "target"), container=box(rows, "container"),
                  scenes=sorted({str(x["scene"]) for x in rows}), target_xy=[[round(v, 4) for v in x["target"][:2]] for x in rows], container_xy=[[round(v, 4) for v in x["container"][:2]] for x in rows])
key = lambda x: tuple(np.round(x["target"][:2] + x["container"][:2], 4))
for lv in ("0", "1", "2", "hard"):
    out[f"distinct_target_container_over_archives_L{lv}"] = len({key(x) for n, r in sets.items() if n.endswith("level-" + lv) for x in r})
Path(sys.argv[2]).write_text(json.dumps(out, indent=1))
for k, v in out.items():
    if isinstance(v, dict) and "match" in v:
        print(k, "exact", v["exact"], "/", v["n"], "target", v["target"], "container", v["container"], v["scenes"], "\n   ", [(a["nearest_demo"], a["both_cm"], a["target_cm"], a["container_cm"]) for a in v["match"]])
    else:
        print(k, v)
