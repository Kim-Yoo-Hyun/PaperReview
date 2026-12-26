"""Robot start pose written in the April demos (the data the weights were trained on), for every evaluation scene.

nearest_starts.py <official dir> <out.json>    standard library only, no GPU
For each scene of dr-level-0, 1 and 2 of LocomotionPickBetweenTables: the April demo whose target and container positions are
closest (root of the summed squared x and y differences of both), and its robot pose. "2026-11-12": the same for the current demos.
"""
import json, math, sys

T = "G1WholebodyLocomotionPickBetweenTablesTeleop-v0"
O = sys.argv[1]


def scenes(p):
    out = []
    for l in open(p):
        if l.strip():
            e = json.loads(l); c = e["environment_config"]; c = json.loads(c) if isinstance(c, str) else c
            s = c["dr_state_dict"]["spatial"]
            tgt = str(c["dr_state_dict"]["target"]["uid"]) if isinstance(c["dr_state_dict"].get("target"), dict) and "uid" in c["dr_state_dict"]["target"] else "0"
            out.append((int(e["episode_index"]), s["g1_sonic"], [*s[tgt]["position"][:2], *s["container_0"]["position"][:2]]))
    return sorted(out, key=lambda r: r[0])


demos = scenes(f"{O}/demos/2026-04-08/{T}/meta/episodes.jsonl")
res = {}
for lvl in ("dr-level-0", "dr-level-1", "dr-level-2", "2026-11-12"):
    r = res[lvl] = {}
    for i, robot, o in scenes(f"{O}/demos/{lvl}/{T}/meta/episodes.jsonl" if lvl[0] == "2" else f"{O}/SIMPLE-eval/{T}/{lvl}/meta/episodes.jsonl"):
        d, j = min((math.dist(o, x[2]), x[0]) for x in demos)
        p = next(x[1] for x in demos if x[0] == j)
        r[str(i)] = dict(demo=j, object_distance_cm=round(100 * d, 3), position=p["position"], quaternion=p["quaternion"], scene_position=robot["position"],
                         scene_quaternion=robot["quaternion"], forward_shift_cm=round(100 * (p["position"][0] - robot["position"][0]), 3))
json.dump(res, open(sys.argv[2], "w"), indent=1)
for l, r in res.items():
    print(l, [(i, v["demo"], v["object_distance_cm"], v["forward_shift_cm"]) for i, v in r.items()])
