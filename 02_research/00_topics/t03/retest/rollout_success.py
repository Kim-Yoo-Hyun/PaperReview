#!/usr/bin/env python3
"""Exploration (not a verdict; README "탐색: 학습 rollout 성공률의 갱신별 변화", 2026-12-18).

For each training run, reads the update tables of train.log and takes `success_once`
(the 128 rollout episodes of that update, collected before that update's gradient step,
so update n shows the policy after n-1 updates on the training path: random tasks and
saved states, group 8). Puts them next to the seed's 60-update evaluation aggregate
(all 2,402 tasks, initial state 0, one trial each) and the start A.

Usage: python3 rollout_success.py [--csv OUT]   (stdlib only, read-only on results/)
"""
import argparse
import csv
import json
import re
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
A_SUMMARY = HERE.parent / "lp" / "results" / "20261216-sp350-init" / "summary.json"
RUNS = {0: ("20261217-s0r2", "20261218-s0-u60"),
        1: ("20261218-s1", "20261219-s1-u60"),
        2: ("20261219-s2", "20261220-s2-u60")}
STEP = re.compile(r"Global Step:\s+(\d+)/60")
SUCC = re.compile(r"success_once=([0-9.]+)")


def per_update(log: str):
    marks = list(STEP.finditer(log))
    out = {}
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(log)
        s = SUCC.search(log, m.end(), end)
        if s:
            out.setdefault(int(m.group(1)), float(s.group(1)))
    return out


def agg(summary: Path):
    d = json.loads(summary.read_text())
    for k in ("success_rate", "success_once", "aggregate", "rate"):
        if isinstance(d.get(k), (int, float)):
            return float(d[k])
    rows = list(csv.DictReader(open(summary.parent / "episodes.csv")))
    key = next(k for k in rows[0] if "success" in k)
    return sum(float(r[key]) > 0 for r in rows) / len(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", type=Path)
    a = ap.parse_args()
    a_rate = agg(A_SUMMARY)
    table = {}
    print(f"A (start, eval path) = {a_rate:.4f}")
    print("| seed | n | upd 1 | mean 1-10 | mean 11-20 | mean 21-30 | mean 31-40 | mean 41-50 | mean 51-60 "
          "| upd 60 | slope /10 upd | eval u60 |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for s, (train, ev) in RUNS.items():
        u = per_update((RES / train / "train.log").read_text(errors="replace"))
        table[s] = u
        xs = sorted(u)
        ys = [u[x] for x in xs]
        mx, my = st.mean(xs), st.mean(ys)
        slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        blocks = [st.mean([u[x] for x in xs if lo <= x <= lo + 9]) for lo in range(1, 61, 10)]
        e = agg(RES / ev / "summary.json")
        print(f"| {s} | {len(xs)} | {u.get(1, float('nan')):.3f} | " + " | ".join(f"{b:.3f}" for b in blocks)
              + f" | {u.get(60, float('nan')):.3f} | {slope * 10:+.3f} | {e:.3f} |")
    if a.csv:
        with open(a.csv, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["update"] + [f"s{s}_success_once" for s in RUNS])
            for n in range(1, 61):
                w.writerow([n] + [table[s].get(n, "") for s in RUNS])


if __name__ == "__main__":
    main()
