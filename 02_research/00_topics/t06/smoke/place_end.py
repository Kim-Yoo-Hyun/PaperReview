"""How did the 19 place failures of Psi0 on the two tables end? Added 2026-12-28, after the stage 2 results were known.

place_end.py <features dir> <stages.json> <demo episodes.jsonl> <replay results dir> <out.json>    in psi:sm120, no GPU, recorded states only
End state = contacts of the last 25 recorded steps (0.5 s): "holding" (hand on the box, box on nothing), "on target" (box touches the basket,
12 cm or less from it in x and y, basket still on its table, no finger on the box: the authors' condition), "outside" (box on the floor or
on the table), "other". "environment" = on target but judged a failure, or stopped by the time limit although the limit is shorter than
the successful demos.
"""
import glob, json, pathlib, re, sys
import numpy as np

LIMIT = 1200
longest = lambda b: max(map(len, "".join("1" if x else "0" for x in b).split("0")))


def end_state(z):
    on = lambda c: bool(z["c_obj_" + c][-25:].mean() > 0.5)
    off = np.abs(z["obj"][-1, :2] - z["con"][-1, :2]) * 100; down = bool(z["con"][-1, 2] < z["con"][0, 2] - 0.1)
    if (on("left") or on("right")) and not (on("table") or on("table2") or on("world")): end = "holding"
    elif on("con") and (off <= 12).all() and not down and not (on("lf") or on("rf")): end = "on target"
    elif on("world"): end = "outside, floor"
    elif on("table2") or on("table"): end = "outside, table"
    else: end = "other"
    d = np.linalg.norm(z["obj"][:, :2] - z["con"][:, :2], axis=1) * 100; hand = np.nonzero(z["c_obj_left"] | z["c_obj_right"])[0]
    return dict(end=end, steps=len(z["yaw"]), reached_limit=len(z["yaw"]) == LIMIT, last_hand_contact=int(hand[-1]) if len(hand) else None, box_to_basket_cm=round(float(d[-1]), 1), closest_cm=round(float(d.min()), 1),
                basket_on_floor=down, longest_success_condition_steps=longest(z["authors"]), touched_basket=bool(z["c_obj_con"].any()))


def main():
    F, J = pathlib.Path(sys.argv[1]), json.load(open(sys.argv[2]))
    K = {k: v for k, v in J.items() if v["task"] == "between_tables" and "-psi0-" in k}; assert len(K) == 90
    key = lambda k: re.search(r"-L(\d)now(\d)/(\d+)$", k).groups()
    table = {}
    for k, v in K.items():
        l, rep, i = key(k); table.setdefault(f"L{l}-{i}", {})[rep] = v["first_unfinished"] or "success"
    out = {}
    for k, v in K.items():
        if v["first_unfinished"] != "place": continue
        r, e = k.split("/"); out[k] = dict(end_state(np.load(F / r / f"ep{int(e):03d}.npz")), carry_finished=v["finished_at"]["carry"])
    rows = [json.loads(l)["length"] for l in open(sys.argv[3]) if l.strip()]
    rep = [json.loads(l) for p in sorted(glob.glob(f"{sys.argv[4]}/20261225-demo-fast*/episodes.jsonl")) for l in open(p)]; ok = sorted(e["steps"] for e in rep if e["success"])
    suc = [v for v in K.values() if v["success"]]; dur = [v["steps"] - v["finished_at"]["carry"] for v in suc]
    ends = {e: sum(v["end"] == e for v in out.values()) for e in sorted({v["end"] for v in out.values()})}
    env = [k for k, v in out.items() if v["end"] == "on target" or (v["reached_limit"] and LIMIT < max(ok))]
    left = sum(not v["success"] for v in K.values()) - len(env); place = len(out) - len(env)
    res = dict(per_scene=table, failures=out, ends=ends, time=dict(limit=LIMIT, reached_limit=sum(v["reached_limit"] for v in out.values()), replayed_demos_success_step=[ok[0], float(np.median(ok)), ok[-1], len(ok)],
               demo_rows=[min(rows), float(np.median(rows)), max(rows), len(rows)], demos_longer_than_limit=sum(x > LIMIT for x in rows), psi0_success_step=[min(v["steps"] for v in suc), float(np.median([v["steps"] for v in suc])), max(v["steps"] for v in suc)],
               psi0_carry_to_success=[min(dur), float(np.median(dur)), max(dur)], steps_left_after_carry=[min(LIMIT - v["carry_finished"] for v in out.values()), max(LIMIT - v["carry_finished"] for v in out.values())]),
               environment=env, place_left=place, failures_left=left, share=round(place / left, 3), go_on=place >= left / 2)
    json.dump(res, open(sys.argv[5], "w"), indent=1)
    for l in "012":
        print(f"L{l}", *(f"{i}: " + "/".join({"success": "o", "place": "P", "grasp": "G", "carry": "C"}[table[f"L{l}-{i}"][r]] for r in "123") for i in range(10)), sep="  ")
    print(json.dumps({k: v for k, v in res.items() if k not in ("per_scene", "failures")}, indent=1))
    for k, v in out.items(): print(k[9:], *(f"{a}={b}" for a, b in v.items() if a not in ("steps", "reached_limit")))


if __name__ == "__main__":
    main()
