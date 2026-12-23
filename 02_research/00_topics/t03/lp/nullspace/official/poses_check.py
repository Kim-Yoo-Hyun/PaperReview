"""Reads poses.sh's output: is condition I what README.md section 5 says? (stdlib only; exit 1 if not)
Usage: poses_check.py <results/<date>-poses> <N shim.jsonl of section 4> [--json OUT]"""
import json
import statistics as st
import sys
from pathlib import Path

d, nfile = Path(sys.argv[1]), sys.argv[2]
rd = lambda p: [json.loads(x) for x in open(p)]
U, I = ({r["task_id"]: r for r in rd(d / f"{c}.jsonl")} for c in "UI")
SU, SI, SN = ({r["robot"]: r for r in rd(p)} for p in (d / "U-shim.jsonl", d / "I-shim.jsonl", nfile))
q = lambda v: {"median": round(st.median(v), 3), "min": round(min(v), 3), "max": round(max(v), 3)}
rob = {t: f"MountedPanda{r['k']}" for t, r in I.items()}
drift = {t: max(abs(a - b) for a, b in zip(I[t]["rest_after_settle"], U[t]["rest_after_settle"])) for t in I}
touch = {t: SI[rob[t]]["touch"] for t in I if SI[rob[t]]["touch"]}
res = {
    "tasks": [len(U), len(I)],
    "I_arm_vs_named_max": max(r["arm_vs_named"] for r in I.values()),
    "I_rest_vs_saved_max": max(r["rest_vs_saved"] for r in I.values()),
    "U_arm_vs_saved_max": max(r["arm_vs_saved"] for r in U.values()),
    "arm_moves_in_settling_max": {"I": max(r["arm_after_settle_vs_start"] for r in I.values()), "U": max(r["arm_after_settle_vs_start"] for r in U.values())},
    "rest_differs_I_from_U_after_settling": {"max": max(drift.values()), "tasks_over_0.001": sum(v > 1e-3 for v in drift.values())},
    "touching_at_start": {str(t): [rob[t], v] for t, v in touch.items()},
    "distance_from_saved_pose_at_policy_start": {
        "I": {k: q([x["start_vs_saved"][k] for x in SI.values()]) for k in ("joint", "deg", "cm")},
        "N": {k: q([x[n] for x in SN.values()]) for k, n in (("joint", "joint_move"), ("deg", "hand_deg"), ("cm", "hand_cm"))}},
}
print(json.dumps(res, indent=1, ensure_ascii=False))
if "--json" in sys.argv:
    json.dump(res, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1, ensure_ascii=False)
sys.exit(not (res["tasks"] == [350, 350] and res["I_arm_vs_named_max"] < 1e-9 and res["I_rest_vs_saved_max"] < 1e-9 and res["U_arm_vs_saved_max"] < 1e-9))
