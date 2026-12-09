"""t03 O6 report: BS-001 §7 stage-0 predictions b, c, e, f on the t03 checkpoints.

Rules: o6/README.md (결과 확인 전 기록, 2026-12-08). Written before any
stage-1' or O6 result was read; exercised only on synthetic data
(test_report.py). Stdlib only. Stage-1' loaders and P1-P3 come from
../analysis/judge.py unchanged.

  python3 report.py --plan          runs still needed, with commands
  python3 report.py [--markdown OUT] [--json OUT]
"""
import argparse
import csv
import json
import math
import random
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "analysis"))
import judge as J  # noqa: E402

TASKS = J.TASKS
UPDATES = J.CURVE_UPDATES
ALPHA = 0.05                       # repository rule: two-sided Fisher 5%
HIGH_BASELINE = Fraction(95, 100)  # analysis/README.md: P1 is not read at or above this baseline
# BS-001 §7 stage 0, quoted thresholds
B_SNR, B_ABS_COS = 0.1, 0.05       # b(H2): SNR < 0.1 and mean |cos| < 0.05
C_COS = -0.1                       # c(H1): mean cos(collapsed, others) < -0.1
F_TOP, F_SHARE = 2, 0.5            # f(H6): half or more of moved elements in one or two modules
WINDOW = 20                        # c: "붕괴 직전 20 iteration 구간"
Z_EXPECTED, Z_TOL = math.sqrt(2 / math.pi), 0.05   # implementation check of the KL heads
BOOT_N, BOOT_SEED, CI = 1000, 20261208, (0.05, 0.95)


# ------------------------------------------------------------------ helpers
def fisher_two_sided(a: int, n1: int, b: int, n2: int) -> float:
    """Two-sided Fisher exact p for a/n1 vs b/n2 (sum of tables no more likely)."""
    K, N = a + b, n1 + n2
    den = math.comb(N, n1)
    prob = {x: Fraction(math.comb(K, x) * math.comb(N - K, n1 - x), den)
            for x in range(max(0, n1 + K - N), min(K, n1) + 1)}
    obs = prob[a]
    return float(sum(p for p in prob.values() if p <= obs))


def percentile(xs, q):
    s = sorted(xs)
    pos = q * (len(s) - 1)
    lo, hi = math.floor(pos), math.ceil(pos)
    return s[lo] + (s[hi] - s[lo]) * (pos - lo)


def r(st) -> Fraction:
    return Fraction(*st)


def overall(labels):
    """All defined 성립 -> 성립, all 불성립 -> 불성립, mixed -> 일부; none defined -> 판정 불가."""
    d = [x for x in labels if x in ("성립", "불성립")]
    if not d:
        return "판정 불가"
    if all(x == "성립" for x in d):
        return "성립"
    if all(x == "불성립" for x in d):
        return "불성립"
    return "일부"


def run_dir(results: Path, name: str) -> Path:
    d = J.find_run(results, name)
    meta = d / "run_meta.json"
    if not meta.exists():
        raise J.InputError(f"{name}: run_meta.json 없음")
    code = json.loads(meta.read_text()).get("exit_code")
    if code != 0:
        raise J.InputError(f"{name}: exit_code {code}")
    return d


# --------------------------------------------------------- 0 and the gate
def eligibility(j: dict) -> dict:
    if not j["decided"]:
        return {"eligible": False, "why": "단계 1′ 판정 불가: " + j["message"]}
    base_rate = r(j["baseline_agg"])
    why = f"P1 {J.verdict(j['P1'])}, P2 {J.verdict(j['P2'])}, 출발점 집계 {float(base_rate):.3f}"
    if j["P1"] is True and j["P2"] is True:
        return {"eligible": True, "why": why + " → 1·2행"}
    if j["P2"] is True and base_rate >= HIGH_BASELINE:
        return {"eligible": False, "why": why + " → 출발점이 높아 P1을 읽지 않는 경우: O6을 돌릴지 사용자가 정한다"}
    return {"eligible": False, "why": why + " → 1·2행이 아니다"}


def collapsed_by_seed(j: dict) -> dict:
    return {s: list(i["p2"]["collapsed"]) for s, i in j["seeds"].items() if i["p2"]}


def maintained(collapsed_tasks, base) -> list:
    return [t for t in TASKS if t not in collapsed_tasks and base[t][0] > 0]


