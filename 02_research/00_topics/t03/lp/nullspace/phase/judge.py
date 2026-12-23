#!/usr/bin/env python3
"""(c) section 3 judgement, pre-registered in ../README.md section 3. Written 2026-12-23 before
either evaluation ran.

Conditions (350 Robot tasks, trial 0, 350 steps, Evo-1 SFT), paired per task:
  N, U  ../results/20261222-eval-N and -U (section 2, not run again)
  S     stale controller targets only while settling: the policy starts from the moved arm
  P     stale null-space target only while the policy acts: it starts from the restored pose
Two primary comparisons, exact two-sided McNemar, alpha 0.05 / 2 = 0.025 each:
  start pose effect      U - S >= +5%p (18 tasks net) and p < 0.025
  execution pull effect  U - P >= +5%p and p < 0.025
Rows, in order:
  그 밖             S - U or P - U >= +5%p with p < 0.025
  둘 다 원인         both effects
  시작 자세가 원인    only the start pose effect
  실행 중 끌림이 원인  only the execution pull effect
  함께일 때만        neither
An evaluation is used only if it exited 0, covers the 350 tasks, and every shim log line fits its
condition (shimcheck.log_faults, at least 352 switch lines).
Usage: python3 -B -I judge.py [--markdown OUT] [--json OUT]
"""
import argparse
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


je = module("t03_judge_eval", HERE.parent / "judge_eval.py")   # task table, loader, McNemar: unchanged
sc = module("t03_phase_shimcheck", HERE / "shimcheck.py")
ALPHA, NET, EPISODES = 0.025, 18, 352


def pair(x, y):
    """x - y, paired: tasks only x solved, tasks only y solved, difference and exact p."""
    b, c = sum(x[t] > y[t] for t in x), sum(x[t] < y[t] for t in x)
    return {"up": b, "down": c, "diff_pct": round(100 * (b - c) / len(x), 2), "net": b - c, "p": je.mcnemar_p(b, c)}


def row(us, up):
    def eff(r):
        return r["net"] >= NET and r["p"] < ALPHA

    if any(r["net"] <= -NET and r["p"] < ALPHA for r in (us, up)):
        return "그 밖"
    return {(True, True): "둘 다 원인", (True, False): "시작 자세가 원인",
            (False, True): "실행 중 끌림이 원인", (False, False): "함께일 때만"}[(eff(us), eff(up))]


def judge(s, tk):
    r = {"n": len(s["N"]), "success": {c: sum(s[c].values()) for c in "NUSP"},
         "U_minus_S": pair(s["U"], s["S"]), "U_minus_P": pair(s["U"], s["P"])}
    r["verdict"] = row(r["U_minus_S"], r["U_minus_P"])
    v = r["success"]
    r["aux"] = {"P_minus_S": pair(s["P"], s["S"]), "S_minus_N": pair(s["S"], s["N"]), "P_minus_N": pair(s["P"], s["N"]),
                "share_of_U_minus_N": {"S": round((v["U"] - v["S"]) / (v["U"] - v["N"]), 3),
                                       "P": round((v["U"] - v["P"]) / (v["U"] - v["N"]), 3)},
                "interaction_pct": round(100 * (v["S"] + v["P"] - v["N"] - v["U"]) / r["n"], 2)}
    per = {}
    for t in s["N"]:
        b = per.setdefault(tk[t][1], dict.fromkeys(("n", *"NUSP"), 0))
        b["n"] += 1
        for c in "NUSP":
            b[c] += s[c][t]
    r["aux"]["per_base"] = dict(sorted(per.items()))
    return r


def render(r, note):
    n, v = r["n"], r["success"]

    def line(k, x):
        return f"- {k}: {x['diff_pct']:+.2f}%p (앞만 성공 {x['up']}, 뒤만 성공 {x['down']}), 정확 McNemar 양측 p = {x['p']:.4g}"

    a = r["aux"]
    out = [f"# (c) 3절 판정: **{r['verdict']}**", "", f"규칙: nullspace/README.md 3절. {note}", "",
           "| 조건 | 안정화 | 정책 실행 | 성공 |", "|---|---|---|---|"]
    for c, x, y in (("N", "어긋남", "어긋남"), ("S", "어긋남", "맞춤"), ("P", "맞춤", "어긋남"), ("U", "맞춤", "맞춤")):
        out.append(f"| {c} | {x} | {y} | {v[c]}/{n} ({100 * v[c] / n:.1f}%) |")
    out += ["", line("시작 자세 효과 U − S", r["U_minus_S"]), line("실행 중 끌림 효과 U − P", r["U_minus_P"]),
            "", "보조(판정 아님):", line("P − S", a["P_minus_S"]), line("S − N", a["S_minus_N"]), line("P − N", a["P_minus_N"]),
            f"- U − N 가운데 몫: 시작 자세 {a['share_of_U_minus_N']['S']}, 실행 중 끌림 {a['share_of_U_minus_N']['P']} "
            f"(합이 1이 아니면 겹치거나 함께일 때 더 커진 것), 상호작용 S + P − N − U = {a['interaction_pct']:+.2f}%p",
            "", "| 원 과제 | n | N | S | P | U |", "|---|---|---|---|---|---|"]
    out += [f"| {k} | {b['n']} | {b['N']} | {b['S']} | {b['P']} | {b['U']} |" for k, b in a["per_base"].items()]
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--markdown")
    ap.add_argument("--json")
    a = ap.parse_args()
    tk = je.tasks()
    ids = {t for t, (cat, _) in tk.items() if cat == je.ROBOT}
    s, dirs, logs = {}, {}, {}
    for c in "NU":
        dirs[c] = je.find(c)
    je.RESULTS = HERE / "results"
    for c in "SP":
        dirs[c] = je.find(c)
        bad, cnt = sc.log_faults((dirs[c] / "eval.log").read_text(errors="replace"), c)
        logs[c] = cnt
        if bad or cnt["switch"] < EPISODES or cnt["probe"] < EPISODES:
            raise je.InputError(f"{dirs[c].name}: shim 로그가 조건과 다름 {cnt} {bad[:3]}")
    for c in "NUSP":
        s[c] = je.load(dirs[c], ids, {"mode": "eval", "condition": c, "lp_nullspace": sc.INNER[c],
                                      "lp_initstate": 1, "max_steps": 350})
    r = judge(s, tk)
    r["shim_log_counts"] = logs
    md = render(r, "입력: " + ", ".join(dirs[c].name for c in "NUSP"))
    print(md)
    if a.markdown:
        Path(a.markdown).write_text(md)
    if a.json:
        Path(a.json).write_text(json.dumps(r, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
