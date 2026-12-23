#!/usr/bin/env python3
"""Verdicts of README.md section 4 (stdlib only), written before any GPU run of this section.
The per-policy rule and the exact McNemar test are section 2's, imported from ../judge_eval.py unchanged.
  Q1 official script, Evo-1: judge_eval verdict; also whether N reproduces the published 49.14% (|N - 49.14| <= 7.5%p)
  Q2 SmolVLA:                judge_eval verdict; "판단 불가" if U < 10%
A run counts only with exit 0, all 350 tasks, and shim lines that fit its condition.
Usage: judge.py [--results DIR] [--markdown OUT] [--json OUT]
"""
import argparse
import csv
import importlib.util
import json
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("judge_eval", HERE.parent / "judge_eval.py")
je = importlib.util.module_from_spec(spec)
spec.loader.exec_module(je)
PUBLISHED, REPRO, FLOOR = 49.14, 7.5, 0.10
YES = "기전 확인"


def load(root, pol, cond, ids):
    dirs = [d for d in sorted(root.glob(f"*-eval-{pol}-{cond}")) if (d / "run_meta.json").exists()
            and json.loads((d / "run_meta.json").read_text())["exit_code"] == 0]
    if len(dirs) != 1:
        raise SystemExit(f"eval-{pol}-{cond}: 정상 종료한 폴더가 {len(dirs)}개")
    m = json.loads((dirs[0] / "run_meta.json").read_text())
    rows = list(csv.DictReader(open(dirs[0] / "episodes.csv", newline="")))
    shim = [json.loads(x) for x in open(dirs[0] / "shim.jsonl")]
    good = lambda x: (x["cond"] == cond and x["settle_zero"] and x["gap_before"] > 0
                      and (x["gap_after"] == x["gap_before"] if cond == "N" else x["gap_after"] < 1e-6 and x["joint_move"] < 1e-3))
    faults = [x["robot"] for x in shim if not good(x)]
    if m["condition"] != cond or m["policy"] != pol or {int(r["task_id"]) for r in rows} != ids or len(rows) != len(ids):
        raise SystemExit(f"{dirs[0].name}: 조건 또는 과제 목록이 다름")
    if faults or len(shim) != len(ids) or len({x["robot"] for x in shim}) != len(ids):
        raise SystemExit(f"{dirs[0].name}: shim 기록 {len(shim)}줄, 조건과 다른 줄 {len(faults)}개")
    med = {k: st.median(x[k] for x in shim) for k in ("joint_move", "hand_deg", "hand_cm")}
    return {int(r["task_id"]): int(r["success"]) for r in rows}, med, dirs[0].name


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", type=Path, default=HERE / "results")
    ap.add_argument("--markdown")
    ap.add_argument("--json")
    a = ap.parse_args()
    tk = je.tasks()
    ids = {t for t, (cat, _) in tk.items() if cat == je.ROBOT}
    res = {}
    for pol in ("evo1", "smolvla"):
        n, mn, dn = load(a.results, pol, "N", ids)
        u, mu, du = load(a.results, pol, "U", ids)
        r = je.judge(n, u, None, tk)
        r.update(dirs=[dn, du], N_pct=100 * r["N"] / r["n"], U_pct=100 * r["U"] / r["n"], start_N=mn, start_U=mu)
        res[pol] = r
    e, s = res["evo1"], res["smolvla"]
    e["published_reproduced"] = abs(e["N_pct"] - PUBLISHED) <= REPRO
    if s["U"] / s["n"] < FLOOR:
        s["verdict"] = "판단 불가"
    q1, q2 = e["verdict"] == YES, s["verdict"] == YES
    overall = ("공식 경로에도 있고, 정책 둘에서 확인" if q1 and q2 else "공식 경로에도 있음, 다른 정책에서는 확인 안 됨" if q1
               else "공식 경로에서는 확인 안 됨, SmolVLA에서는 확인" if q2 else "공식 경로와 SmolVLA 모두 확인 안 됨")
    L = [f"# (c) 4절 판정: **{overall}**", "", f"규칙: nullspace/README.md 4절. 입력: {', '.join(e['dirs'] + s['dirs'])}", "",
         "| 정책 (경로) | N | U | U − N | U만 / N만 성공 | p | 판정 |", "|---|---|---|---|---|---|---|"]
    for name, r in (("Evo-1 (공식 클라이언트)", e), ("SmolVLA (LeRobot 설정)", s)):
        L.append(f"| {name} | {r['N']}/{r['n']} ({r['N_pct']:.1f}%) | {r['U']}/{r['n']} ({r['U_pct']:.1f}%) | {r['diff_pct']:+.2f}%p | "
                 f"{r['b_U_only']} / {r['c_N_only']} | {r['p']:.3g} | {r['verdict']} |")
    L += ["", f"- 공개된 값 {PUBLISHED}% 재현: {'예' if e['published_reproduced'] else '아니오'} (N − 공개 값 {e['N_pct'] - PUBLISHED:+.2f}%p, 기준 ±{REPRO}%p)",
          *(f"- {p} N, 정책 시작 때 복원 자세에서 벗어난 정도(중앙값): 관절 {r['start_N']['joint_move']:.3f} rad, "
            f"손끝 {r['start_N']['hand_deg']:.1f}°, {r['start_N']['hand_cm']:.2f} cm" for p, r in res.items()),
          "", "| 원 과제 | n | Evo-1 N | Evo-1 U | SmolVLA N | SmolVLA U |", "|---|---|---|---|---|---|"]
    for b, v in e["aux_per_base"].items():
        w = s["aux_per_base"][b]
        L.append(f"| {b} | {v['n']} | {v['N']} | {v['U']} | {w['N']} | {w['U']} |")
    md = "\n".join(L) + "\n"
    print(md)
    if a.markdown:
        Path(a.markdown).write_text(md)
    if a.json:
        Path(a.json).write_text(json.dumps({"overall": overall, **res}, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
