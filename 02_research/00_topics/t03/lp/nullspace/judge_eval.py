#!/usr/bin/env python3
"""(c) GPU evaluation judgement, as pre-registered in README.md section 2 (bf83d329, pool
order fixed in 212d363f before any GPU run). Written 2026-12-21 before either evaluation ran.

Inputs: results/<date>-eval-N and results/<date>-eval-U (run_eval.sh eval N|U): 350 Robot
Initial States tasks, trial 0, 350 steps, Evo-1 SFT, saved initial state restored.
Paired per task: b = U success and N failure, c = N success and U failure.
Exact two-sided McNemar test: p = min(1, 2 * P(X <= min(b, c))), X ~ Binomial(b + c, 1/2).
Difference U - N = (b - c) / 350.
  기전 확인   U - N >= +5%p (b - c >= 18) and p < 0.05
  반대        U - N <= -5%p and p < 0.05
  작은 효과   p < 0.05 and |U - N| < 5%p (counted as neither)
  확인 안 됨  p >= 0.05
Auxiliary (not the verdict): N against A's Robot subset (discordance, difference), U - N per
base task, and U's Robot rate against A's other categories.
Usage (stdlib only): python3 -I judge_eval.py [--markdown OUT] [--json OUT]
"""
import argparse
import csv
import json
import math
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
CATS = HERE.parent / "spatial_categories.csv"
A_DIR = HERE.parent / "results" / "20261216-sp350-init"
ROBOT = "Robot Initial States"
CRITERION = "rlinf-v0.4 libero-plus success_once within 350 sim steps (14-step chunks)"
STEM, PREFIX = "_and_place_it_on_the_plate", "pick_up_the_black_bowl_"
MIN_DIFF = Fraction(5, 100)
ALPHA = 0.05


class InputError(Exception):
    pass


def tasks():
    out = {}
    for r in csv.DictReader(open(CATS, newline="")):
        name = r["name"]
        base = name[len(PREFIX):name.index(STEM)] if STEM in name else name
        out[int(r["task_id"])] = (r["category"], base)
    return out


def find(cond):
    hits = sorted(p for p in RESULTS.glob(f"*-eval-{cond}") if p.is_dir())
    ok = [p for p in hits if (p / "run_meta.json").exists()
          and json.loads((p / "run_meta.json").read_text()).get("exit_code") == 0]
    if len(ok) != 1:
        raise InputError(f"eval-{cond}: 정상 종료한 결과 폴더가 {len(ok)}개 {[p.name for p in hits]}")
    return ok[0]


def load(d, ids, check_meta=None):
    if check_meta:
        m = json.loads((d / "run_meta.json").read_text())
        for k, v in check_meta.items():
            if m.get(k) != v:
                raise InputError(f"{d.name}: {k} = {m.get(k)!r}, 기대 {v!r}")
    out = {}
    for r in csv.DictReader(open(d / "episodes.csv", newline="")):
        t = int(r["task_id"])
        if t not in ids:
            continue
        if r["success_criterion"] != CRITERION or int(r["trial_id"]) != 0:
            raise InputError(f"{d.name}: task {t} 성공 기준 또는 trial이 다름")
        out[t] = int(r["success"])
    if set(out) != ids:
        raise InputError(f"{d.name}: Robot 과제 {len(ids - set(out))}개 누락")
    return out


def mcnemar_p(b, c):
    n, k = b + c, min(b, c)
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(math.comb(n, j) for j in range(k + 1)) / 2 ** n)


def verdict(diff, p):
    if p < ALPHA and diff >= MIN_DIFF:
        return "기전 확인"
    if p < ALPHA and diff <= -MIN_DIFF:
        return "반대"
    if p < ALPHA:
        return "작은 효과"
    return "확인 안 됨"


