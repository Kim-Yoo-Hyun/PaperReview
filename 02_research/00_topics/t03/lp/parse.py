"""Per-task and per-category success of one LIBERO-Plus Spatial evaluation (t03 check 2).

Reads RLinf's per-episode lines ("[libero eval] task_id=3, trial_id=0, success=True"),
keeps trial 0 of each task, and writes episodes.csv, per_category.csv and a comparison
with Evo-1's official Spatial numbers (libero-plus-eval/README.md, Evo-1 20208538).
The stop rule was recorded in the t03 card before any check 2 result (commit 471c2bd9):
stop when the 7-category mean differs from 67.42% by more than 5 points, or any category
by more than 15 points.

Usage: python -I parse.py <eval.log> <out dir> <max steps> <spatial_categories.csv>
"""
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

OFFICIAL = {"Background Textures": 86.43, "Camera Viewpoints": 38.03,
            "Language Instructions": 68.97, "Objects Layout": 67.53,
            "Light Conditions": 86.64, "Sensor Noise": 75.21, "Robot Initial States": 49.14}
OFFICIAL_MEAN = 67.42
STOP_MEAN, STOP_CATEGORY = 5.0, 15.0
LINE = re.compile(r"\[libero eval\] task_id=(\d+), trial_id=(\d+), success=(True|False)")

log, out, steps, cats = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4])
criterion = f"rlinf-v0.4 libero-plus success_once within {steps} sim steps (14-step chunks)"
category = {}
with open(cats, newline="") as f:
    for row in csv.DictReader(f):
        category[int(row["task_id"])] = row["category"]

rows, extra = {}, 0
for m in LINE.finditer(log.read_text(errors="replace")):
    t, k, ok = int(m.group(1)), int(m.group(2)), m.group(3) == "True"
    if k != 0:
        extra += 1
        continue
    rows.setdefault(t, ok)

with open(out / "episodes.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["task_id", "trial_id", "category", "success", "success_criterion", "failure_code"])
    for t in sorted(rows):
        w.writerow([t, 0, category.get(t, "?"), int(rows[t]), criterion, "" if rows[t] else "unclassified"])

agg = defaultdict(lambda: [0, 0])
for t, ok in rows.items():
    agg[category.get(t, "?")][0] += ok
    agg[category.get(t, "?")][1] += 1
missing = sorted(set(category) - set(rows))
report = {"criterion": criterion, "tasks_seen": len(rows), "tasks_expected": len(category),
          "missing_tasks": len(missing), "other_trials_dropped": extra, "categories": {}}
with open(out / "per_category.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["category", "success", "total", "rate_pct", "official_pct", "diff_pct"])
    for c in OFFICIAL:
        s, n = agg.get(c, (0, 0))
        r = 100 * s / n if n else float("nan")
        w.writerow([c, s, n, round(r, 2), OFFICIAL[c], round(r - OFFICIAL[c], 2)])
        report["categories"][c] = {"success": s, "total": n, "rate_pct": round(r, 2),
                                   "diff_pct": round(r - OFFICIAL[c], 2)}
rates = [v["rate_pct"] for v in report["categories"].values()]
mean = sum(rates) / len(rates)
report["category_mean_pct"] = round(mean, 2)
report["mean_diff_pct"] = round(mean - OFFICIAL_MEAN, 2)
report["stop"] = bool(missing) or abs(mean - OFFICIAL_MEAN) > STOP_MEAN or any(
    abs(v["diff_pct"]) > STOP_CATEGORY for v in report["categories"].values())
(out / "summary.json").write_text(json.dumps(report, indent=1, ensure_ascii=False))
print(json.dumps(report, ensure_ascii=False))