def gate(pairs, sde_sft: dict, sde60: dict, ode60: dict) -> dict:
    rows = []
    for s, k in pairs:
        b, a, o = sde_sft[k], sde60[s][k], ode60[s][k]
        p = fisher_two_sided(a[0], a[1], o[0], o[1])
        if r(a) < r(b) / 2:
            label = "SDE에서도 붕괴"
        elif r(a) > r(o) and p < ALPHA:
            label = "표집기 불일치"
        else:
            label = "미결"
        rows.append({"seed": s, "task": k, "sde_sft": b, "sde_u60": a, "ode_u60": o, "p": p, "label": label})
    stop = bool(rows) and all(x["label"] == "표집기 불일치" for x in rows)
    return {"rows": rows, "stop": stop,
            "judged_pairs": [(x["seed"], x["task"]) for x in rows if x["label"] == "SDE에서도 붕괴"]}


# ------------------------------------------------------- windows and plan
def onset(curve: dict, base: tuple):
    """First checkpoint whose evaluation is below base/2 (the P2 threshold); None if an eval is missing."""
    for u in UPDATES:
        ev = curve.get(u)
        if ev is None:
            return None
        if r(ev) < r(base) / 2:
            return u
    return None


def window_run(s: int, N: int) -> str:
    return "grad-n10" if N == 10 else f"grad-s{s}-n{N}"


