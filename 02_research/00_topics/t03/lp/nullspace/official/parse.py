"""Client logs -> episodes.csv and summary.json (stdlib only). Exit 1 if a task is missing or repeated.
Usage: parse.py <run folder> <policy> <category word> <limit> <spatial_categories.csv>"""
import csv
import json
import re
import statistics as st
import sys
from pathlib import Path

out, pol, cat, limit, cats = Path(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
CRIT = {"evo1": "env.step done within 660 steps after 10 no-op steps (Evo-1 libero-plus-eval 2e245dc8)",
        "smolvla": "check_success() within 280 steps after 10 no-op steps (LeRobot 0.4.4 libero_spatial)"}[pol]
want = [r for r in csv.DictReader(open(cats, newline="")) if cat in r["category"].lower()]
want = {int(r["task_id"]): r for r in (want[:limit] if limit else want)}
rows, bad = {}, []
for f in sorted([*out.glob("client*/**/*.txt"), *out.glob("client*.txt")]):
    for m in re.finditer(r"Task (\d+) \| \d+ task \| Episode 1: (Success|Fail)(?: \| steps (\d+))?", f.read_text()):
        t = int(m[1])
        if t in rows or t not in want:
            bad.append(t)
        rows[t] = {"task_id": t, "name": want.get(t, {}).get("name", "?"), "trial_id": 0, "seed": 0 if pol == "evo1" else 1000,
                   "success": int(m[2] == "Success"), "steps": m[3] or "", "success_criterion": CRIT, "failure_code": ""}
missing = sorted(set(want) - set(rows))
with open(out / "episodes.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, ["task_id", "name", "trial_id", "seed", "success", "steps", "success_criterion", "failure_code"])
    w.writeheader()
    w.writerows(rows[t] for t in sorted(rows))
shim = [json.loads(x) for x in open(out / "shim.jsonl")] if (out / "shim.jsonl").exists() else []
med = {k: round(st.median(x[k] for x in shim), 5) for k in ("gap_before", "gap_after", "joint_move", "hand_deg", "hand_cm")} if shim else {}
s = {"policy": pol, "tasks": len(rows), "success": sum(r["success"] for r in rows.values()), "missing": missing,
     "repeated_or_unexpected": bad, "shim_lines": len(shim), "median_at_policy_start": med}
(out / "summary.json").write_text(json.dumps(s, indent=1))
print(json.dumps(s))
sys.exit(bool(missing or bad or len(shim) != len(want)))
