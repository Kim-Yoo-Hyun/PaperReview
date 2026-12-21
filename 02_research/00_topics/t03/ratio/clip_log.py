#!/usr/bin/env python3
"""(b) clip record per update. Exploration, not used in the verdict (README "clip 비율 기록",
user decision 2026-12-21, written before any (b) result): did the added compute get cut by the clip?

  T: ../retest/results/*-ups100-s0/train.log  (update_epoch 10, 100 optimizer steps per update)
  C: ../retest/results/20261217-s0r2/train.log, updates 1-20  (update_epoch 2, 20 steps per update)

Values come from the update tables of train.log through ../retest/log_check.py per_update (used
unchanged; its update-counter pattern is fixed at "/60", so it is widened here for the 20-update run).
RLinf logs one value per update: the mean over every micro batch of every epoch of that update
(embodied_fsdp_actor_worker.py run_training), so a per-epoch rise inside T is not visible.

Writes results/clip-per-update.csv and results/clip-per-update.md. Stdlib only, read-only inputs.
  python3 -B -I clip_log.py [--t TRAIN_LOG] [--out-prefix PATH]   (--t is for tests)
"""
import argparse
import csv
import importlib.util
import json
import re
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = HERE.parent / "retest" / "results"
C_LOG = RES / "20261217-s0r2" / "train.log"
N = 20
COLS = ["actor/clip_fraction", "actor/approx_kl", "actor/ratio_abs", "actor/grad_norm", "success_once"]


def load_log_check():
    spec = importlib.util.spec_from_file_location("t03_log_check", HERE.parent / "retest" / "log_check.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.STEP = re.compile(r"Global Step:\s+(\d+)/\d+")
    return mod


def find_t():
    hits = sorted(RES.glob("*-ups100-s0/train.log"))
    if len(hits) != 1:
        raise SystemExit(f"T train.log: expected one *-ups100-s0 folder, found {len(hits)}")
    meta = hits[0].parent / "run_meta.json"
    if not meta.exists() or json.loads(meta.read_text()).get("exit_code") != 0:
        raise SystemExit(f"T run not finished with exit 0: {meta}")
    return hits[0]


def rows(lc, path):
    data = lc.per_update(Path(path).read_text(errors="replace"))
    missing = [n for n in range(1, N + 1) if n not in data]
    if missing:
        raise SystemExit(f"{path}: updates missing {missing}")
    return {n: data[n] for n in range(1, N + 1)}


def summary(v):
    return f"{st.median(v):.4g} ({min(v):.3g}–{max(v):.3g})"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--t")
    ap.add_argument("--out-prefix", default=str(HERE / "results" / "clip-per-update"))
    a = ap.parse_args()
    lc = load_log_check()
    t_path = Path(a.t).resolve() if a.t else find_t()
    t, c = rows(lc, t_path), rows(lc, C_LOG)

    with open(a.out_prefix + ".csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["run", "update"] + COLS)
        for name, d in (("T", t), ("C", c)):
            for n in range(1, N + 1):
                w.writerow([name, n] + [d[n][k] for k in COLS])

    short = [k.split("/")[-1] for k in COLS]
    md = ["# (b) clip 비율, 갱신별 (탐색, 판정에 쓰지 않음)", "",
          f"- T: `{t_path.relative_to(HERE.parent) if t_path.is_relative_to(HERE.parent) else t_path}`"
          " (update_epoch 10)",
          f"- C: `{C_LOG.relative_to(HERE.parent)}` 갱신 1–{N} (update_epoch 2)",
          "- 값은 RLinf가 갱신마다 남긴 한 갱신 안 모든 micro batch의 평균이다. epoch별 값은 없다.", "",
          "| 갱신 | clip T | clip C | KL T | KL C | ratio_abs T | ratio_abs C |", "|---|---|---|---|---|---|---|"]
    for n in range(1, N + 1):
        md.append(f"| {n} | {t[n]['actor/clip_fraction']:.4g} | {c[n]['actor/clip_fraction']:.4g} | "
                  f"{t[n]['actor/approx_kl']:.4g} | {c[n]['actor/approx_kl']:.4g} | "
                  f"{t[n]['actor/ratio_abs']:.4g} | {c[n]['actor/ratio_abs']:.4g} |")
    md += ["", f"갱신 1–{N}의 중앙값 (최소–최대):", "",
           "| | " + " | ".join(short) + " |", "|---" * (len(COLS) + 1) + "|"]
    for name, d in (("T", t), ("C", c)):
        md.append(f"| {name} | " + " | ".join(summary([d[n][k] for n in d]) for k in COLS) + " |")
    Path(a.out_prefix + ".md").write_text("\n".join(md) + "\n")
    print(f"clip record: {a.out_prefix}.csv, .md")


if __name__ == "__main__":
    main()
