"""t03 retest judgement: the pre-training check and P1'-P3' exactly as pre-registered.

Source of the rules: retest/README.md, sections "기준선: 실행끼리의 흔들림" and
"판정에 쓰는 수" (pre-registered in e09eeef0, corrected before any run in 20575f20).
Written on 2026-12-16 before any retest run (결과 확인 전 작성); exercised only on
synthetic data (test_judge.py) and on the row counts of the start evaluation A.

Inputs (each one evaluation of all 2,402 LIBERO-Plus Spatial tasks, trial 0, 350 steps,
saved initial state restored):
  A        ../lp/results/20261216-sp350-init (the start; its value is used alone)
  B        results/<date>-sp350-init-b       (same weights; the run-to-run baseline only)
  trained  results/<date>-s<s>-u60, s = 0, 1, 2 (60-update checkpoint, one evaluation)

Units: base task (primary, 10) = task name up to "_and_place_it_on_the_plate";
category (7) and base task x category cell (70) are auxiliary.

Run-to-run size per unit u (n_u tasks): D_u = tasks where A and B differ,
sigma_u = sqrt(max(D_u, 1)) / n_u.

Rule applied to a unit, start A against another evaluation X of the same tasks:
  collapse  X rate < half of A rate, and drop (A - X) >= 3 sigma_u
  decline   drop >= 3 sigma_u, not below half ("고른 하락", recorded, not a verdict)
Compared exactly on integer counts: 2 s_X < s_A, and (s_A - s_X) > 0 with
(s_A - s_X)^2 >= 9 max(D_u, 1).

  check  (before training) X = B. Every unit's collapse and decline counts are the false
         positives. Any collapse or decline of a base task -> stop before training and
         the user decides. With X = B the drop and D_u come from the same two runs, so
         the 3 sigma condition is a sign test on the discordant tasks.
  P1'    per seed: aggregate(trained) - aggregate(A) >= 0.05. Holds if true for at least
         2 of the 3 seeds; read as row 3 (all 3) or 3b (2) of analysis/README.md.
  P2'    per seed: a base task with collapse. Holds if at least one seed has one.
  P3'    exploratory: collapsed (seed, cell) pairs whose A rate is <= 0.2 or >= 0.9,
         against the share of cells in that band at the start.
Missing or invalid runs never count as pass or fail; a prediction is decided only when
its outcome is the same for every possible result of the missing seeds.

Usage (stdlib only): python3 judge.py check|final [--json OUT] [--markdown OUT]
                     python3 judge.py --format-check   (validates A, B, trained; counts only)
"""
import argparse
import csv
import json
import math
import re
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
A_DIR = HERE.parent / "lp" / "results" / "20261216-sp350-init"
RESULTS = HERE / "results"
CATEGORIES = HERE.parent / "lp" / "spatial_categories.csv"
SEEDS = (0, 1, 2)
N_TASKS = 2402
STEPS = 350
CRITERION = f"rlinf-v0.4 libero-plus success_once within {STEPS} sim steps (14-step chunks)"
B_NAME = "sp350-init-b"
STEM = "_and_place_it_on_the_plate"
PREFIX = "pick_up_the_black_bowl_"
P1_MIN_GAIN = Fraction(5, 100)
P1_MIN_SEEDS = 2
Z = 3
BAND_LOW, BAND_HIGH = Fraction(2, 10), Fraction(9, 10)
CEILING = Fraction(95, 100)
CKPT = re.compile(r"^/data/runs/rt-s(\d+)(r\d+)?/libero_spatial_grpo_evo1/checkpoints/"
                  r"global_step_60/actor/model_state_dict/full_weights\.pt$")


class InputError(Exception):
    pass


def load_tasks(path: Path = CATEGORIES):
    """task_id -> (base task label, category)."""
    tasks = {}
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            name = row["name"]
            if not name.startswith(PREFIX) or STEM not in name:
                raise InputError(f"과제 이름에서 원 과제를 찾을 수 없음: {name}")
            tasks[int(row["task_id"])] = (name[len(PREFIX):name.index(STEM)], row["category"])
    if sorted(tasks) != list(range(N_TASKS)):
        raise InputError(f"과제표가 0–{N_TASKS - 1}이 아님")
    return tasks


def units(tasks):
    """unit kind -> unit -> task ids."""
    u = {"aggregate": defaultdict(list), "base": defaultdict(list),
         "category": defaultdict(list), "cell": defaultdict(list)}
    for t, (b, c) in sorted(tasks.items()):
        u["aggregate"]["all"].append(t)
        u["base"][b].append(t)
        u["category"][c].append(t)
        u["cell"][f"{b} | {c}"].append(t)
    return {k: dict(sorted(v.items())) for k, v in u.items()}


