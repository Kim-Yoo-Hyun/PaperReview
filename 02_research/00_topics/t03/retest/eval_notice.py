#!/usr/bin/env python3
"""Exit about --lead minutes before a training job of the t03 retest queue ends, i.e. before
its 60-update evaluation starts. Read-only.

Usage: eval_notice.py <retest dir> <queue log> <job, e.g. s0> [--lead 32] [--tail 30] [--once]
Predicted end = job start + Elapsed(n) + (60 - n) * (mean time of the last 5 updates) + tail.
Exit 0: notice. Exit 3: the job ended or the queue stopped before a notice.
"""
import argparse, datetime as dt, re, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from watch_ram import read_mem, steps_with_elapsed

ap = argparse.ArgumentParser()
ap.add_argument("rt", type=Path); ap.add_argument("queue_log", type=Path); ap.add_argument("job")
ap.add_argument("--lead", type=float, default=32.0); ap.add_argument("--tail", type=float, default=30.0)
ap.add_argument("--total", type=int, default=60); ap.add_argument("--once", action="store_true")
a = ap.parse_args()


def predict(d):
    rows = read_mem(d / "mem.csv")
    log = (d / "train.log").read_text(errors="replace") if (d / "train.log").exists() else ""
    e = {0: 0}
    for n, sec in steps_with_elapsed(log):
        if sec is not None:
            e[n] = sec
    n = max(e)
    if not rows or n == 0:
        return None
    k = max(0, n - 5)
    per = (e[n] - e[k]) / (n - k)
    return n, per, rows[0][0] + dt.timedelta(seconds=e[n] + (a.total - n) * per + a.tail)


while True:
    ds = sorted(d for d in (a.rt / "results").glob(f"*-{a.job}") if re.fullmatch(r"\d{8}-" + a.job, d.name))
    q = a.queue_log.read_text(errors="replace")
    p = predict(ds[-1]) if ds else None
    if a.once:
        print(ds[-1].name if ds else None, p and (p[0], round(p[1]), p[2].isoformat())); sys.exit(0)
    if "queue stopped" in q or (ds and (ds[-1] / "run_meta.json").exists()):
        print(f"{a.job}: training ended or queue stopped before a notice"); sys.exit(3)
    if p and (p[2] - dt.datetime.now()).total_seconds() <= a.lead * 60:
        print(f"NOTICE {dt.datetime.now():%m-%d %H:%M}: the 60-update eval after training {a.job} starts about {p[2]:%m-%d %H:%M} "
              f"(update {p[0]}/{a.total} seen, {p[1] / 60:.1f} min/update)"); sys.exit(0)
    time.sleep(20)
