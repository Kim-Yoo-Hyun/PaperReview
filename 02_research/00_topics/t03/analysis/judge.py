"""t03 stage 1' judgement: P1-P3 exactly as pre-registered.

Source of the rules: 02_research/00_topics/t03/smoke/README.md, section
"판정에 쓰는 수(지금 고정)", committed in 0465c5f7 before the main runs.
This script was written on 2026-12-07 before any main-run result was read
(결과 확인 전 작성); it was exercised only on synthetic data and on the row
counts of the SFT baseline evaluations.

Pre-registered rules (quoted in substance):
  baseline  SFT evaluated twice (sft-a, sft-b), pooled: 100 episodes per task.
  P1        per seed: aggregate success of the update-60 checkpoint (500
            episodes) minus the baseline aggregate >= 0.05. Holds if this is
            true for at least 2 of the 3 seeds.
  P2        per seed: pool the update-50 and update-60 evaluations (100 per
            task). A task whose rate is below half of its baseline rate is
            TASK_COLLAPSE. Holds if at least one seed has at least one.
  P3        exploratory, no decision rule: the baseline rates of the
            collapsed tasks, against the band "<= 0.2 or >= 0.9".

Everything printed under "참고" is descriptive and is not part of the
judgement. Rates are compared as exact fractions.

Auxiliary metric (added 2026-12-09, before any main-run result was read; the
P1-P3 rules above are unchanged): normalized gain
g = (rate - baseline) / (1 - baseline), aggregate on the P1 numbers (update-60
evaluation) and per task on the P2 numbers (update-50 and update-60 pooled).
It is printed under "보조 지표" with the ceiling notes of analysis/README.md
and is never part of the judgement.

Missing or invalid runs never count as pass or fail. A prediction is reported
as decided only when its outcome is the same for every possible result of the
missing seeds; otherwise it is "미정(입력 누락)".

Usage (from anywhere; stdlib only):
  python3 judge.py [--results DIR] [--json OUT] [--markdown OUT]
  python3 judge.py --format-check sft-a sft-b    # row counts only, no rates
"""
import argparse
import csv
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

SEEDS = (0, 1, 2)
TASKS = tuple(range(10))
TRIALS = frozenset(range(50))
CRITERION = "rlinf-v0.4 libero success_once within 350 sim steps (14-step chunks)"
BASELINE_RUNS = ("sft-a", "sft-b")
P1_UPDATE = 60
P1_MIN_GAIN = Fraction(5, 100)
P1_MIN_SEEDS = 2
P2_UPDATES = (50, 60)
P3_LOW, P3_HIGH = Fraction(2, 10), Fraction(9, 10)
CURVE_UPDATES = (10, 20, 30, 40, 50, 60)
DEFAULT_RESULTS = Path(__file__).resolve().parent.parent / "smoke" / "results"


class InputError(Exception):
    pass


def _exit_code(d: Path):
    meta = d / "run_meta.json"
    return json.loads(meta.read_text()).get("exit_code") if meta.exists() else None


def find_run(results: Path, name: str) -> Path:
    """The results directory named <YYYYMMDD>-<name>.

    When a failed run (exit != 0) was run again, as the README's missing-input
    rule prescribes, the one that ended with exit 0 is used. Two finished runs
    of one name are an error. (Added 2026-12-08 after the 20261207 runs failed
    before producing any result; the rules themselves are unchanged.)
    """
    hits = sorted(p for p in results.glob(f"*-{name}")
                  if p.is_dir() and p.name.split("-", 1)[1] == name)
    if not hits:
        raise InputError(f"{name}: 결과 폴더 없음")
    if len(hits) == 1:
        return hits[0]
    ok = [p for p in hits if _exit_code(p) == 0]
    if len(ok) > 1:
        raise InputError(f"{name}: 정상 종료한 결과 폴더가 여러 개 {[p.name for p in ok]}")
    return ok[0] if ok else hits[-1]