def _exit_code(d: Path):
    meta = d / "run_meta.json"
    return json.loads(meta.read_text()).get("exit_code") if meta.exists() else None


def find_run(results: Path, name: str) -> Path:
    """results/<YYYYMMDD>-<name>; a run that ended with exit 0 wins over failed tries."""
    hits = sorted(p for p in results.glob(f"*-{name}") if p.is_dir() and p.name.split("-", 1)[1] == name)
    if not hits:
        raise InputError(f"{name}: 결과 폴더 없음")
    ok = [p for p in hits if _exit_code(p) == 0]
    if len(ok) > 1:
        raise InputError(f"{name}: 정상 종료한 결과 폴더가 여러 개 {[p.name for p in ok]}")
    return ok[0] if ok else hits[-1]


def load_eval(d: Path, name: str, tasks: dict, seed=None) -> dict:
    """task id -> success (0/1) of one complete, valid evaluation; plus its image id."""
    meta_p = d / "run_meta.json"
    if not meta_p.exists():
        raise InputError(f"{name}: run_meta.json 없음(실행 중이거나 기록 누락)")
    meta = json.loads(meta_p.read_text())
    if meta.get("exit_code") != 0:
        raise InputError(f"{name}: exit_code {meta.get('exit_code')}")
    if meta.get("lp_initstate") != 1 or meta.get("max_steps") != STEPS or meta.get("mode") != "eval":
        raise InputError(f"{name}: 평가 조건이 다름 (lp_initstate {meta.get('lp_initstate')}, "
                         f"max_steps {meta.get('max_steps')}, mode {meta.get('mode')})")
    ckpt = meta.get("ckpt_path") or next((o.split("=", 1)[1] for o in meta.get("overrides", [])
                                         if o.startswith("runner.ckpt_path=")), None)
    if seed is None and ckpt:
        raise InputError(f"{name}: 출발점 평가인데 체크포인트가 지정됨 {ckpt}")
    if seed is not None and not ((m := CKPT.match(ckpt or "")) and int(m.group(1)) == seed):
        raise InputError(f"{name}: 시드 {seed}의 60회 체크포인트가 아님 {ckpt}")
    out = {}
    with open(d / "episodes.csv", newline="") as f:
        for row in csv.DictReader(f):
            t, k = int(row["task_id"]), int(row["trial_id"])
            if row["success_criterion"] != CRITERION:
                raise InputError(f"{name}: 성공 기준 판본이 다름 {row['success_criterion']!r}")
            if t not in tasks or k != 0:
                raise InputError(f"{name}: 범위 밖 (task {t}, trial {k})")
            if t in out:
                raise InputError(f"{name}: 중복 task {t}")
            if row["category"] != tasks[t][1]:
                raise InputError(f"{name}: task {t}의 범주가 과제표와 다름")
            if row["success"] not in ("0", "1"):
                raise InputError(f"{name}: success 값 {row['success']!r}")
            out[t] = int(row["success"])
    if len(out) != N_TASKS:
        raise InputError(f"{name}: 과제 {N_TASKS - len(out)}개 누락")
    return {"succ": out, "image_id": meta.get("image_id"), "dir": d.name}


def try_load(fn, errors):
    try:
        return fn()
    except (InputError, OSError, KeyError, ValueError, json.JSONDecodeError) as e:
        errors.append(str(e))
        return None


def flags(s_a: int, s_x: int, d: int):
    """(collapse, decline) of one unit; exact integer comparison."""
    drop = s_a - s_x
    big = drop > 0 and drop * drop >= Z * Z * max(d, 1)
    below = 2 * s_x < s_a
    return big and below, big and not below


def compare(us: dict, a: dict, b: dict, x: dict) -> dict:
    """Every unit: counts of A, X, discordance D (A vs B), sigma, and the two flags."""
    res = {}
    for kind, groups in us.items():
        res[kind] = {}
        for u, ts in groups.items():
            n = len(ts)
            s_a, s_x = sum(a[t] for t in ts), sum(x[t] for t in ts)
            d = sum(a[t] != b[t] for t in ts) if b is not None else None
            row = {"n": n, "a": s_a, "x": s_x, "diff": Fraction(s_x - s_a, n)}
            if d is not None:
                row.update(D=d, sigma=math.sqrt(max(d, 1)) / n)
                row["collapse"], row["decline"] = flags(s_a, s_x, d)
            res[kind][u] = row
    return res


