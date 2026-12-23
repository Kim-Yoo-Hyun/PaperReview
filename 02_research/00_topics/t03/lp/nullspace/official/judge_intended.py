#!/usr/bin/env python3
"""Verdicts of README.md section 5 (stdlib only), written before any GPU run of condition I.
N and U are section 4's runs, not repeated. Loading, the exact McNemar test and the thresholds are
judge.py's and ../judge_eval.py's, imported unchanged.
  A  I against N: does the public path's score differ from the score at the intended perturbation?
  B  U against I: does the intended perturbation lower success?
A run counts only with exit 0, all 350 tasks and shim lines that fit its condition; for I also: the arm at
the named pose and nothing else moved by the change.
Usage: judge_intended.py [--results DIR] [--markdown OUT] [--json OUT]
"""
import argparse
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("judge4", HERE / "judge.py")
j4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(j4)
je = j4.je
A = {"기전 확인": "N이 의도한 교란의 값보다 낮음", "반대": "N이 의도한 교란의 값보다 높음",
     "작은 효과": "작은 차이", "확인 안 됨": "차이를 확인하지 못함"}
B = {"기전 확인": "의도한 교란이 성공률을 낮춤", "반대": "의도한 교란에서 더 높음",
     "작은 효과": "작은 차이", "확인 안 됨": "차이를 확인하지 못함"}
OVERLAP = {479, 516, 518}  # the gripper overlaps a bowl at the start (poses_check.py, before any GPU run)


def compare(lo, hi, tk, names):
    """hi - lo, with the section 2 rule; plus the same by original task and without the overlapping tasks."""
    r = je.judge(lo, hi, None, tk)
    d = [v["diff_pct"] for v in r["aux_per_base"].values()]
    up, down = sum(x > 0 for x in d), sum(x < 0 for x in d)
    keep = [t for t in lo if t not in OVERLAP]
    b, c = sum(hi[t] and not lo[t] for t in keep), sum(lo[t] and not hi[t] for t in keep)
    return {"verdict": names[r["verdict"]], "diff_pct": r["diff_pct"], "p": r["p"], "hi_only": r["b_U_only"], "lo_only": r["c_N_only"],
            "by_original_task": {"up": up, "down": down, "p": je.mcnemar_p(up, down)},
            "without_overlap": {"n": len(keep), "diff_pct": 100 * (b - c) / len(keep), "p": je.mcnemar_p(b, c)}}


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
        s, start, dirs = {}, {}, {}
        for c in "NUI":
            s[c], start[c], dirs[c] = j4.load(a.results, pol, c, ids)
        shim = [json.loads(x) for x in open(a.results / dirs["I"] / "shim.jsonl")]
        if bad := [x["robot"] for x in shim if not (x["named_gap"] < 1e-6 and x["others_moved"] == 0)]:
            raise SystemExit(f"{dirs['I']}: 의도한 자세가 아닌 과제 {len(bad)}개")
        base = {}
        for t in ids:
            base.setdefault(tk[t][1], []).append(t)
        res[pol] = {"n": len(ids), "success": {c: sum(s[c].values()) for c in "NUI"}, "dirs": dirs, "I_minus_N": compare(s["N"], s["I"], tk, A),
                    "U_minus_I": compare(s["I"], s["U"], tk, B),
                    "per_original_task": {b: {"n": len(v), **{c: sum(s[c][t] for t in v) for c in "NIU"}} for b, v in sorted(base.items())}}
    title = {"evo1": "Evo-1 (공식 클라이언트)", "smolvla": "SmolVLA (LeRobot 설정)"}
    L = ["# (c) 5절 판정: 의도한 교란에서의 점수", "", "규칙: nullspace/README.md 5절. N과 U는 4절의 실행이다.", "",
         "| 정책 | N (코드 그대로) | I (의도한 교란) | U (교란 없음) |", "|---|---|---|---|"]
    for p, r in res.items():
        L.append(f"| {title[p]} | " + " | ".join(f"{r['success'][c]}/{r['n']} ({100 * r['success'][c] / r['n']:.1f}%)" for c in "NIU") + " |")
    L += ["", "| 정책 | 비교 | 차이 | 한쪽만 성공 | p | 판정 | 원 과제 10개 (오름/내림, p) | 겹치는 3개를 뺀 차이 (p) |", "|---|---|---|---|---|---|---|---|"]
    for p, r in res.items():
        for key, label in (("I_minus_N", "I − N"), ("U_minus_I", "U − I")):
            x = r[key]; o, w = x["by_original_task"], x["without_overlap"]
            L.append(f"| {title[p]} | {label} | {x['diff_pct']:+.2f}%p | {x['hi_only']} / {x['lo_only']} | {x['p']:.3g} | **{x['verdict']}** | "
                     f"{o['up']}/{o['down']}, {o['p']:.3g} | {w['diff_pct']:+.2f}%p ({w['p']:.3g}) |")
    L += ["", "| 원 과제 | n | Evo-1 N / I / U | SmolVLA N / I / U |", "|---|---|---|---|"]
    for b, v in res["evo1"]["per_original_task"].items():
        w = res["smolvla"]["per_original_task"][b]
        L.append(f"| {b} | {v['n']} | {v['N']} / {v['I']} / {v['U']} | {w['N']} / {w['I']} / {w['U']} |")
    md = "\n".join(L) + "\n"
    print(md)
    if a.markdown:
        Path(a.markdown).write_text(md)
    if a.json:
        Path(a.json).write_text(json.dumps(res, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