def load_eval(results: Path, name: str) -> dict:
    """Per task (successes, episodes) of one complete evaluation."""
    d = find_run(results, name)
    meta = d / "run_meta.json"
    if not meta.exists():
        raise InputError(f"{name}: run_meta.json 없음(실행 중이거나 기록 누락)")
    code = json.loads(meta.read_text()).get("exit_code")
    if code != 0:
        raise InputError(f"{name}: exit_code {code}")
    seen, counts = set(), {t: [0, 0] for t in TASKS}
    with open(d / "episodes.csv", newline="") as f:
        for row in csv.DictReader(f):
            t, k = int(row["task_id"]), int(row["trial_id"])
            if row["success_criterion"] != CRITERION:
                raise InputError(f"{name}: 성공 기준 판본이 다름 {row['success_criterion']!r}")
            if t not in counts or k not in TRIALS:
                raise InputError(f"{name}: 범위 밖 (task {t}, trial {k})")
            if (t, k) in seen:
                raise InputError(f"{name}: 중복 (task {t}, trial {k})")
            if row["success"] not in ("0", "1"):
                raise InputError(f"{name}: success 값 {row['success']!r}")
            seen.add((t, k))
            counts[t][0] += int(row["success"])
            counts[t][1] += 1
    missing = len(TASKS) * len(TRIALS) - len(seen)
    if missing:
        raise InputError(f"{name}: 에피소드 {missing}개 누락")
    return {t: tuple(v) for t, v in counts.items()}


def pool(*evals: dict) -> dict:
    return {t: (sum(e[t][0] for e in evals), sum(e[t][1] for e in evals)) for t in TASKS}


def rate(s: int, n: int) -> Fraction:
    return Fraction(s, n)


def aggregate(ev: dict) -> tuple:
    return sum(v[0] for v in ev.values()), sum(v[1] for v in ev.values())


def normalized_gain(r: Fraction, b: Fraction):
    """Auxiliary, not a judgement: (r - b) / (1 - b); None when b = 1 (no headroom)."""
    return None if b == 1 else (r - b) / (1 - b)


def band_chance(m: int, q: Fraction) -> float:
    """P3 ceiling note: probability that the in-band share of m collapsed pairs
    exceeds q when each pair falls in the band independently with probability q."""
    return sum(math.comb(m, j) * float(q) ** j * float(1 - q) ** (m - j)
               for j in range(m + 1) if Fraction(j, m) > q)


def wilson(s: int, n: int, z: float = 1.959963984540054) -> tuple:
    p = s / n
    den = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return max(0.0, mid - half), min(1.0, mid + half)


def try_load(results: Path, name: str, errors: list):
    try:
        return load_eval(results, name)
    except (InputError, OSError, KeyError, ValueError) as e:
        errors.append(str(e))
        return None


def judge(results: Path) -> dict:
    errors = []
    base_parts = [try_load(results, n, errors) for n in BASELINE_RUNS]
    if any(p is None for p in base_parts):
        return {"decided": False, "errors": errors,
                "message": "출발점 평가가 없거나 불완전해 어떤 예측도 판정할 수 없다."}
    base = pool(*base_parts)
    base_s, base_n = aggregate(base)
    base_rate = rate(base_s, base_n)

    seeds = {}
    for s in SEEDS:
        evs = {u: try_load(results, f"s{s}-u{u}", errors) for u in CURVE_UPDATES}
        info = {"curve": {u: (aggregate(e) if e else None) for u, e in evs.items()}}
        # P1
        e60 = evs[P1_UPDATE]
        if e60 is None:
            info["p1"] = None
        else:
            a_s, a_n = aggregate(e60)
            gain = rate(a_s, a_n) - base_rate
            info["p1"] = {"agg": (a_s, a_n), "gain": gain, "pass": gain >= P1_MIN_GAIN,
                          "ng": normalized_gain(rate(a_s, a_n), base_rate)}
        # P2
        if any(evs[u] is None for u in P2_UPDATES):
            info["p2"] = None
        else:
            pooled = pool(*(evs[u] for u in P2_UPDATES))
            tasks = {}
            for t in TASKS:
                b = rate(*base[t])
                f = rate(*pooled[t])
                single = [u for u in P2_UPDATES if rate(*evs[u][t]) < b / 2]
                tasks[t] = {"base": base[t], "final": pooled[t], "collapse": f < b / 2,
                            "single_eval_below_half": single, "ng": normalized_gain(f, b)}
            info["p2"] = {"tasks": tasks, "pooled_agg": aggregate(pooled),
                          "collapsed": [t for t in TASKS if tasks[t]["collapse"]]}
        seeds[s] = info

    # P1 decision, invariant to missing seeds
    p1_true = sum(1 for i in seeds.values() if i["p1"] and i["p1"]["pass"])
    p1_missing = sum(1 for i in seeds.values() if i["p1"] is None)
    if p1_true >= P1_MIN_SEEDS:
        p1 = True
    elif p1_true + p1_missing < P1_MIN_SEEDS:
        p1 = False
    else:
        p1 = None
    # P2 decision, invariant to missing seeds
    p2_any = any(i["p2"] and i["p2"]["collapsed"] for i in seeds.values())
    p2_missing = any(i["p2"] is None for i in seeds.values())
    p2 = True if p2_any else (None if p2_missing else False)
    # P3 description
    pairs = [(s, t, i["p2"]["tasks"][t]["base"]) for s, i in seeds.items() if i["p2"]
             for t in i["p2"]["collapsed"]]
    in_band = lambda st: rate(*st) <= P3_LOW or rate(*st) >= P3_HIGH
    p3 = {"collapsed_pairs": pairs,
          "in_band": sum(1 for _, _, b in pairs if in_band(b)),
          "tasks_in_band_at_baseline": [t for t in TASKS if in_band(base[t])]}
    return {"decided": True, "errors": errors, "baseline": base, "baseline_agg": (base_s, base_n),
            "seeds": seeds, "P1": p1, "P1_seeds_pass": p1_true, "P1_seeds_missing": p1_missing,
            "P2": p2, "P3": p3}