def judge(n_succ, u_succ, a_all, tk):
    ids = sorted(n_succ)
    n = len(ids)
    b = sum(u_succ[t] and not n_succ[t] for t in ids)
    c = sum(n_succ[t] and not u_succ[t] for t in ids)
    diff = Fraction(b - c, n)
    p = mcnemar_p(b, c)
    r = {"n": n, "N": sum(n_succ.values()), "U": sum(u_succ.values()), "b_U_only": b, "c_N_only": c,
         "diff_pct": float(100 * diff), "p": p, "verdict": verdict(diff, p)}
    if a_all is not None:
        a_rob = {t: a_all[t] for t in ids}
        r["aux_N_vs_A"] = {"A": sum(a_rob.values()), "D": sum(a_rob[t] != n_succ[t] for t in ids),
                           "diff_pct": round(100 * (sum(n_succ.values()) - sum(a_rob.values())) / n, 2)}
        other = {}
        for t, ok in a_all.items():
            cat = tk[t][0]
            if cat != ROBOT:
                s, m = other.get(cat, (0, 0))
                other[cat] = (s + ok, m + 1)
        r["aux_A_other_categories_pct"] = {k: round(100 * s / m, 2) for k, (s, m) in sorted(other.items())}
    per = {}
    for t in ids:
        base = tk[t][1]
        s = per.setdefault(base, {"n": 0, "N": 0, "U": 0})
        s["n"] += 1
        s["N"] += n_succ[t]
        s["U"] += u_succ[t]
    r["aux_per_base"] = {k: {**v, "diff_pct": round(100 * (v["U"] - v["N"]) / v["n"], 1)} for k, v in sorted(per.items())}
    return r


def render(r, dirs):
    lines = [f"# (c) GPU 평가 판정: **{r['verdict']}**", "",
             f"규칙: nullspace/README.md 2절(사전 기록 bf83d329, 평가 순서 고침 212d363f). 입력: {', '.join(dirs)}", "",
             f"- Robot {r['n']}개 과제: N {r['N']} ({100 * r['N'] / r['n']:.1f}%), U {r['U']} ({100 * r['U'] / r['n']:.1f}%)",
             f"- U만 성공 b = {r['b_U_only']}, N만 성공 c = {r['c_N_only']}, U − N = {r['diff_pct']:+.2f}%p, "
             f"정확 McNemar 양측 p = {r['p']:.4g}", "", "보조(판정 아님):"]
    if "aux_N_vs_A" in r:
        x = r["aux_N_vs_A"]
        lines.append(f"- N과 A의 Robot 부분: A {x['A']}, 엇갈림 {x['D']}, N − A {x['diff_pct']:+.2f}%p")
        lines.append(f"- A의 다른 범주 성공률(%): {r['aux_A_other_categories_pct']}")
    lines += ["", "| 원 과제 | n | N | U | U − N (%p) |", "|---|---|---|---|---|"]
    for k, v in r["aux_per_base"].items():
        lines.append(f"| {k} | {v['n']} | {v['N']} | {v['U']} | {v['diff_pct']:+.1f} |")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--markdown")
    ap.add_argument("--json")
    a = ap.parse_args()
    tk = tasks()
    ids = {t for t, (cat, _) in tk.items() if cat == ROBOT}
    dn, du = find("N"), find("U")
    n_succ = load(dn, ids, {"mode": "eval", "condition": "N", "lp_nullspace": 0, "lp_initstate": 1, "max_steps": 350})
    u_succ = load(du, ids, {"mode": "eval", "condition": "U", "lp_nullspace": 1, "lp_initstate": 1, "max_steps": 350})
    a_all = None
    if (A_DIR / "episodes.csv").exists():
        a_all = {int(r["task_id"]): int(r["success"]) for r in csv.DictReader(open(A_DIR / "episodes.csv", newline=""))}
    r = judge(n_succ, u_succ, a_all, tk)
    md = render(r, [dn.name, du.name])
    print(md)
    if a.markdown:
        Path(a.markdown).write_text(md)
    if a.json:
        Path(a.json).write_text(json.dumps(r, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