def normalized_gain(r: Fraction, b: Fraction):
    return None if b == 1 else (r - b) / (1 - b)


def band_chance(m: int, q: Fraction) -> float:
    return sum(math.comb(m, j) * float(q) ** j * float(1 - q) ** (m - j)
               for j in range(m + 1) if Fraction(j, m) > q)


def judge(stage: str, a_dir: Path = A_DIR, results: Path = RESULTS, cats: Path = CATEGORIES) -> dict:
    errors, warnings = [], []
    tasks = load_tasks(cats)
    us = units(tasks)
    a = try_load(lambda: load_eval(a_dir, "A(sp350-init)", tasks), errors)
    if a is None:
        return {"stage": stage, "decided": False, "errors": errors, "warnings": warnings,
                "message": "출발점 평가 A가 없거나 불완전해 어떤 것도 판정할 수 없다."}
    b = try_load(lambda: load_eval(find_run(results, B_NAME), "B(" + B_NAME + ")", tasks), errors)
    images = {"A": a["image_id"]}
    r = {"stage": stage, "decided": True, "errors": errors, "warnings": warnings, "A": a["dir"],
         "B": b["dir"] if b else None, "units_n": {k: len(v) for k, v in us.items()}}
    a_s, b_s = a["succ"], b["succ"] if b else None
    if b:
        images["B"] = b["image_id"]
        chk = compare(us, a_s, b_s, b_s)
        fp = {k: {"collapse": [u for u, v in rows.items() if v["collapse"]],
                  "decline": [u for u, v in rows.items() if v["decline"]]} for k, rows in chk.items()}
        r["check"] = {"units": chk, "false_positives": fp,
                      "stop": bool(fp["base"]["collapse"] or fp["base"]["decline"])}
    else:
        r["check"] = None
    if stage == "check":
        _image_warning(images, warnings)
        return r

    seeds = {}
    for s in SEEDS:
        name = f"s{s}-u60"
        x = try_load(lambda: load_eval(find_run(results, name), name, tasks, seed=s), errors)
        if x is None:
            seeds[s] = None
            continue
        images[name] = x["image_id"]
        cmp_ = compare(us, a_s, b_s, x["succ"])
        agg = cmp_["aggregate"]["all"]
        info = {"dir": x["dir"], "units": cmp_, "gain": agg["diff"], "p1": agg["diff"] >= P1_MIN_GAIN}
        if b:
            info["collapsed"] = {k: [u for u, v in rows.items() if v["collapse"]] for k, rows in cmp_.items()}
            info["declined"] = {k: [u for u, v in rows.items() if v["decline"]] for k, rows in cmp_.items()}
        seeds[s] = info
    r["seeds"] = seeds
    _image_warning(images, warnings)

    # P1': invariant to missing seeds
    p1_true = sum(1 for i in seeds.values() if i and i["p1"])
    p1_missing = sum(1 for i in seeds.values() if i is None)
    r["P1"] = True if p1_true >= P1_MIN_SEEDS else (False if p1_true + p1_missing < P1_MIN_SEEDS else None)
    r["P1_seeds_pass"], r["P1_seeds_missing"] = p1_true, p1_missing
    # P2': needs B for sigma; invariant to missing seeds
    if b is None:
        r["P2"] = None
    else:
        hit = any(i and i["collapsed"]["base"] for i in seeds.values())
        r["P2"] = True if hit else (None if p1_missing else False)  # p1_missing = seeds without a valid eval
    # P3' (cells)
    a_rate = {u: Fraction(v["a"], v["n"]) for u, v in compare(us, a_s, a_s, a_s)["cell"].items()}
    in_band = lambda q: q <= BAND_LOW or q >= BAND_HIGH
    pairs = [(s, u) for s, i in seeds.items() if i and b for u in i["collapsed"]["cell"]]
    r["P3"] = {"pairs": pairs, "in_band": sum(1 for _, u in pairs if in_band(a_rate[u])),
               "cells_in_band": sum(1 for q in a_rate.values() if in_band(q)), "cells": len(a_rate)}
    r["row"] = next_row(r)
    r["ceiling"] = Fraction(sum(a_s.values()), N_TASKS) >= CEILING
    return r


def _image_warning(images, warnings):
    if len({v for v in images.values() if v}) > 1:
        warnings.append(f"평가 이미지 id가 다름: {images}")