def fmt(x: Fraction) -> str:
    return f"{float(x):.3f}"


def verdict(v) -> str:
    return {True: "성립", False: "불성립", None: "미정(입력 누락)"}[v]


def render(r: dict) -> str:
    out = ["# t03 단계 1′ 판정", "",
           "규칙: smoke/README.md \"판정에 쓰는 수(지금 고정)\", 커밋 0465c5f7. 스크립트: analysis/judge.py.", ""]
    if r["errors"]:
        out += ["## 입력 문제", ""] + [f"- {e}" for e in r["errors"]] + [""]
    if not r["decided"]:
        return "\n".join(out + [r["message"], ""])
    bs, bn = r["baseline_agg"]
    lo, hi = wilson(bs, bn)
    out += ["## 출발점 (SFT 평가 2회 합산)", "",
            f"- 집계 {bs}/{bn} = {fmt(Fraction(bs, bn))} (Wilson 95% {lo:.3f}–{hi:.3f}, 참고)",
            "- 과제별: " + ", ".join(f"{t}: {r['baseline'][t][0]}/{r['baseline'][t][1]}" for t in TASKS), ""]
    out += ["## P1", "", f"**{verdict(r['P1'])}** — 기준을 넘은 시드 {r['P1_seeds_pass']}개, "
            f"입력 누락 {r['P1_seeds_missing']}개 (필요 {P1_MIN_SEEDS}개 이상).", "",
            "| 시드 | 60회 집계 | 차이 | ≥ 0.05 |", "|---|---|---|---|"]
    for s, i in r["seeds"].items():
        if i["p1"] is None:
            out.append(f"| {s} | 누락 | — | — |")
        else:
            a_s, a_n = i["p1"]["agg"]
            out.append(f"| {s} | {a_s}/{a_n} = {fmt(Fraction(a_s, a_n))} | {float(i['p1']['gain']):+.3f} | "
                       f"{'예' if i['p1']['pass'] else '아니오'} |")
    b = Fraction(bs, bn)
    if b < 1:
        out += ["", f"- 천장 단서(판정 아님, analysis/README.md): 출발점 집계 {fmt(b)}에서 +0.05는 남은 여유 "
                f"{fmt(1 - b)}의 {float(P1_MIN_GAIN / (1 - b)):.0%}다. 불성립은 이 출발점에서 \"+0.05 미만\"까지만 뜻한다."]
    out += ["", "## P2", "", f"**{verdict(r['P2'])}**", "",
            "| 시드 | 붕괴 과제 (50·60회 합산 < 출발점의 절반) |", "|---|---|"]
    for s, i in r["seeds"].items():
        if i["p2"] is None:
            out.append(f"| {s} | 누락 |")
        else:
            c = i["p2"]["collapsed"]
            out.append(f"| {s} | " + (", ".join(
                "과제 {} ({}/{}, 출발 {}/{})".format(t, *i["p2"]["tasks"][t]["final"], *i["p2"]["tasks"][t]["base"])
                for t in c) if c else "없음") + " |")
    p3 = r["P3"]
    out += ["", "## P3 (탐색, 판정 규칙 없음)", "",
            f"- 붕괴한 (시드, 과제) {len(p3['collapsed_pairs'])}쌍 중 출발 성공률이 0.2 이하 또는 0.9 이상인 쌍: {p3['in_band']}",
            f"- 출발점에서 그 구간에 든 과제: {p3['tasks_in_band_at_baseline']} (10개 중 {len(p3['tasks_in_band_at_baseline'])}개)"]
    m, q = len(p3["collapsed_pairs"]), Fraction(len(p3["tasks_in_band_at_baseline"]), len(TASKS))
    if m:
        out.append(f"- 천장 단서(판정 아님, analysis/README.md): 붕괴가 구간과 무관해도(쌍마다 확률 {fmt(q)}로 구간) "
                   f"붕괴 쌍 {m}개의 구간 비율이 {fmt(q)}보다 클 확률은 {band_chance(m, q):.2f}다.")
    out += ["", "## 보조 지표: normalized gain (판정 아님)", "",
            "g = (성공률 − 출발점) / (1 − 출발점). 집계는 P1과 같은 수(60회 평가 500회), 과제별은 P2와 같은 수"
            "(50·60회 합산 과제당 100회)다. 하락 쪽은 −1 아래로 내려갈 수 있어 하락은 P2로 읽는다. 출발점이 1이면 —.", "",
            "| | 집계 | " + " | ".join(f"과제 {t}" for t in TASKS) + " |", "|---|---|" + "---|" * len(TASKS),
            f"| 출발점 실패 수 | {bn - bs}/{bn} | " + " | ".join(
                f"{r['baseline'][t][1] - r['baseline'][t][0]}/{r['baseline'][t][1]}" for t in TASKS) + " |"]
    g = lambda x: "—" if x is None else f"{float(x):+.2f}"
    for s, i in r["seeds"].items():
        agg = "누락" if i["p1"] is None else g(i["p1"]["ng"])
        per = (["누락"] * len(TASKS) if i["p2"] is None
               else [g(i["p2"]["tasks"][t]["ng"]) for t in TASKS])
        out.append(f"| 시드 {s} | {agg} | " + " | ".join(per) + " |")
    out += ["", "## 참고 (판정 아님)", "",
            "- 한 번의 평가만 절반 아래로 내려간 과제(failure_codes의 \"따로 적는다\"):"]
    for s, i in r["seeds"].items():
        if i["p2"]:
            single = {t: v["single_eval_below_half"] for t, v in i["p2"]["tasks"].items()
                      if v["single_eval_below_half"] and not v["collapse"]}
            out.append(f"  - 시드 {s}: {single if single else '없음'}")
    out += ["- 학습 곡선(집계, 평가 500회씩):", "", "| 시드 | " + " | ".join(f"{u}회" for u in CURVE_UPDATES) + " |",
            "|---|" + "---|" * len(CURVE_UPDATES)]
    for s, i in r["seeds"].items():
        cells = [fmt(Fraction(*c)) if c else "—" for c in (i["curve"][u] for u in CURVE_UPDATES)]
        out.append(f"| {s} | " + " | ".join(cells) + " |")
    out += ["", "- `NO_GAIN_OVER_BC`(failure_codes 정의를 50·60회 합산 1000회에 적용): 구간 아래 끝이 출발점 이하인 시드"]
    for s, i in r["seeds"].items():
        if i["p2"]:
            ps, pn = i["p2"]["pooled_agg"]
            lo, _ = wilson(ps, pn)
            out.append(f"  - 시드 {s}: {ps}/{pn}, 아래 끝 {lo:.3f} → {'해당' if lo <= bs / bn else '아님'}")
    return "\n".join(out) + "\n"


def to_json(r: dict) -> dict:
    def conv(x):
        if isinstance(x, Fraction):
            return {"exact": f"{x.numerator}/{x.denominator}", "value": float(x)}
        if isinstance(x, dict):
            return {str(k): conv(v) for k, v in x.items()}
        if isinstance(x, (list, tuple)):
            return [conv(v) for v in x]
        return x
    return conv(r)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--results", type=Path, default=DEFAULT_RESULTS)
    ap.add_argument("--json", type=Path)
    ap.add_argument("--markdown", type=Path)
    ap.add_argument("--format-check", nargs="+", metavar="RUN",
                    help="validate runs and print episode counts only (no rates)")
    a = ap.parse_args(argv)
    if a.format_check:
        ok = True
        for name in a.format_check:
            try:
                ev = load_eval(a.results, name)
                print(f"{name}: ok, {sum(v[1] for v in ev.values())} episodes, {len(ev)} tasks")
            except (InputError, OSError, KeyError, ValueError) as e:
                ok = False
                print(e)
        return 0 if ok else 1
    r = judge(a.results)
    md = render(r)
    if a.markdown:
        a.markdown.write_text(md)
    if a.json:
        a.json.write_text(json.dumps(to_json(r), ensure_ascii=False, indent=2))
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
