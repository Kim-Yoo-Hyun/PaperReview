"""Turn RLinf's per-episode LIBERO eval log lines into episodes.csv and per_task.csv.

Line format (rlinf/envs/sim/libero/utils.py, record_completed_episode_task_stats):
    [libero eval] task_id=3, trial_id=17, success=True
Each (task_id, trial_id) pair is counted once by RLinf; duplicates are skipped there.
"""
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

CRITERION = "rlinf-v0.4 libero success_once within 350 sim steps (14-step chunks)"
LINE = re.compile(r"\[libero eval\] task_id=(\d+), trial_id=(\d+), success=(True|False)")

log, out = Path(sys.argv[1]), Path(sys.argv[2])
rows = {}
for m in LINE.finditer(log.read_text(errors="replace")):
    key = (int(m.group(1)), int(m.group(2)))
    rows.setdefault(key, m.group(3) == "True")

with open(out / "episodes.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["task_id", "trial_id", "success", "success_criterion", "failure_code"])
    for (t, k), ok in sorted(rows.items()):
        w.writerow([t, k, int(ok), CRITERION, "" if ok else "unclassified"])

agg = defaultdict(lambda: [0, 0])
for (t, _), ok in rows.items():
    agg[t][0] += ok
    agg[t][1] += 1
with open(out / "per_task.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["task_id", "success", "total", "rate"])
    for t in sorted(agg):
        s, n = agg[t]
        w.writerow([t, s, n, round(s / n, 4)])
total = sum(n for _, n in agg.values())
print(f"episodes={total} pooled={sum(s for s, _ in agg.values()) / max(total, 1):.4f} tasks={len(agg)}")
