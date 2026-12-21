#!/usr/bin/env python3
"""(b) judgement, as pre-registered in README.md (bf83d329; precedence of overlapping rows
fixed 2026-12-21 before any (b) run). Written 2026-12-21 before the (b) training ran.

Inputs (each one evaluation of all 2,402 LIBERO-Plus Spatial tasks, trial 0, 350 steps,
saved initial state restored; ../retest/run.sh eval):
  A  ../lp/results/20261216-sp350-init (start, 0.674)
  B  ../retest/results/<date>-sp350-init-b (run-to-run baseline for sigma_u only)
  T  ../retest/results/<date>-ups100-s0-u20 (100 optimizer steps per update, update 20)
  C  ../retest/results/<date>-s0-u20 (retest seed 0, rt-s0r2, update 20)
Aggregate differences are exact fractions over 2,402 tasks. Base-task collapse is the
retest P2' rule (../retest/judge.py flags: T below half of A and drop >= 3 sigma_u).
Rows, checked in this order (the pre-registered table, overlaps resolved toward 하락):
  하락       T - A <= -5%p, or a base task collapses in T
  오름       T - A >= +5%p and T - C >= +5%p
  평평       |T - A| < 5%p and |T - C| < 5%p
  상대 상승  T - C >= +5%p and T - A < +5%p
  그 밖      anything else (recorded; the user decides)
Usage (stdlib only): python3 judge.py [--markdown OUT] [--json OUT]
"""
import argparse
import csv
import json
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
RT = HERE.parent / "retest"
import importlib.util  # noqa: E402

# ../retest/judge.py (load_tasks, units, compare, load_eval, find_run), loaded under its own name
_spec = importlib.util.spec_from_file_location("t03_retest_judge", RT / "judge.py")
rj = importlib.util.module_from_spec(_spec)
sys.modules["t03_retest_judge"] = rj
_spec.loader.exec_module(rj)

MIN = Fraction(5, 100)
CKPT = {"T": "/data/runs/rt-ups100-s0/libero_spatial_grpo_evo1/checkpoints/global_step_20/actor/model_state_dict/full_weights.pt",
        "C": "/data/runs/rt-s0r2/libero_spatial_grpo_evo1/checkpoints/global_step_20/actor/model_state_dict/full_weights.pt"}
NAME = {"T": "ups100-s0-u20", "C": "s0-u20"}


def load(d: Path, label: str, tasks: dict, ckpt):
    meta = json.loads((d / "run_meta.json").read_text())
    if meta.get("exit_code") != 0 or meta.get("mode") != "eval" or meta.get("lp_initstate") != 1 \
            or meta.get("max_steps") != rj.STEPS:
        raise rj.InputError(f"{label}: 평가 조건이 다름 {d.name}")
    got = meta.get("ckpt_path") or next((o.split("=", 1)[1] for o in meta.get("overrides", [])
                                        if o.startswith("runner.ckpt_path=")), None)
    if got != ckpt:
        raise rj.InputError(f"{label}: 체크포인트가 다름 {got}")
    out = {}
    with open(d / "episodes.csv", newline="") as f:
        for row in csv.DictReader(f):
            t = int(row["task_id"])
            if row["success_criterion"] != rj.CRITERION or int(row["trial_id"]) != 0 or t in out:
                raise rj.InputError(f"{label}: task {t} 기준·trial·중복 문제")
            out[t] = int(row["success"])
    if set(out) != set(tasks):
        raise rj.InputError(f"{label}: 과제 {len(set(tasks) - set(out))}개 누락")
    return out


def row(ta, tc, collapse):
    if ta <= -MIN or collapse:
        return "하락"
    if ta >= MIN and tc >= MIN:
        return "오름"
    if abs(ta) < MIN and abs(tc) < MIN:
        return "평평"
    if tc >= MIN and ta < MIN:
        return "상대 상승"
    return "그 밖"


def judge(a, b, t, c, tasks):
    n = len(tasks)
    sa, st_, sc = sum(a.values()), sum(t.values()), sum(c.values())
    ta, tc = Fraction(st_ - sa, n), Fraction(st_ - sc, n)
    us = rj.units(tasks)
    cmp_t = rj.compare(us, a, b, t)
    cmp_c = rj.compare(us, a, b, c)
    base_kind = next(k for k in cmp_t if k.startswith("base"))
    collapsed = sorted(u for u, r in cmp_t[base_kind].items() if r["collapse"])
    return {"n": n, "A": sa, "T": st_, "C": sc, "T_minus_A_pct": float(100 * ta), "T_minus_C_pct": float(100 * tc),
            "collapsed_base_tasks_T": collapsed, "row": row(ta, tc, bool(collapsed)),
            "aux_collapsed_base_tasks_C": sorted(u for u, r in cmp_c[base_kind].items() if r["collapse"]),
            "aux_per_base": {u: {"n": r["n"], "A": r["a"], "T": r["x"], "C": cmp_c[base_kind][u]["x"],
                                 "T_minus_C_pct": round(100 * (r["x"] - cmp_c[base_kind][u]["x"]) / r["n"], 1)}
                             for u, r in sorted(cmp_t[base_kind].items())}}


def render(r, dirs):
    lines = [f"# (b) 판정: **{r['row']}**", "",
             f"규칙: ratio/README.md(사전 기록 bf83d329, 겹침 순서 결과 전 고정). 입력: {', '.join(dirs)}", "",
             f"- 집계({r['n']}개 과제): A {r['A']} ({100 * r['A'] / r['n']:.1f}%), T {r['T']} ({100 * r['T'] / r['n']:.1f}%), "
             f"C {r['C']} ({100 * r['C'] / r['n']:.1f}%)",
             f"- T − A {r['T_minus_A_pct']:+.2f}%p, T − C {r['T_minus_C_pct']:+.2f}%p",
             f"- T의 원 과제 붕괴: {r['collapsed_base_tasks_T'] or '없음'}", "", "보조(판정 아님):",
             f"- C의 원 과제 붕괴: {r['aux_collapsed_base_tasks_C'] or '없음'}", "",
             "| 원 과제 | n | A | T | C | T − C (%p) |", "|---|---|---|---|---|---|"]
    for u, v in r["aux_per_base"].items():
        lines.append(f"| {u} | {v['n']} | {v['A']} | {v['T']} | {v['C']} | {v['T_minus_C_pct']:+.1f} |")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--markdown")
    ap.add_argument("--json")
    a = ap.parse_args()
    tasks = rj.load_tasks()
    A = rj.load_eval(rj.A_DIR, "A", tasks)["succ"]
    B = rj.load_eval(rj.find_run(rj.RESULTS, rj.B_NAME), "B", tasks)["succ"]
    dt, dc = rj.find_run(rj.RESULTS, NAME["T"]), rj.find_run(rj.RESULTS, NAME["C"])
    T = load(dt, "T", tasks, CKPT["T"])
    C = load(dc, "C", tasks, CKPT["C"])
    r = judge(A, B, T, C, tasks)
    md = render(r, [dt.name, dc.name])
    print(md)
    if a.markdown:
        Path(a.markdown).write_text(md)
    if a.json:
        Path(a.json).write_text(json.dumps(r, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
