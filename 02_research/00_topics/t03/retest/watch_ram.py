#!/usr/bin/env python3
"""Host-RAM watch for the t03 retest main run (read-only on the result files).

For every training job (results/<date>-s<seed>[rN]) it records the peak host RAM of each
update window, using run.sh's 2 s mem.csv and the "Global Step: N/60" tables in train.log.
An update's window ends at job start + "Elapsed" of its table, live and with --replay:
train.log is block-buffered, so a table can show up one or more updates late. "Step Time" in
the table is a running mean (Elapsed / N), not the time of one update. Eval jobs get one peak
per job.

Exits so that the caller is notified:
  10  a mem.csv sample of any queue job is above --limit GiB
  11  steady rise in one training job: median of the last 5 update peaks minus the median
      of updates 2-6 >= --rise GiB (checked from update 11 on, so the windows do not overlap)
  12  queue stopped at a failed job
   0  queue done
Usage: watch_ram.py <retest dir> <queue log> <out csv> [--limit 57] [--rise 2.0] [--since ISO]
       watch_ram.py --replay <train result dir>
"""
import argparse
import csv
import datetime as dt
import re
import statistics
import sys
import time
from pathlib import Path

STEP = re.compile(r"Global Step:\s+(\d+)/(\d+)")
ELAPSED = re.compile(r"Elapsed:\s+((?:\d+:)?\d+:\d+)")
TRAIN = re.compile(r"^\d{8}-s\d+(r\d+)?$")
EVAL = re.compile(r"^\d{8}-s\d+-u60$")


def ts(s):
    return dt.datetime.fromisoformat(s)


def read_mem(p: Path):
    rows = []
    if p.exists():
        with open(p, newline="") as f:
            for r in csv.DictReader(f):
                try:
                    rows.append((ts(r["time"]), float(r["host_used_gib"]), float(r["env_rss_sum_gib"])))
                except (KeyError, ValueError):
                    pass
    return rows


def steps_with_elapsed(log: str):
    out = []
    for m in STEP.finditer(log):
        e = ELAPSED.search(log, m.end(), m.end() + 400)
        sec = None
        if e:
            parts = [int(x) for x in e.group(1).split(":")]
            sec = sum(v * 60 ** i for i, v in enumerate(reversed(parts)))
        out.append((int(m.group(1)), sec))
    return out


def peak(rows, t0, t1):
    w = [r for r in rows if t0 < r[0] <= t1]
    return (max(r[1] for r in w), max(r[2] for r in w)) if w else (None, None)


def replay(d: Path):
    rows = read_mem(d / "mem.csv")
    log = (d / "train.log").read_text(errors="replace")
    t_start, prev, seen = rows[0][0], rows[0][0] - dt.timedelta(seconds=1), set()
    for n, sec in steps_with_elapsed(log):
        if n in seen or sec is None:
            continue
        seen.add(n)
        t = t_start + dt.timedelta(seconds=sec)
        h, e = peak(rows, prev, t)
        print(f"update {n}: {prev:%H:%M:%S}-{t:%H:%M:%S} host max {h} env rss sum max {e}")
        prev = t
    h, e = peak(rows, prev, rows[-1][0])
    print(f"after last table: host max {h}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--replay", type=Path)
    ap.add_argument("rt", nargs="?", type=Path)
    ap.add_argument("queue_log", nargs="?", type=Path)
    ap.add_argument("out", nargs="?", type=Path)
    ap.add_argument("--limit", type=float, default=57.0)
    ap.add_argument("--rise", type=float, default=2.0)
    ap.add_argument("--since", default=None, help="only jobs whose launch.json is newer (ISO time)")
    ap.add_argument("--limit-from", default=None, help="ignore --limit samples before this local time (already reported)")
    ap.add_argument("--no-rise-for", action="append", default=[], help="job dir name whose rise was already reported")
    a = ap.parse_args()
    if a.replay:
        replay(a.replay)
        return 0
    since = ts(a.since).timestamp() if a.since else time.time()
    res = a.rt / "results"
    state = {}  # job dir name -> {"boundary": datetime, "seen": set, "peaks": [(n, host)]}
    new = not a.out.exists()
    out = open(a.out, "a", newline="")
    w = csv.writer(out)
    if new:
        w.writerow(["job", "update", "window_start", "window_end", "host_max_gib", "env_rss_sum_max_gib"])
        out.flush()
    while True:
        jobs = sorted(d for d in res.iterdir() if d.is_dir() and (d / "launch.json").exists()
                      and (d / "launch.json").stat().st_mtime >= since and (TRAIN.match(d.name) or EVAL.match(d.name)))
        for d in jobs:
            rows = read_mem(d / "mem.csv")
            if not rows:
                continue
            st = state.setdefault(d.name, {"boundary": rows[0][0] - dt.timedelta(seconds=1), "seen": set(),
                                          "peaks": [], "done": False})
            hi = max(rows, key=lambda r: r[1])
            fresh = [r for r in rows if a.limit_from is None or r[0] >= ts(a.limit_from)]
            top = max(fresh, key=lambda r: r[1]) if fresh else None
            if top and top[1] > a.limit:
                hi = top
                print(f"ALERT limit: {d.name} host {hi[1]} GiB at {hi[0]:%m-%d %H:%M:%S} (> {a.limit})", flush=True)
                return 10
            finished = (d / "run_meta.json").exists()
            if TRAIN.match(d.name) and not st["done"]:
                log = (d / "train.log").read_text(errors="replace") if (d / "train.log").exists() else ""
                for n, sec in steps_with_elapsed(log):
                    if n in st["seen"] or sec is None:
                        continue
                    now = rows[0][0] + dt.timedelta(seconds=sec)
                    if now > rows[-1][0]:
                        continue
                    st["seen"].add(n)
                    h, e = peak(rows, st["boundary"], now)
                    w.writerow([d.name, n, f"{st['boundary']:%m-%d %H:%M:%S}", f"{now:%m-%d %H:%M:%S}", h, e])
                    out.flush()
                    st["peaks"].append((n, h))
                    st["boundary"] = now
                    p = [x for _, x in st["peaks"] if x is not None]
                    if len(p) >= 11 and d.name not in a.no_rise_for:
                        early, late = statistics.median(p[1:6]), statistics.median(p[-5:])
                        if late - early >= a.rise:
                            print(f"ALERT rise: {d.name} median of last 5 update peaks {late:.2f} GiB vs "
                                  f"updates 2-6 {early:.2f} GiB (+{late - early:.2f} >= {a.rise})", flush=True)
                            return 11
                if finished:
                    h, e = peak(rows, st["boundary"], rows[-1][0])
                    w.writerow([d.name, "after-last", f"{st['boundary']:%m-%d %H:%M:%S}", f"{rows[-1][0]:%m-%d %H:%M:%S}", h, e])
                    out.flush()
                    st["done"] = True
            elif EVAL.match(d.name) and finished and not st["done"]:
                w.writerow([d.name, "eval", f"{rows[0][0]:%m-%d %H:%M:%S}", f"{rows[-1][0]:%m-%d %H:%M:%S}", hi[1], max(r[2] for r in rows)])
                out.flush()
                st["done"] = True
        q = a.queue_log.read_text(errors="replace") if a.queue_log.exists() else ""
        if "queue stopped" in q:
            print("ALERT queue stopped: " + [l for l in q.splitlines() if "queue stopped" in l][-1], flush=True)
            return 12
        if "queue done" in q:
            print("queue done", flush=True)
            return 0
        time.sleep(10)


if __name__ == "__main__":
    sys.exit(main())
