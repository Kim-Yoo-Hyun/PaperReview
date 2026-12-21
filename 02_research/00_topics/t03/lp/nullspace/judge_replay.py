#!/usr/bin/env python3
"""(c) CPU replay judgement, exactly as pre-registered in README.md section 1 (bf83d329).
Written while the replay ran, before any Robot-task value was read.

Rule (S sequence):
  mechanism   Robot median dee_max_cm >= 1.0 and >= 3 x control median, and
              Spearman(gap_target_rad, dee_max_cm) over Robot tasks >= 0.5
  joints only Robot median dq_max_rad >= 3 x control median, end effector rule not met
  none        both medians below 3 x control
  stop        Robot median dq_max_rad < 0.001 rad (U changes nothing): report before the GPU eval
  other       any other combination: recorded, the user decides
Usage: python3 judge_replay.py <replay.jsonl> [--markdown OUT] [--json OUT]   (stdlib only)
"""
import argparse
import json
import statistics as st


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(xs):
        j = i
        while j + 1 < len(xs) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(x, y):
    rx, ry = ranks(x), ranks(y)
    mx, my = st.mean(rx), st.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return num / den if den else float("nan")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("jsonl")
    ap.add_argument("--markdown")
    ap.add_argument("--json")
    a = ap.parse_args()
    recs = [json.loads(l) for l in open(a.jsonl)]
    rob = [r for r in recs if r["category"] == "Robot Initial States"]
    ctl = [r for r in recs if r["category"] != "Robot Initial States"]
    out = {"n_robot": len(rob), "n_control": len(ctl), "seqs": {}}
    for s in ("S", "Z"):
        def med(rs, k):
            return st.median(r["seqs"][s][k] for r in rs)
        d = {k: {"robot": med(rob, k), "control": med(ctl, k)}
             for k in ("gap_target_rad", "dq_settle_rad", "dq_max_rad", "dee_max_cm", "dee_end_cm")}
        d["spearman_gap_dee"] = spearman([r["seqs"][s]["gap_target_rad"] for r in rob],
                                         [r["seqs"][s]["dee_max_cm"] for r in rob])
        d["robot_dee_max_cm_q"] = [round(x, 3) for x in st.quantiles([r["seqs"][s]["dee_max_cm"] for r in rob], n=4)]
        d["robot_share_dee_ge_1cm"] = sum(r["seqs"][s]["dee_max_cm"] >= 1.0 for r in rob) / len(rob)
        d["gap_after_sync_max"] = max(r["seqs"][s]["gap_after_sync_rad"] for r in recs)
        reps = [r["seqs"][s] for r in ctl if "repeat_dq_max_rad" in r["seqs"][s]]
        d["repeat_max"] = {"dq": max(x["repeat_dq_max_rad"] for x in reps), "dee": max(x["repeat_dee_max_cm"] for x in reps)} if reps else None
        out["seqs"][s] = d
    S = out["seqs"]["S"]
    dee_ok = S["dee_max_cm"]["robot"] >= 1.0 and S["dee_max_cm"]["robot"] >= 3 * S["dee_max_cm"]["control"]
    dq_ok = S["dq_max_rad"]["robot"] >= 3 * S["dq_max_rad"]["control"]
    if S["dq_max_rad"]["robot"] < 0.001:
        verdict = "멈춤"
    elif dee_ok and S["spearman_gap_dee"] >= 0.5:
        verdict = "기전 있음 (CPU)"
    elif dq_ok and not dee_ok:
        verdict = "관절만 다름"
    elif not dq_ok and S["dee_max_cm"]["robot"] < 3 * S["dee_max_cm"]["control"]:
        verdict = "없음"
    else:
        verdict = "그 밖 (사용자가 정함)"
    out["verdict"] = verdict
    lines = [f"# (c) CPU 재생 판정: **{verdict}**", "",
             f"규칙: nullspace/README.md 1절(사전 기록 bf83d329). Robot {len(rob)}개, 대조 {len(ctl)}개.", "",
             "| 행동 열 | 값 (중앙값) | Robot | 대조 | Robot / 대조 |", "|---|---|---|---|---|"]
    for s, d in out["seqs"].items():
        for k in ("gap_target_rad", "dq_settle_rad", "dq_max_rad", "dee_max_cm", "dee_end_cm"):
            ro, co = d[k]["robot"], d[k]["control"]
            lines.append(f"| {s} | `{k}` | {ro:.4g} | {co:.4g} | {ro / co:.2f} |" if co else f"| {s} | `{k}` | {ro:.4g} | {co:.4g} | — |")
    for s, d in out["seqs"].items():
        lines += ["", f"- {s}: Spearman(`gap_target_rad`, `dee_max_cm`) = {d['spearman_gap_dee']:.3f}, "
                  f"Robot `dee_max_cm` 사분위 {d['robot_dee_max_cm_q']}, 1 cm 이상 {d['robot_share_dee_ge_1cm']:.2%}, "
                  f"맞춘 뒤 어긋남 최대 {d['gap_after_sync_max']}, 반복 차이 최대 {d['repeat_max']}"]
    md = "\n".join(lines) + "\n"
    print(md)
    if a.markdown:
        open(a.markdown, "w").write(md)
    if a.json:
        json.dump(out, open(a.json, "w"), indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
