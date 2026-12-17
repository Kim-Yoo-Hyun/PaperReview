#!/usr/bin/env python3
"""Stage-A, stage-B1 and stage-R verdicts of BS-003 §7 from eval.py outputs (numpy only).

  python analyze.py --out /out --delta-mm 30 \
      --run i:0:/smoke/results/<date>-eval-i-s0 --run i:1:… --run iii:0:… --run iii:1:…
  python analyze.py --out /out --delta-mm 30 --stage b1 --run i:0:… --run i:1:… --run iii:0:… --run iii:1:… \
      --run ii:0:… --run ii:1:… --run iv:0:… --run iv:1:…   [--run ii:2:… --run iv:2:…] \
      --repeat i:0:/smoke/results/<date>-eval-i-s0-rep
  python analyze.py --out /out --delta-mm 30 --stage r --run ir:0:… --run ir:1:… --run ivr:0:… --run ivr:1:… \
      [--run ivr:2:…] [--run i:0:… --run i:1:…]

Definitions (smoke/README.md, "판정 계산"; fixed 2026-12-11 before any result was seen):
- success rate per run over its 500 episodes; drop for seed s = rate(i, s) - rate(iii, s)
- reference per task = mean d·u over the closed episodes of all condition-(i) runs
  (SYSTEMATIC_GRASP_OFFSET compares against the aligned condition)
- k̂ of a run = mean over tasks of (mean d·u of the run - reference) / δ; a task enters only if the
  run and the reference each have at least MIN_CLOSED closed episodes in it; every excluded task is
  reported with its closed counts and the reason
- SYSTEMATIC_GRASP_OFFSET for a run: |mean shift| > 3 × its standard error
- pass: every seed has drop >= 0.10 and k̂ >= 0.5; no premise: every seed has drop < 0.05 and k̂ < 0.2;
  otherwise boundary. Prerequisite: every condition-(i) run has success >= 0.80.

Stage B1 (BS-003 §7, fixed 2026-12-16 before any B1 result; details in smoke/README.md, "판정 계산"):
same reference and k̂ as stage A. Per seed s of (i)/(iii):
- O3 on (iv): relation supported if every seed has k̂(iv) < 0.2 and drop(iv) = rate(i) - rate(iv) < 0.05;
  relation rejected if every seed has k̂(iv) >= 0.5; relation with another loss if every seed has
  k̂(iv) < 0.2 and drop(iv) >= 0.10; otherwise boundary
- O2: rate(iii) - rate(ii); H4 adds if every seed >= 0.10, H4 rejected if every seed < 0.05, else boundary
- k̂(ii) is recorded, not judged
- a boundary sends both (ii) and (iv) to one more seed; with that seed the same thresholds apply to the
  means: k̂(iv) over the (iv) seeds, mean rate(i) - mean rate(iv) and mean rate(iii) - mean rate(ii)
  over the seeds each condition has (i and iii keep their two). An observation decided on two seeds
  keeps that verdict; one still unsettled on the means is "mixed".
- --repeat: a second evaluation of one checkpoint already given by --run (same code, image and eval seed),
  added 2026-12-16 before any B1 result to measure run-to-run variation of the evaluation. It enters
  neither the reference nor the verdict. If its success rate differs from the first evaluation by
  REPEAT_HOLD or more, the result is put on hold for the user.

Stage R (BS-003 §7, fixed 2026-12-17 before any stage-R run): training layouts spread by s_j (disk of
radius 50 mm), condition ir (s_j) against ivr (s_j + δ·u, same s_j per demo). Evaluation as before, on
the unchanged LIBERO-Object init states.
- reference per task = mean d·u over the closed episodes of all ir runs (the paired control); k̂(ivr) as
  k̂ of stage A against that reference
- prerequisite: every ir run has success >= 0.80; otherwise nothing is judged and the user decides
- O6: "(나) supported" (layout spread removes the trajectory offset) if every seed has k̂(ivr) < 0.2;
  "(가) supported" (offset stays with a spread layout) if every seed has k̂(ivr) >= 0.5; otherwise
  boundary, which sends ivr to one more seed (1 fine-tune; ir keeps its two); the same thresholds then
  apply to the mean k̂(ivr) over the ivr seeds, and a mean still between them is "mixed"
- recorded, not judged: success of each run, rate(ir) - rate(ivr) per seed, and with the stage-A (i)
  runs given as i:<seed>, k̂ of each ir run against the (i) reference (does the spread alone move the
  grasp point)
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path

import numpy as np

MIN_CLOSED = 5
PREREQ, PASS_DROP, PASS_K, NONE_DROP, NONE_K = 0.80, 0.10, 0.5, 0.05, 0.2
# stage B1 (BS-003 §7, 2026-12-16)
REL_K, REL_DROP, REJ_K, LOSS_DROP = 0.2, 0.05, 0.5, 0.10   # O3 on condition iv
H4_ADD, H4_REJ = 0.10, 0.05                                # O2 = rate(iii) - rate(ii)
REPEAT_HOLD = 0.05   # = the "no difference" threshold of O3/O2
# stage R (BS-003 §7, 2026-12-17)
LAYOUT_K, TRAJ_K = 0.2, 0.5   # O6 on condition ivr against the ir reference


def load(run_dir: Path) -> list[dict]:
    with open(run_dir / "episodes.csv", newline="") as f:
        return list(csv.DictReader(f))


def success_rate(eps: list[dict]) -> float:
    return sum(int(e["success"]) for e in eps) / len(eps)


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    p, den = k / n, 1 + z * z / n
    mid, half = (p + z * z / (2 * n)) / den, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return mid - half, mid + half


def du_by_task(eps: list[dict]) -> dict[str, np.ndarray]:
    out: dict[str, list[float]] = {}
    for e in eps:
        if int(e["closed"]):
            out.setdefault(e["task"], []).append(float(e["d_u_mm"]))
    return {t: np.asarray(v) for t, v in out.items()}


def excluded_tasks(test: list[dict], ref: list[dict]) -> list[dict]:
    """Tasks left out of k̂, with the closed counts that put them out."""
    a, b = du_by_task(test), du_by_task(ref)
    out = []
    for t in sorted({e["task"] for e in test} | {e["task"] for e in ref}):
        na, nb = len(a.get(t, ())), len(b.get(t, ()))
        short = [side for side, n in (("run", na), ("reference", nb)) if n < MIN_CLOSED]
        if short:
            out.append({"task": t, "closed_run": na, "closed_reference": nb,
                        "reason": f"closed episodes < {MIN_CLOSED} in " + " and ".join(short)})
    return out


def k_hat(test: list[dict], ref: list[dict], delta_mm: float) -> dict:
    a, b = du_by_task(test), du_by_task(ref)
    excluded = excluded_tasks(test, ref)
    out_names = {x["task"] for x in excluded}
    tasks = sorted(t for t in {e["task"] for e in test} | {e["task"] for e in ref} if t not in out_names)
    if not tasks:
        return {"k_hat": None, "shift_mm": None, "se_mm": None, "tasks": [], "n_excluded": len(excluded),
                "excluded": excluded}
    shift = np.array([a[t].mean() - b[t].mean() for t in tasks])
    var = np.array([a[t].var(ddof=1) / len(a[t]) + b[t].var(ddof=1) / len(b[t]) for t in tasks])
    mean, se = float(shift.mean()), float(math.sqrt(var.sum()) / len(tasks))
    return {"k_hat": mean / delta_mm, "shift_mm": mean, "se_mm": se,
            "systematic_grasp_offset": bool(abs(mean) > 3 * se),
            "per_task_shift_mm": dict(zip(tasks, shift.round(2).tolist())), "tasks": tasks,
            "n_excluded": len(excluded), "excluded": excluded}


def verdict(runs: dict[tuple[str, int], list[dict]], delta_mm: float) -> dict:
    seeds = sorted(s for c, s in runs if c == "i")
    if seeds != sorted(s for c, s in runs if c == "iii"):
        raise ValueError("conditions i and iii need the same seeds")
    ref = [e for (c, _), eps in runs.items() if c == "i" for e in eps]
    rows = {}
    for (c, s), eps in sorted(runs.items()):
        k = sum(int(e["success"]) for e in eps)
        rows[f"{c}:{s}"] = {"success": k / len(eps), "n": len(eps), "wilson95": wilson(k, len(eps)),
                            "closed": sum(int(e["closed"]) for e in eps)}
    per_seed = {}
    for s in seeds:
        kh = k_hat(runs[("iii", s)], ref, delta_mm)
        per_seed[s] = {"drop": rows[f"i:{s}"]["success"] - rows[f"iii:{s}"]["success"], **kh}
    prereq = all(rows[f"i:{s}"]["success"] >= PREREQ for s in seeds)
    ks = [p["k_hat"] for p in per_seed.values()]
    drops = [p["drop"] for p in per_seed.values()]
    if not prereq:
        result = "prerequisite failed: fix the training setup; not used for the BS verdict"
    elif None in ks:
        result = "undetermined: too few closed episodes for k̂"
    elif all(d >= PASS_DROP for d in drops) and all(k >= PASS_K for k in ks):
        result = "pass (failure exists)"
    elif all(d < NONE_DROP for d in drops) and all(k < NONE_K for k in ks):
        result = "no premise"
    else:
        result = "boundary: add one seed per condition and apply the same rule to the 3-seed means"
    return {"delta_mm": delta_mm, "runs": rows, "per_seed": per_seed, "prerequisite_met": prereq, "result": result}


def run_rows(runs: dict[tuple[str, int], list[dict]]) -> dict:
    rows = {}
    for (c, s), eps in sorted(runs.items()):
        k = sum(int(e["success"]) for e in eps)
        rows[f"{c}:{s}"] = {"success": k / len(eps), "n": len(eps), "wilson95": wilson(k, len(eps)),
                            "closed": sum(int(e["closed"]) for e in eps)}
    return rows


def o3_class(ks: list[float], drops: list[float]) -> str:
    if all(k < REL_K for k in ks) and all(d < REL_DROP for d in drops):
        return "relation supported"
    if all(k >= REJ_K for k in ks):
        return "relation rejected"
    if all(k < REL_K for k in ks) and all(d >= LOSS_DROP for d in drops):
        return "relation, with another loss"
    return "boundary"


def o2_class(diffs: list[float]) -> str:
    if all(d >= H4_ADD for d in diffs):
        return "H4 adds"
    if all(d < H4_REJ for d in diffs):
        return "H4 rejected"
    return "boundary"


def repeat_check(first: list[dict], again: list[dict], delta_mm: float) -> dict:
    """Two evaluations of the same checkpoint with the same settings, episode by episode."""
    key = lambda e: (e["task_id"], e["init_state"])  # noqa: E731
    a, b = {key(e): e for e in first}, {key(e): e for e in again}
    if set(a) != set(b) or len(a) != len(first) or len(b) != len(again):
        raise ValueError("the repeat evaluation must cover the same episodes once each")
    fields = ("success", "steps", "closed", "close_step", "d_u_mm")
    tasks = sorted({e["task"] for e in first})
    rate = lambda eps, t: success_rate([e for e in eps if e["task"] == t])  # noqa: E731
    per_task = {t: round(rate(again, t) - rate(first, t), 4) for t in tasks}
    ra, rb = success_rate(first), success_rate(again)
    kh = k_hat(again, first, delta_mm)  # d·u shift of the repeat against the first, in k̂ units
    return {"success_first": ra, "success_repeat": rb, "diff": rb - ra, "n": len(a),
            "same_success": sum(a[k]["success"] == b[k]["success"] for k in a),
            "identical_episodes": sum(all(a[k].get(f) == b[k].get(f) for f in fields) for k in a),
            "per_task_diff": per_task, "max_abs_task_diff": max(abs(v) for v in per_task.values()),
            "k_hat_units": kh["k_hat"], "shift_mm": kh["shift_mm"], "se_mm": kh["se_mm"],
            "hold": abs(rb - ra) >= REPEAT_HOLD}


def verdict_b1(runs: dict[tuple[str, int], list[dict]], delta_mm: float,
               repeat: tuple[str, int, list[dict]] | None = None) -> dict:
    seeds = {c: sorted(s for cc, s in runs if cc == c) for c in ("i", "ii", "iii", "iv")}
    base = seeds["i"]
    if not base or seeds["iii"] != base:
        raise ValueError("conditions i and iii need the same seeds (the stage-A runs)")
    if seeds["ii"] != seeds["iv"] or not set(base) <= set(seeds["ii"]):
        raise ValueError("conditions ii and iv need the same seeds, including every seed of i and iii")
    extra = [s for s in seeds["ii"] if s not in base]
    ref = [e for (c, _), eps in runs.items() if c == "i" for e in eps]
    rows = run_rows(runs)
    rate = lambda c, s: rows[f"{c}:{s}"]["success"]  # noqa: E731
    kh = {(c, s): k_hat(runs[(c, s)], ref, delta_mm) for c in ("ii", "iii", "iv") for s in seeds[c]}
    per_seed = {s: {"drop_iv": rate("i", s) - rate("iv", s), "k_hat_iv": kh[("iv", s)]["k_hat"],
                    "o2_iii_minus_ii": rate("iii", s) - rate("ii", s), "k_hat_ii_recorded": kh[("ii", s)]["k_hat"],
                    "drop_iii": rate("i", s) - rate("iii", s), "k_hat_iii": kh[("iii", s)]["k_hat"]} for s in base}
    extra_seeds = {s: {"rate_ii": rate("ii", s), "rate_iv": rate("iv", s), "k_hat_iv": kh[("iv", s)]["k_hat"],
                       "k_hat_ii_recorded": kh[("ii", s)]["k_hat"]} for s in extra}
    prereq = all(rate("i", s) >= PREREQ for s in base)
    rep = None
    if repeat:
        rc, rs, reps = repeat
        if (rc, rs) not in runs:
            raise ValueError(f"--repeat {rc}:{rs} has no first evaluation among --run")
        rep = {"of": f"{rc}:{rs}", **repeat_check(runs[(rc, rs)], reps, delta_mm)}
    out = {"stage": "b1", "delta_mm": delta_mm, "runs": rows, "seeds": seeds, "per_seed": per_seed,
           "extra_seeds": extra_seeds, "k_hat_detail": {f"{c}:{s}": v for (c, s), v in kh.items()},
           "prerequisite_met": prereq, "means": None, "repeat": rep}
    if not prereq:
        return {**out, "o3": None, "o2": None,
                "result": "prerequisite failed: fix the training setup; not used for the BS verdict"}
    if any(kh[("iv", s)]["k_hat"] is None for s in seeds["iv"]):
        return {**out, "o3": None, "o2": None, "result": "undetermined: too few closed episodes for k̂(iv)"}
    o3 = {"two_seed": o3_class([per_seed[s]["k_hat_iv"] for s in base], [per_seed[s]["drop_iv"] for s in base])}
    o2 = {"two_seed": o2_class([per_seed[s]["o2_iii_minus_ii"] for s in base])}
    if extra:
        mean = lambda c: float(np.mean([rate(c, s) for s in seeds[c]]))  # noqa: E731
        m = {"k_hat_iv": float(np.mean([kh[("iv", s)]["k_hat"] for s in seeds["iv"]])),
             "drop_iv": mean("i") - mean("iv"), "o2_iii_minus_ii": mean("iii") - mean("ii"),
             "seeds_used": {c: seeds[c] for c in seeds}}
        out["means"] = m
        o3["means"] = o3_class([m["k_hat_iv"]], [m["drop_iv"]])
        o2["means"] = o2_class([m["o2_iii_minus_ii"]])
    for o in (o3, o2):
        if o["two_seed"] != "boundary":
            o["final"] = o["two_seed"]
        elif extra:
            o["final"] = "mixed" if o["means"] == "boundary" else o["means"]
        else:
            o["final"] = "boundary"
    if "boundary" in (o3["final"], o2["final"]):
        result = "boundary: add one seed to (ii) and (iv) (2 fine-tunes), then rerun with the means"
    else:
        result = f"O3: {o3['final']}; O2: {o2['final']}"
    if rep is None:
        result += " (no repeat evaluation)"
    elif rep["hold"]:
        result = (f"on hold: the repeat evaluation of {rep['of']} moved success by {rep['diff']:+.3f} "
                  f"(|diff| >= {REPEAT_HOLD}); the user decides before this is used. Computed: {result}")
    return {**out, "o3": o3, "o2": o2, "result": result}


def o6_class(ks: list[float]) -> str:
    if all(k < LAYOUT_K for k in ks):
        return "(나) supported"
    if all(k >= TRAJ_K for k in ks):
        return "(가) supported"
    return "boundary"


def verdict_r(runs: dict[tuple[str, int], list[dict]], delta_mm: float) -> dict:
    seeds = {c: sorted(s for cc, s in runs if cc == c) for c in ("ir", "ivr", "i")}
    base = seeds["ir"]
    other = sorted({c for c, _ in runs} - {"ir", "ivr", "i"})
    if other:
        raise ValueError(f"stage r takes conditions ir, ivr and (recorded only) i, not {other}")
    if len(base) < 2 or not set(base) <= set(seeds["ivr"]):
        raise ValueError("stage r needs ir on at least two seeds and ivr on every ir seed")
    extra = [s for s in seeds["ivr"] if s not in base]
    ref = [e for (c, _), eps in runs.items() if c == "ir" for e in eps]
    rows = run_rows(runs)
    rate = lambda c, s: rows[f"{c}:{s}"]["success"]  # noqa: E731
    kh = {s: k_hat(runs[("ivr", s)], ref, delta_mm) for s in seeds["ivr"]}
    per_seed = {s: {"k_hat_ivr": kh[s]["k_hat"], "shift_mm": kh[s]["shift_mm"], "se_mm": kh[s]["se_mm"],
                    "rate_ir_minus_ivr_recorded": rate("ir", s) - rate("ivr", s)} for s in base}
    extra_seeds = {s: {"k_hat_ivr": kh[s]["k_hat"], "rate_ivr": rate("ivr", s)} for s in extra}
    spread_vs_i = None
    if seeds["i"]:  # recorded only: does the spread alone move the grasp point (in units of δ)
        ref_i = [e for (c, _), eps in runs.items() if c == "i" for e in eps]
        spread_vs_i = {f"ir:{s}": k_hat(runs[("ir", s)], ref_i, delta_mm) for s in base}
    prereq = all(rate("ir", s) >= PREREQ for s in base)
    out = {"stage": "r", "delta_mm": delta_mm, "runs": rows, "seeds": seeds, "per_seed": per_seed,
           "extra_seeds": extra_seeds, "k_hat_detail": {f"ivr:{s}": v for s, v in kh.items()},
           "ir_against_i_recorded": spread_vs_i, "prerequisite_met": prereq, "mean_k_hat_ivr": None}
    if not prereq:
        return {**out, "o6": None, "result": "prerequisite failed: an ir run is below 0.80; the user decides"}
    if any(kh[s]["k_hat"] is None for s in seeds["ivr"]):
        return {**out, "o6": None, "result": "undetermined: too few closed episodes for k̂(ivr)"}
    o6 = {"two_seed": o6_class([per_seed[s]["k_hat_ivr"] for s in base])}
    if extra:
        m = float(np.mean([kh[s]["k_hat"] for s in seeds["ivr"]]))
        out["mean_k_hat_ivr"] = m
        o6["means"] = o6_class([m])
    if o6["two_seed"] != "boundary":
        o6["final"] = o6["two_seed"]
    elif extra:
        o6["final"] = "mixed" if o6["means"] == "boundary" else o6["means"]
    else:
        o6["final"] = "boundary"
    if o6["final"] == "boundary":
        result = "boundary: add one seed to ivr (1 fine-tune), then rerun with the mean"
    elif o6["final"] == "mixed":
        result = "O6: mixed (the mean k̂(ivr) is still between 0.2 and 0.5); the user decides"
    else:
        result = f"O6: {o6['final']}"
    return {**out, "o6": o6, "result": result}


def print_r(v: dict) -> None:
    for name, r in v["runs"].items():
        print(f"{name}: success {r['success']:.3f} ({r['wilson95'][0]:.3f}-{r['wilson95'][1]:.3f}), closed {r['closed']}")
    for s, p in v["per_seed"].items():
        print(f"seed {s}: k̂(ivr) {p['k_hat_ivr']}, shift {p['shift_mm']} ± {p['se_mm']} mm, "
              f"rate(ir)-rate(ivr) {p['rate_ir_minus_ivr_recorded']:+.3f} (recorded)")
    for s, p in v["extra_seeds"].items():
        print(f"extra seed {s}: rate(ivr) {p['rate_ivr']:.3f}, k̂(ivr) {p['k_hat_ivr']}")
    for name, k in v["k_hat_detail"].items():
        for x in k["excluded"]:
            print(f"  {name} excluded {x['task']}: {x['reason']} (run {x['closed_run']}, reference {x['closed_reference']})")
    for name, k in (v["ir_against_i_recorded"] or {}).items():
        print(f"{name} against the (i) reference (recorded): k̂ {k['k_hat']}, shift {k['shift_mm']} ± {k['se_mm']} mm")
    if v["mean_k_hat_ivr"] is not None:
        print(f"mean k̂(ivr) over seeds {v['seeds']['ivr']}: {v['mean_k_hat_ivr']:.3f}")
    print(f"O6: {v['o6']}")
    print(v["result"])


def print_b1(v: dict) -> None:
    for name, r in v["runs"].items():
        print(f"{name}: success {r['success']:.3f} ({r['wilson95'][0]:.3f}-{r['wilson95'][1]:.3f}), closed {r['closed']}")
    for s, p in v["per_seed"].items():
        print(f"seed {s}: drop(iv) {p['drop_iv']:+.3f}, k̂(iv) {p['k_hat_iv']}, rate(iii)-rate(ii) "
              f"{p['o2_iii_minus_ii']:+.3f}, k̂(ii) {p['k_hat_ii_recorded']} (recorded), drop(iii) {p['drop_iii']:+.3f}, "
              f"k̂(iii) {p['k_hat_iii']}")
    for s, p in v["extra_seeds"].items():
        print(f"extra seed {s}: rate(ii) {p['rate_ii']:.3f}, rate(iv) {p['rate_iv']:.3f}, k̂(iv) {p['k_hat_iv']}")
    for name, k in v["k_hat_detail"].items():
        for x in k["excluded"]:
            print(f"  {name} excluded {x['task']}: {x['reason']} (run {x['closed_run']}, reference {x['closed_reference']})")
    if v["means"]:
        print(f"means: {json.dumps(v['means'])}")
    if r := v["repeat"]:
        print(f"repeat {r['of']}: success {r['success_first']:.3f} -> {r['success_repeat']:.3f} ({r['diff']:+.3f}), "
              f"same outcome {r['same_success']}/{r['n']}, identical {r['identical_episodes']}/{r['n']}, "
              f"largest task change {r['max_abs_task_diff']:+.3f}, d·u shift {r['shift_mm']} ± {r['se_mm']} mm "
              f"(k̂ units {r['k_hat_units']})")
    print(f"O3: {v['o3']}\nO2: {v['o2']}")
    print(v["result"])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--delta-mm", type=float, required=True)
    ap.add_argument("--run", action="append", required=True, help="<condition>:<seed>:<eval result folder>")
    ap.add_argument("--stage", choices=("a", "b1", "r"), default="a", help="which §7 rule to apply")
    ap.add_argument("--repeat", help="b1 only: <condition>:<seed>:<second evaluation folder of that run>")
    args = ap.parse_args()
    if args.repeat and args.stage != "b1":
        raise ValueError("--repeat is part of stage B1")
    runs = {}
    for spec in args.run:
        cond, seed, path = spec.split(":", 2)
        if (cond, int(seed)) in runs:
            raise ValueError(f"{cond}:{seed} given twice")
        runs[(cond, int(seed))] = load(Path(path))
    if args.stage == "r":
        v = verdict_r(runs, args.delta_mm)
        v["inputs"] = args.run
        (args.out / "verdict.json").write_text(json.dumps(v, indent=2, ensure_ascii=False))
        print_r(v)
        return 0
    if args.stage == "b1":
        repeat = None
        if args.repeat:
            cond, seed, path = args.repeat.split(":", 2)
            repeat = (cond, int(seed), load(Path(path)))
        v = verdict_b1(runs, args.delta_mm, repeat)
        v["inputs"] = args.run + ([f"repeat {args.repeat}"] if args.repeat else [])
        (args.out / "verdict.json").write_text(json.dumps(v, indent=2, ensure_ascii=False))
        print_b1(v)
        return 0
    v = verdict(runs, args.delta_mm)
    v["inputs"] = args.run
    (args.out / "verdict.json").write_text(json.dumps(v, indent=2, ensure_ascii=False))
    for name, r in v["runs"].items():
        print(f"{name}: success {r['success']:.3f} ({r['wilson95'][0]:.3f}-{r['wilson95'][1]:.3f}), closed {r['closed']}")
    for s, p in v["per_seed"].items():
        print(f"seed {s}: drop {p['drop']:+.3f}, k̂ {p['k_hat']}, shift {p['shift_mm']} ± {p['se_mm']} mm, "
              f"tasks in k̂ {len(p['tasks'])}, excluded {p['n_excluded']}")
        for x in p["excluded"]:
            print(f"  excluded {x['task']}: {x['reason']} (run {x['closed_run']}, reference {x['closed_reference']})")
    print(v["result"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