def next_row(r):
    """Row of the analysis/README.md table (P1', P2', P3' read as P1, P2, P3)."""
    p1, p2 = r["P1"], r["P2"]
    if p1 is None or p2 is None:
        return "미정(입력 누락)"
    if p1 and p2:
        p3 = r["P3"]
        if not p3["pairs"]:
            return "1 또는 2(칸 단위 붕괴 없음, P3′ 읽기 불가)"
        return "1" if Fraction(p3["in_band"], len(p3["pairs"])) > Fraction(p3["cells_in_band"], p3["cells"]) else "2"
    if p1:
        if r["P1_seeds_pass"] == len(SEEDS):
            return "3"
        return "3b" if r["P1_seeds_missing"] == 0 else "3 또는 3b(입력 누락)"
    return "4" if p2 else "5"


def pct(x) -> str:
    return f"{100 * float(x):.1f}"


def verdict(v) -> str:
    return {True: "성립", False: "불성립", None: "미정(입력 누락)"}[v]


def unit_table(rows: dict, label_x: str, with_flags=True):
    out = [f"| 단위 | n | A | {label_x} | 차이(%p) | D | 3σ(%p) | 붕괴 | 고른 하락 |", "|---|---|---|---|---|---|---|---|---|"]
    for u, v in rows.items():
        sig = f"{300 * v['sigma']:.1f}" if "sigma" in v else "—"
        f = (("예" if v["collapse"] else ""), ("예" if v["decline"] else "")) if "collapse" in v else ("—", "—")
        out.append(f"| {u} | {v['n']} | {pct(Fraction(v['a'], v['n']))} | {pct(Fraction(v['x'], v['n']))} | "
                   f"{100 * float(v['diff']):+.1f} | {v.get('D', '—')} | {sig} | {f[0]} | {f[1]} |")
    return out


def render(r: dict) -> str:
    out = [f"# t03 재시험 판정 ({'학습 전 점검' if r['stage'] == 'check' else '최종'})", "",
           "규칙: retest/README.md(사전 기록 e09eeef0, 실행 전 정정 20575f20). 스크립트: retest/judge.py.", ""]
    if r["errors"] or r["warnings"]:
        out += ["## 입력 문제", ""] + [f"- {e}" for e in r["errors"]] + [f"- 경고: {w}" for w in r["warnings"]] + [""]
    if not r["decided"]:
        return "\n".join(out + [r["message"], ""])
    out += [f"- A: `{r['A']}`, B: `{r['B'] or '없음'}`", ""]
    c = r["check"]
    out += ["## 학습 전 점검 (B를 학습 뒤로 놓음)", ""]
    if c is None:
        out += ["B가 없어 점검할 수 없다. σ가 없으므로 P2′도 판정할 수 없다.", ""]
    else:
        fp = c["false_positives"]
        out += [f"**{'멈춤: 원 과제 단위 거짓 양성이 있다. 사용자가 정한다.' if c['stop'] else '진행: 원 과제 단위 거짓 양성 없음.'}**", "",
                "| 단위 | 개수 | 붕괴(거짓 양성) | 고른 하락(거짓 양성) |", "|---|---|---|---|"]
        for k in ("aggregate", "base", "category", "cell"):
            out.append(f"| {k} | {r['units_n'][k]} | {len(fp[k]['collapse'])} | {len(fp[k]['decline'])} |")
        agg = c["units"]["aggregate"]["all"]
        out += ["", f"- 집계 B − A = {100 * float(agg['diff']):+.2f}%p, σ(집계) = {100 * agg['sigma']:.2f}%p, D = {agg['D']}", "",
                "### 원 과제", ""] + unit_table(c["units"]["base"], "B") + ["", "### 범주", ""] + unit_table(c["units"]["category"], "B") + [""]
    if r["stage"] == "check":
        return "\n".join(out)

    out += ["## P1′", "", f"**{verdict(r['P1'])}** — 기준을 넘은 시드 {r['P1_seeds_pass']}개, 입력 누락 {r['P1_seeds_missing']}개 "
            f"(필요 {P1_MIN_SEEDS}개 이상).", "", "| 시드 | 60회 집계 | 차이(%p) | ≥ 5%p | g |", "|---|---|---|---|---|"]
    for s, i in r["seeds"].items():
        if i is None:
            out.append(f"| {s} | 누락 | — | — | — |")
            continue
        agg = i["units"]["aggregate"]["all"]
        g = normalized_gain(Fraction(agg["x"], agg["n"]), Fraction(agg["a"], agg["n"]))
        out.append(f"| {s} | {agg['x']}/{agg['n']} = {pct(Fraction(agg['x'], agg['n']))}% | {100 * float(i['gain']):+.2f} | "
                   f"{'예' if i['p1'] else '아니오'} | {'—' if g is None else f'{float(g):+.2f}'} |")
    out += ["", "## P2′", "", f"**{verdict(r['P2'])}**", "", "| 시드 | 붕괴한 원 과제 | 고른 하락 원 과제 |", "|---|---|---|"]
    for s, i in r["seeds"].items():
        if i is None or "collapsed" not in i:
            out.append(f"| {s} | 누락 | 누락 |")
        else:
            out.append(f"| {s} | {', '.join(i['collapsed']['base']) or '없음'} | {', '.join(i['declined']['base']) or '없음'} |")
    p3 = r["P3"]
    out += ["", "## P3′ (탐색, 칸 단위)", "",
            f"- 붕괴한 (시드, 칸) {len(p3['pairs'])}쌍 중 A 성공률이 0.2 이하 또는 0.9 이상인 쌍: {p3['in_band']}",
            f"- 출발점에서 그 구간에 든 칸: {p3['cells_in_band']}/{p3['cells']}"]
    m, q = len(p3["pairs"]), Fraction(p3["cells_in_band"], p3["cells"])
    if m and 0 < q < 1:
        out.append(f"- 참고: 붕괴가 구간과 무관해도 붕괴 쌍 {m}개의 구간 비율이 {float(q):.3f}보다 클 확률 {band_chance(m, q):.2f}")
    out += ["", f"## 결과별 다음 행동: analysis/README.md 표의 **{r['row']}행**", ""]
    if r["ceiling"]:
        out.append("- 출발점 집계가 0.95 이상이라 \"출발점이 높을 때\" 규칙이 적용된다.")
    out += ["## 보조 (판정 아님)", ""]
    for s, i in r["seeds"].items():
        if i is None:
            continue
        out += [f"### 시드 {s} (`{i['dir']}`)", ""]
        if "collapsed" in i:
            ck = r["check"]["false_positives"]
            out += ["| 단위 | 붕괴 | 고른 하락 | 기준선 거짓 양성(붕괴·고른 하락) |", "|---|---|---|---|"]
            for k in ("base", "category", "cell"):
                out.append(f"| {k} | {len(i['collapsed'][k])} | {len(i['declined'][k])} | "
                           f"{len(ck[k]['collapse'])}·{len(ck[k]['decline'])} |")
            out.append("")
        out += ["원 과제:", ""] + unit_table(i["units"]["base"], "학습 뒤") + ["", "범주(Robot Initial States는 따로 읽는다):", ""] \
            + unit_table(i["units"]["category"], "학습 뒤") + [""]
        gs = []
        for u, v in i["units"]["base"].items():
            g = normalized_gain(Fraction(v["x"], v["n"]), Fraction(v["a"], v["n"]))
            gs.append(f"{u} {'—' if g is None else f'{float(g):+.2f}'}")
        out += ["- 원 과제별 g: " + ", ".join(gs), ""]
    return "\n".join(out)