def window_ckpts(N: int) -> list:
    return [u for u in (N - WINDOW, N - WINDOW // 2) if u >= 0]


# Training run name per seed, as TRAIN in ../smoke/queue.sh (seed 1 was rerun as s1r3;
# /data/runs/s1r2 keeps checkpoints 10 and 20 of the failed try). test_report.py checks the copies.
TRAIN = {0: "s0r2", 1: "s1r3", 2: "s2r2"}
CKPT60 = "/data/runs/{run}/libero_spatial_grpo_evo1/checkpoints/global_step_60/actor/model_state_dict/full_weights.pt"


def plan(rep: dict, o6: Path) -> list:
    """Runs the rules call for, in order, with commands and whether each finished (exit 0)."""
    if not rep["stage1"]["eligible"]:
        return []
    seeds = sorted(s for s, ks in rep["collapsed"].items() if ks)
    runs = [("moved", "./run.sh moved moved"), ("test", "./run.sh test test"),
            ("sde-sft", "./run.sh sde-eval sde-sft")]
    runs += [(f"sde-s{s}-u60", f"./run.sh sde-eval sde-s{s}-u60 runner.ckpt_path={CKPT60.format(run=TRAIN[s])}") for s in seeds]
    if "gate" in rep and not rep["gate"]["stop"]:
        runs.append(("kl-sft", "./run.sh kl kl-sft"))
        for s, k in rep["gate"]["judged_pairs"]:
            N = rep["onsets"].get((s, k))
            if N is not None and window_run(s, N) not in [n for n, _ in runs]:
                runs.append((window_run(s, N), f"./run.sh grad {window_run(s, N)}"))
    out = []
    for name, cmd in runs:
        try:
            run_dir(o6, name)
            done = True
        except (J.InputError, OSError):
            done = False
        out.append((name, cmd, done))
    return out


# -------------------------------------------------------------------- (e)
def kl_means(d: Path) -> dict:
    files = sorted(d.glob("o6_kl_pid*.csv"))
    if not files:
        raise J.InputError(f"{d.name}: o6_kl_pid*.csv 없음")
    sums, z_sum, z_n = {}, 0.0, 0
    for f in files:
        with open(f, newline="") as fh:
            for row in csv.DictReader(fh):
                t = int(row["task"])
                z_sum += float(row["z_abs"])
                z_n += 1
                for c, v in row.items():
                    if c.startswith(("w_", "c_")):
                        acc = sums.setdefault(c, {}).setdefault(t, [0.0, 0])
                        acc[0] += float(v)
                        acc[1] += 1
    means = {c: {t: a[0] / a[1] for t, a in dd.items()} for c, dd in sums.items()}
    states = {t: n for t, (_, n) in next(iter(sums.values())).items()} if sums else {}
    metas = [json.loads(f.read_text()) for f in sorted(d.glob("o6_kl_meta_pid*.json"))]
    return {"mean": means, "z_abs": z_sum / z_n if z_n else None, "states": states, "meta": metas[0] if metas else None}


def section_e(judged, collapsed, base, kl) -> dict:
    rows = []
    for s, k in judged:
        col = kl["mean"].get(f"c_s{s}_60", {})
        vals = {j: col[j] for j in maintained(collapsed[s], base) if j in col}
        kk = col.get(k)
        if kk is None or not vals:
            label = "판정 불가"
        else:
            label = "성립" if kk > max(vals.values()) else "불성립"
        rows.append({"seed": s, "task": k, "kl": kk, "maint_max": max(vals.values()) if vals else None,
                     "maint_max_task": max(vals, key=vals.get) if vals else None, "label": label})
    z_ok = kl["z_abs"] is not None and abs(kl["z_abs"] - Z_EXPECTED) <= Z_TOL
    res = {"rows": rows, "z_abs": kl["z_abs"], "z_ok": z_ok, "states": kl["states"],
           "overall": overall([x["label"] for x in rows]) if z_ok else "판정 안 함(KL head 재구성 점검 실패)"}
    meta = kl["meta"] or {}
    mv = meta.get("head_movement_from_sft", {})
    res["head_rel_l2_sft_to_60"] = {}
    for s in collapsed:
        m = mv.get(f"s{s}u60")
        if m:
            sq_d = sum(v["sq_diff"] for v in m.values())
            sq_n = sum(v["sq_norm"] for v in m.values())
            res["head_rel_l2_sft_to_60"][s] = math.sqrt(sq_d / sq_n) if sq_n else None
    dt = meta.get("dtypes", {})
    res["dtype_note"] = (None if not dt or all(v == dt.get("sft") for v in dt.values())
                         else "SFT head와 체크포인트의 dtype이 다르다: SFT→10 창의 원소 변경 수는 세지 않는다")
    res["curves"] = {s: {c: kl["mean"].get(f"{c}_s{s}_{u}") for c in ("w", "c") for u in UPDATES} for s in collapsed}
    return res


# ------------------------------------------------------------------ (b)(c)
def _stats(cross, pairs, sq, n) -> dict:
    """cross[k][j]: sum of <g_a, g_b> over groups a in k, b in j, excluding a and b being the same group;
    pairs[k]: number of such (a, b) pairs inside task k; sq[k] = sum ||g||^2; n[k] = groups."""
    T = len(n)
    musq, trS, snr = [None] * T, [None] * T, [None] * T
    for k in range(T):
        if n[k] >= 2 and pairs[k] > 0:
            musq[k] = cross[k][k] / pairs[k]
            trS[k] = sq[k] / n[k] - musq[k]
            snr[k] = musq[k] / trS[k] if trS[k] > 0 else None
    cos = [[None] * T for _ in range(T)]
    for k in range(T):
        for j in range(T):
            if j != k and musq[k] is not None and musq[j] is not None and musq[k] > 0 and musq[j] > 0:
                cos[k][j] = cross[k][j] / (n[k] * n[j]) / math.sqrt(musq[k] * musq[j])
    pair = [abs(cos[k][j]) for k in range(T) for j in range(k + 1, T) if cos[k][j] is not None]
    others = []
    for k in range(T):
        c = [cos[k][j] for j in range(T) if cos[k][j] is not None]
        others.append(sum(c) / len(c) if c else None)
    return {"n": list(n), "musq": musq, "trS": trS, "snr": snr, "cos": cos,
            "abs_cos_mean": sum(pair) / len(pair) if pair else None, "cos_with_others": others}


def window_stats(gram, sq, n) -> dict:
    """gram[k][j] = <S_k, S_j> (task sums of group gradients), sq[k] = sum ||g||^2, n[k] = groups.
    Unbiased: ||mu_k||^2 = (||S_k||^2 - sum||g||^2)/(n(n-1)), tr Sigma_k = sum||g||^2/n - ||mu_k||^2."""
    T = len(n)
    cross = [[gram[k][j] - (sq[k] if j == k else 0.0) for j in range(T)] for k in range(T)]
    return _stats(cross, [m * (m - 1) for m in n], sq, n)


def bootstrap(G, task_of, n_tasks, boot=BOOT_N, seed=BOOT_SEED) -> dict:
    """Group bootstrap, stratified by task, from a group Gram matrix. A resampled group may repeat;
    pairs of copies of the same group are left out of ||mu||^2, as in the point estimate."""
    rng = random.Random(seed)
    pos = [[i for i, t in enumerate(task_of) if t == k] for k in range(n_tasks)]
    n = [len(p) for p in pos]
    keys = ("snr", "cos_with_others")
    draws = {key: [[] for _ in range(n_tasks)] for key in keys}
    draws["abs_cos_mean"] = []
    for _ in range(boot):
        w = {}
        for k in range(n_tasks):
            for i in (rng.choice(pos[k]) for _ in pos[k]):
                w[i] = w.get(i, 0) + 1
        idx = list(w)
        cross = [[0.0] * n_tasks for _ in range(n_tasks)]
        sq = [0.0] * n_tasks
        dup = [0] * n_tasks
        for ia in idx:
            ta, wa, row = task_of[ia], w[ia], G[ia]
            sq[ta] += wa * row[ia]
            dup[ta] += wa * wa
            acc = cross[ta]
            for ib in idx:
                if ib != ia:
                    acc[task_of[ib]] += wa * w[ib] * row[ib]
        st = _stats(cross, [m * m - d for m, d in zip(n, dup)], sq, n)
        for key in keys:
            for k in range(n_tasks):
                if st[key][k] is not None:
                    draws[key][k].append(st[key][k])
        if st["abs_cos_mean"] is not None:
            draws["abs_cos_mean"].append(st["abs_cos_mean"])
    ci = lambda d: (percentile(d, CI[0]), percentile(d, CI[1]), len(d)) if d else None
    return {"snr": [ci(d) for d in draws["snr"]], "cos_with_others": [ci(d) for d in draws["cos_with_others"]],
            "abs_cos_mean": ci(draws["abs_cos_mean"])}


def section_bc(o6: Path, judged, onsets, errs) -> dict:
    windows, c_rows = {}, []
    for s, k in judged:
        N = onsets.get((s, k))
        if N is None:
            c_rows.append({"seed": s, "task": k, "onset": None, "label": "판정 불가"})
            continue
        name = window_run(s, N)
        if name not in windows:
            try:
                g = json.loads((run_dir(o6, name) / "o6_grad.json").read_text())
            except (J.InputError, OSError) as e:
                errs.append(f"(b)(c) {e}")
                windows[name] = None
            else:
                sq = [0.0] * len(g["n"])
                for gr in g["groups"]:
                    sq[gr["task"]] += gr["sqnorm"]
                st = window_stats(g["S_gram"], sq, g["n"])
                ci = (bootstrap(g["sketch_gram"], [gr["task"] for gr in g["groups"]], len(g["n"]))
                      if g.get("sketch_gram") else {"snr": [None] * len(g["n"]),
                                                    "cos_with_others": [None] * len(g["n"]), "abs_cos_mean": None})
                snr_def = [x for x in st["snr"] if x is not None]
                if not snr_def or st["abs_cos_mean"] is None:
                    b = "판정 불가"
                else:
                    b = "성립" if max(snr_def) < B_SNR and st["abs_cos_mean"] < B_ABS_COS else "불성립"
                segs = {}
                for gr in g["groups"]:
                    if gr.get("approx_kl_mean") is not None:
                        segs.setdefault(gr["segment"], []).append(gr["approx_kl_mean"])
                windows[name] = {"seed": s, "onset": N, "ckpts": window_ckpts(N), "stats": st, "ci": ci, "b": b,
                                 "updates": g["updates_done"],
                                 "filtered_fraction": (sum(gr["filtered"] for gr in g["groups"]) / len(g["groups"])
                                                       if g["groups"] else None),
                                 "approx_kl_by_segment": {k_: sum(v) / len(v) for k_, v in segs.items()}}
        w = windows[name]
        if w is None:
            c_rows.append({"seed": s, "task": k, "onset": N, "label": "판정 불가"})
            continue
        m = w["stats"]["cos_with_others"][k]
        c_rows.append({"seed": s, "task": k, "onset": N, "window": name, "cos_mean": m,
                       "ci": w["ci"]["cos_with_others"][k],
                       "label": "판정 불가" if m is None else ("성립" if m < C_COS else "불성립")})
    return {"windows": windows, "c_rows": c_rows,
            "b_overall": overall([w["b"] for w in windows.values() if w]),
            "c_overall": overall([x["label"] for x in c_rows])}


# -------------------------------------------------------------------- (f)
def f_window(modules: dict) -> dict:
    if any(m["changed"] is None for m in modules.values()):
        return {"label": "판정 불가", "why": "dtype이 달라 원소 변경을 세지 않음"}
    total = sum(m["changed"] for m in modules.values())
    if total == 0:
        return {"label": "판정 불가", "why": "바뀐 원소 없음"}
    top = sorted(modules, key=lambda n: (-modules[n]["changed"], n))[:F_TOP]
    share = sum(modules[n]["changed"] for n in top) / total
    numel = sum(m["numel"] for m in modules.values())
    return {"label": "성립" if share >= F_SHARE else "불성립", "top": top, "share": share, "changed": total,
            "top_numel_share": sum(modules[n]["numel"] for n in top) / numel}


def section_f(kl_meta, moved) -> dict:
    rows = []
    mv = (kl_meta or {}).get("head_movement_from_sft", {})
    for s in J.SEEDS:
        if f"s{s}u10" in mv:
            rows.append({"seed": s, "from": 0, "to": 10, "scope": "action head", **f_window(mv[f"s{s}u10"])})
    vlm_ok = None
    if moved:
        vlm_ok = all(w["parts"].get("vlm", {}).get("changed", 1) == 0 for w in moved["windows"])
        for w in moved["windows"]:
            rows.append({"seed": w["seed"], "from": w["from"], "to": w["to"], "scope": "전체", **f_window(w["modules"])})
    return {"rows": rows, "overall": overall([x["label"] for x in rows]), "vlm_identical": vlm_ok}


# ------------------------------------------------------------ next action
def next_action(rep: dict) -> str:
    """Stage 2 starts with O3 whatever stage 0 shows (card, 진행 순서 3); b and c become the prediction for O3."""
    b, c = rep["bc"]["b_overall"], rep["bc"]["c_overall"]
    head = "단계 2는 O3(붕괴 과제만으로 학습)부터 한다. "
    if c == "성립" and b == "불성립":
        return head + "단계 0이 H1을 가리킨다: 붕괴 과제는 단일 과제 학습에서 붕괴하지 않는다고 예측한다."
    if b == "성립" and c == "불성립":
        return head + "단계 0이 H2를 가리킨다: 붕괴 과제는 단일 과제 학습에서도 비슷하게 하락한다고 예측한다."
    return head + "단계 0이 한 가설을 가리키지 않아 O3 결과를 예측하지 않는다."


# ------------------------------------------------------------------- main
def build(stage1: Path, o6: Path) -> dict:
    rep = {"errors": []}
    errs = rep["errors"]
    j = J.judge(stage1)
    rep["stage1"] = eligibility(j)
    if not rep["stage1"]["eligible"]:
        rep["stop"] = "O6을 돌리지 않는다"
        return rep
    base = j["baseline"]
    collapsed = collapsed_by_seed(j)
    rep["collapsed"] = collapsed
    pairs = [(s, k) for s, ks in collapsed.items() for k in ks]
    seeds = sorted(s for s, ks in collapsed.items() if ks)
    sde_sft = J.try_load(o6, "sde-sft", errs)
    sde60 = {s: J.try_load(o6, f"sde-s{s}-u60", errs) for s in seeds}
    ode60 = {s: J.try_load(stage1, f"s{s}-u60", errs) for s in seeds}
    if sde_sft is None or any(v is None for v in (*sde60.values(), *ode60.values())):
        rep["stop"] = "관문 입력 누락: sde-sft와 붕괴 시드의 sde-s<s>-u60을 먼저 돌린다"
        return rep
    rep["gate"] = gate(pairs, sde_sft, sde60, ode60)
    if rep["gate"]["stop"]:
        rep["stop"] = "모든 붕괴 쌍이 표집기 불일치다: b·c·e·f를 돌리지 않고 사용자에게 보고한다"
        return rep
    curves = {s: {u: J.try_load(stage1, f"s{s}-u{u}", errs) for u in UPDATES} for s in seeds}
    judged = rep["gate"]["judged_pairs"]
    rep["onsets"] = {(s, k): onset({u: (e[k] if e else None) for u, e in curves[s].items()}, base[k])
                     for s, k in judged}
    kl = None
    try:
        kl = kl_means(run_dir(o6, "kl-sft"))
        rep["e"] = section_e(judged, collapsed, base, kl)
    except (J.InputError, OSError, KeyError, ValueError) as e:
        errs.append(f"(e) {e}")
    rep["bc"] = section_bc(o6, judged, rep["onsets"], errs)
    moved = None
    try:
        moved = json.loads((run_dir(o6, "moved") / "moved.json").read_text())
    except (J.InputError, OSError, KeyError) as e:
        errs.append(f"(f) {e}")
    rep["f"] = section_f(kl["meta"] if kl else None, moved)
    rep["next"] = next_action(rep)
    return rep


def _f(x, d=4):
    return "—" if x is None else (f"{x:.{d}g}" if isinstance(x, float) else str(x))


def _ci(c):
    return "" if c is None else f" [{c[0]:.3g}, {c[1]:.3g}]"


def render(rep: dict) -> str:
    L = ["# t03 O6 보고", "", "규칙: [README](./README.md) (결과 확인 전 기록, 2026-12-08). 생성: report.py.", "",
         "## 0. 대상 여부", "", f"- {rep['stage1']['why']}"]
    if "gate" in rep:
        g = rep["gate"]
        L += ["", "## 1. 관문: 붕괴가 학습 표집기에서도 있는가", "",
              "| 시드 | 과제 | SDE SFT | SDE u60 | ODE u60 | Fisher p | 판정 |", "|---|---|---|---|---|---|---|"]
        for x in g["rows"]:
            L.append(f"| {x['seed']} | {x['task']} | {x['sde_sft'][0]}/{x['sde_sft'][1]} | {x['sde_u60'][0]}/{x['sde_u60'][1]} "
                     f"| {x['ode_u60'][0]}/{x['ode_u60'][1]} | {x['p']:.3g} | {x['label']} |")
        L += ["", f"- 판정에 쓰는 쌍: {g['judged_pairs']}"]
        if "onsets" in rep:
            L.append(f"- 붕괴 시점 N: {', '.join(f's{s} 과제 {k}: {n}' for (s, k), n in rep['onsets'].items())}")
    if rep.get("stop"):
        L += ["", f"**멈춤:** {rep['stop']}"]
    if "e" in rep:
        e = rep["e"]
        L += ["", "## 2. 예측 e: 무너진 과제의 누적 정책 KL이 유지된 과제보다 크다", "",
              f"- 구현 점검: 평균 z_abs {_f(e['z_abs'])} (기대 {Z_EXPECTED:.3f} ± {Z_TOL}) → {'통과' if e['z_ok'] else '실패'}",
              f"- 과제별 상태 수: {e['states']}"] + ([f"- 주의: {e['dtype_note']}"] if e["dtype_note"] else [])
        L += ["", "| 시드 | 과제 | KL(SFT→60) | 유지 과제 최댓값 (과제) | 판정 |", "|---|---|---|---|---|"]
        for x in e["rows"]:
            L.append(f"| {x['seed']} | {x['task']} | {_f(x['kl'])} | {_f(x['maint_max'])} ({_f(x['maint_max_task'])}) | {x['label']} |")
        L += ["", f"- **e: {e['overall']}**",
              f"- 파라미터 이동량: 같은 시드의 과제들은 파라미터를 공유하므로 두 집단의 이동량은 구성상 같다. "
              f"시드별 action head ‖θ60−θSFT‖/‖θSFT‖: {e['head_rel_l2_sft_to_60']}"]
    if "bc" in rep:
        bc = rep["bc"]
        L += ["", "## 3. 예측 b(H2)·c(H1): 붕괴 직전 20 갱신 구간의 기울기", ""]
        for name, w in bc["windows"].items():
            if w is None:
                L.append(f"- {name}: 입력 없음")
                continue
            st, ci = w["stats"], w["ci"]
            L += [f"**{name}** (시드 {w['seed']}, N={w['onset']}, 체크포인트 {w['ckpts']}, 갱신 {w['updates']}회, "
                  f"필터로 가려진 group {w['filtered_fraction']:.2f}, segment별 approx_kl "
                  f"{ {k_: round(v, 6) for k_, v in w['approx_kl_by_segment'].items()} })", "",
                  "| 과제 | group | SNR | 나머지 과제와 cos 평균 |", "|---|---|---|---|"]
            for k in range(len(st["n"])):
                L.append(f"| {k} | {st['n'][k]} | {_f(st['snr'][k])}{_ci(ci['snr'][k])} | "
                         f"{_f(st['cos_with_others'][k])}{_ci(ci['cos_with_others'][k])} |")
            L += ["", f"- 과제 간 |cos| 평균 {_f(st['abs_cos_mean'])}{_ci(ci['abs_cos_mean'])}; "
                  f"b(모든 SNR < {B_SNR}, |cos| 평균 < {B_ABS_COS}): {w['b']}", ""]
        L += ["| 시드 | 과제 | N | 나머지 과제와 cos 평균 | c 판정(< −0.1) |", "|---|---|---|---|---|"]
        for x in bc["c_rows"]:
            L.append(f"| {x['seed']} | {x['task']} | {_f(x['onset'])} | {_f(x.get('cos_mean'))}{_ci(x.get('ci'))} | {x['label']} |")
        L += ["", f"- **b: {bc['b_overall']}**, **c: {bc['c_overall']}**"]
    if "f" in rep:
        f = rep["f"]
        L += ["", "## 4. 예측 f(H6): 움직인 원소의 절반 이상이 한두 모듈에 몰린다", "",
              f"- VLM이 연속 체크포인트 사이에서 비트 단위로 같다: {_f(f['vlm_identical'])}", "",
              "| 시드 | 창 | 범위 | 바뀐 원소 | 상위 2개 모듈 몫 | 상위 2개 모듈 | 그 모듈의 원소 몫 | 판정 |", "|---|---|---|---|---|---|---|---|"]
        for x in f["rows"]:
            L.append(f"| {x['seed']} | {x['from']}→{x['to']} | {x['scope']} | {_f(x.get('changed'))} | {_f(x.get('share'), 3)} | "
                     f"{', '.join(x.get('top', [])) or x.get('why', '')} | {_f(x.get('top_numel_share'), 3)} | {x['label']} |")
        L += ["", f"- **f: {f['overall']}**"]
    if "next" in rep:
        L += ["", "## 5. 단계 2로 넘기는 것 (카드 진행 순서 3번)", "", f"- {rep['next']}",
              "- O4는 O3 결과를 보고 정한다."]
        if rep.get("e", {}).get("overall") == "불성립":
            L.append("- e 불성립: BS-001 §7 \"KL로도 갈리지 않으면 §3 식을 다시 쓴다\" → blindspots/LOG.md에 올린다.")
        L.append("- 관문과 b·c·e·f의 결과는 BS-001 갱신 기록에 날짜와 함께 남긴다.")
    if rep["errors"]:
        L += ["", "## 입력 문제", ""] + [f"- {x}" for x in rep["errors"]]
    return "\n".join(L) + "\n"


def to_json(rep):
    def conv(x):
        if isinstance(x, Fraction):
            return float(x)
        if isinstance(x, dict):
            return {str(k): conv(v) for k, v in x.items()}
        if isinstance(x, (list, tuple, set)):
            return [conv(v) for v in x]
        return x
    return conv(rep)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--stage1", type=Path, default=J.DEFAULT_RESULTS)
    ap.add_argument("--o6", type=Path, default=HERE / "results")
    ap.add_argument("--plan", action="store_true", help="list the O6 runs the rules call for")
    ap.add_argument("--json", type=Path)
    ap.add_argument("--markdown", type=Path)
    args = ap.parse_args(argv)
    rep = build(args.stage1, args.o6)
    if args.plan:
        print(rep["stage1"]["why"])
        if rep.get("stop"):
            print("멈춤:", rep["stop"])
        for name, cmd, done in plan(rep, args.o6):
            print(f"{'끝남' if done else '할 일':4s} {name:16s} {cmd}")
        if "gate" not in rep and rep["stage1"]["eligible"]:
            print("kl-sft와 구간 실행(grad-…)은 관문 판정 뒤에 정해진다.")
        return 0
    md = render(rep)
    print(md)
    if args.markdown:
        args.markdown.write_text(md)
    if args.json:
        args.json.write_text(json.dumps(to_json(rep), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
