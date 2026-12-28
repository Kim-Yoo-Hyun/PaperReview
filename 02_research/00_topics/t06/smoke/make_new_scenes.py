"""Stage 3 of t06: new L2 scenes for LocomotionPickBetweenTables with the authors' own randomizer. CPU only, no policy.

make_new_scenes.py <official dir> <out.json> <number>      in simple:20261027 through "uv run"
The authors' generator (simple.cli.dr_decoupled_wbc) resets the task with a demo's state and dr_level=2; it cannot start in the
official image (its viewer needs meshcat_shapes), so this calls the same task reset with explicit seeds (3000, 3001, ...; demo = number
of the draw modulo 99, demos of 2026-11-12, whose robot start is the one used in stage 2). A draw is kept if
  1. box x, y, yaw and basket x, y, yaw are inside the range (minimum to maximum) of the 99 demos, and
  2. for every evaluation scene the authors have published (levels 0, 1, 2, hard; all versions) and every scene kept before, the box or
     the basket is at least 0.5 cm away.
Written with every scene: distance to the nearest demo = the larger of the box and the basket distance (x, y), for the demo where it is smallest.
"""
import collections, json, random, sys
from pathlib import Path
import numpy as np
from simple.tasks.g1_wholebody_locomotion_pick_between_tables_teleop import G1WholebodyLocomotionPickBetweenTablesTaskTeleop as Task
from simple.cli.dr_decoupled_wbc import _make_sonic_config
from simple.utils import NumpyArrayEncoder

O, OUT, N = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]); sys.argv = sys.argv[:1]
T, FAR = "G1WholebodyLocomotionPickBetweenTablesTeleop-v0", 0.5


def load(root):
    eps = [json.loads(l) for l in (root / "meta/episodes.jsonl").read_text().splitlines() if l.strip()]
    conf = [e["environment_config"] for e in sorted(eps, key=lambda e: e["episode_index"])]
    return [json.loads(c) if isinstance(c, str) else c for c in conf]


def pose(c):                          # cm and degrees: box x, y, yaw, basket x, y, yaw
    out = []
    for k in ("0", "container_0"):
        s = c["dr_state_dict"]["spatial"][k]; w, x, y, z = s["quaternion"]
        out += [100 * s["position"][0], 100 * s["position"][1], float(np.degrees(np.arctan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z))))]
    return np.array(out)


def gap(p, Q):                        # larger of the two distances, to every row of Q; and both parts
    b, k = np.hypot(*(Q[:, 0:2] - p[0:2]).T), np.hypot(*(Q[:, 3:5] - p[3:5]).T)
    return np.maximum(b, k), b, k


demos = load(O / "demos/2026-11-12" / T); D = np.stack([pose(c) for c in demos]); lo, hi = D.min(0) - 1e-6, D.max(0) + 1e-6
roots = [p for p in sorted((O / "SIMPLE-eval" / T).iterdir()) if p.is_dir()] + sorted({p.parent.parent for d in (O / "eval_history").iterdir() for p in (d / T).rglob("episodes.jsonl")})
old = {str(p.relative_to(O)): [pose(c) for c in load(p)] for p in roots}; E = np.stack([p for v in old.values() for p in v]); names = [f"{n}/{i}" for n, v in old.items() for i in range(len(v))]
task = Task(split="train", render_hz=50, dr_level=0, sonic_config=_make_sonic_config())
out, why, i = [], collections.Counter(), -1
while len(out) < N:
    i += 1; seed = 3000 + i; src = demos[i % len(demos)]
    random.seed(seed); np.random.seed(seed)
    task.reset(options={"state_dict": src, "dr_level": 2})
    c = json.loads(json.dumps(task.state_dict(), cls=NumpyArrayEncoder)); p = pose(c)
    if not ((p >= lo) & (p <= hi)).all():
        why["outside the demo range"] += 1; continue
    g = gap(p, E)[0]; h = gap(p, np.array([o["pose"] for o in out]))[0] if out else np.array([np.inf])
    if g.min() < FAR or h.min() < FAR:
        why["within 0.5 cm of a published scene" if g.min() < FAR else "within 0.5 cm of a new scene"] += 1; continue
    d, b, k = gap(p, D); j = int(d.argmin())
    task.reset(options={"state_dict": c}); again = pose(json.loads(json.dumps(task.state_dict(), cls=NumpyArrayEncoder))); assert np.allclose(again, p, atol=1e-6), seed
    out.append(dict(scene=len(out), seed=seed, source_demo=i % len(demos), pose=[round(float(v), 4) for v in p], nearest_demo=j, nearest_demo_cm=round(float(d[j]), 3), box_cm=round(float(b[j]), 3), basket_cm=round(float(k[j]), 3),
                    box_to_nearest_box_cm=round(float(b.min()), 3), basket_to_nearest_basket_cm=round(float(k.min()), 3), nearest_published=names[int(g.argmin())], nearest_published_cm=round(float(g.min()), 3), config=c))
OUT.write_text(json.dumps(out))
A = np.array([o["pose"] for o in out]); q = lambda k: [round(float(v), 2) for v in np.percentile([o[k] for o in out], [0, 50, 100])]
print("draws", i + 1, "kept", len(out), "dropped", dict(why)); print("demo range", lo.round(2), hi.round(2)); print("new range ", A.min(0).round(2), A.max(0).round(2))
print("published scenes", len(E), "| nearest demo, min/median/max cm: both", q("nearest_demo_cm"), "box alone", q("box_to_nearest_box_cm"), "basket alone", q("basket_to_nearest_basket_cm"), "| nearest published scene", q("nearest_published_cm"))
L = [list(o["config"]["dr_state_dict"]["lighting"].values()) for o in out]; I = [x["light_intensity"] for y in L for x in y]
print("lights per scene", collections.Counter(map(len, L)), "intensity", round(min(I)), round(max(I)), "| demos", {round(x["light_intensity"]) for c in demos for x in c["dr_state_dict"]["lighting"].values()})
print("other objects per scene", collections.Counter(len(o["config"]["dr_state_dict"]["distractors"]) for o in out), "| glass tables", [o["scene"] for o in out if "lass" in o["config"]["dr_state_dict"]["material"]["table_material"]["path"]])
print("robot start equals the source demo", sum(np.allclose(o["config"]["dr_state_dict"]["spatial"]["g1_sonic"]["position"], demos[o["source_demo"]]["dr_state_dict"]["spatial"]["g1_sonic"]["position"], atol=1e-9) for o in out), "| same room", len({json.dumps([o["config"]["dr_state_dict"]["scene"][k] for k in ("name", "center_offset", "center_orientation")]) for o in out}))