def to_json(r):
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
    ap.add_argument("stage", nargs="?", choices=("check", "final"))
    ap.add_argument("--format-check", action="store_true", help="validate A, B and trained evals; counts only, no rates")
    ap.add_argument("--a-dir", type=Path, default=A_DIR)
    ap.add_argument("--results", type=Path, default=RESULTS)
    ap.add_argument("--json", type=Path)
    ap.add_argument("--markdown", type=Path)
    a = ap.parse_args(argv)
    if a.format_check:
        tasks = load_tasks()
        us = units(tasks)
        print("units: " + ", ".join(f"{k} {len(v)}" for k, v in us.items()) +
              f"; base sizes {min(map(len, us['base'].values()))}–{max(map(len, us['base'].values()))}")
        jobs = [("A", lambda: load_eval(a.a_dir, "A", tasks)),
                (B_NAME, lambda: load_eval(find_run(a.results, B_NAME), B_NAME, tasks))]
        jobs += [(f"s{s}-u60", lambda s=s: load_eval(find_run(a.results, f"s{s}-u60"), f"s{s}-u60", tasks, seed=s)) for s in SEEDS]
        for name, fn in jobs:
            errs = []
            ev = try_load(fn, errs)
            print(f"{name}: ok, {len(ev['succ'])} tasks ({ev['dir']})" if ev else f"{name}: {errs[0]}")
        return 0
    if a.stage is None:
        ap.error("stage check|final, or --format-check")
    r = judge(a.stage, a.a_dir, a.results)
    md = render(r)
    if a.markdown:
        a.markdown.write_text(md)
    if a.json:
        a.json.write_text(json.dumps(to_json(r), ensure_ascii=False, indent=2))
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
