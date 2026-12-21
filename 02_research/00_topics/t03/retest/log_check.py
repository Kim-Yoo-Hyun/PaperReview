#!/usr/bin/env python3
"""Exploration (not a verdict; README "탐색: 5행의 구현·예산 점검", 2026-12-21, user decision).

  metrics      per update and seed, from the train.log update tables: success_once,
               loss_mask_fraction, advantages_mean/max/min, actor/approx_kl, actor/grad_norm,
               actor/clip_fraction, actor/policy_loss_abs, actor/ratio_abs. Derived per update:
                 keep_lb   = ceil(16 * loss_mask_fraction) / 16, a lower bound on the share of the
                             16 groups that passed the [0.1, 0.9] filter (the mask also hides steps
                             after an episode ends, so loss_mask_fraction <= kept share)
                 k_lo/k_hi = success counts (of 8) implied by advantages_max/min under GRPO with
                             binary returns and unbiased std: success side (1-m)/s, fail side -m/s
  config-diff  leaf-by-leaf differences between the official RLinf Evo-1 config (Hydra defaults
               merged as written in the file) and a resolved config of ours.

Usage (host python3 with PyYAML only for config-diff; read-only):
  python3 log_check.py metrics [--csv OUT]
  python3 log_check.py config-diff <RLinf examples/embodiment/config dir> <our config_resolved.yaml>
"""
import argparse
import csv
import math
import re
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
RUNS = {0: ("20261217-s0r2", -12.49), 1: ("20261218-s1", -0.33), 2: ("20261219-s2", -2.91)}
KEYS = ["success_once", "loss_mask_fraction", "advantages_mean", "advantages_max", "advantages_min",
        "actor/approx_kl", "actor/grad_norm", "actor/clip_fraction", "actor/policy_loss_abs",
        "actor/ratio_abs"]
STEP = re.compile(r"Global Step:\s+(\d+)/60")
NUM = r"(-?[0-9.]+(?:e[-+]?\d+)?)"
G, NGROUPS = 8, 16


def adv_k(v, side):
    """Success count k of a group of G whose success (side=+1) / failure (-1) advantage is v."""
    best = None
    for k in range(1, G):
        m = k / G
        s = math.sqrt(k * (G - k) / (G * (G - 1)))
        a = (1 - m) / s if side > 0 else -m / s
        if best is None or abs(a - v) < abs(best[1] - v):
            best = (k, a)
    return best[0] if best and abs(best[1] - v) < 0.01 else None


def per_update(log):
    marks = list(STEP.finditer(log))
    out = {}
    for i, m in enumerate(marks):
        n = int(m.group(1))
        if n in out:
            continue
        seg = log[m.end(): marks[i + 1].start() if i + 1 < len(marks) else len(log)]
        row = {}
        for k in KEYS:
            f = re.search(r"│" + re.escape(k) + "=" + NUM, seg)
            if f:
                row[k] = float(f.group(1))
        if len(row) == len(KEYS):
            row["keep_lb"] = math.ceil(NGROUPS * row["loss_mask_fraction"] - 1e-9) / NGROUPS
            row["k_lo"] = adv_k(row["advantages_max"], +1)
            row["k_hi"] = adv_k(row["advantages_min"], -1)
            out[n] = row
    return out


def metrics(a):
    data = {s: per_update((RES / d / "train.log").read_text(errors="replace")) for s, (d, _) in RUNS.items()}
    cols = ["success_once", "keep_lb", "loss_mask_fraction", "advantages_mean", "actor/approx_kl",
            "actor/grad_norm", "actor/clip_fraction", "actor/policy_loss_abs", "actor/ratio_abs"]
    for lo, hi in ((1, 60), (1, 30), (31, 60)):
        print(f"\n## updates {lo}-{hi}: mean (min-max)")
        print("| seed | eval vs A (%p) | n | " + " | ".join(c.split("/")[-1] for c in cols) + " | k_lo / k_hi seen |")
        print("|---" * (len(cols) + 4) + "|")
        for s, (d, dev) in RUNS.items():
            rows = [data[s][n] for n in range(lo, hi + 1) if n in data[s]]
            cells = []
            for c in cols:
                v = [r[c] for r in rows]
                cells.append(f"{st.mean(v):.4g} ({min(v):.3g}–{max(v):.3g})")
            klo = sorted({r["k_lo"] for r in rows if r["k_lo"]})
            khi = sorted({r["k_hi"] for r in rows if r["k_hi"]})
            print(f"| {s} | {dev:+.1f} | {len(rows)} | " + " | ".join(cells) + f" | {klo} / {khi} |")
    if a.csv:
        with open(a.csv, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["seed", "update"] + KEYS + ["keep_lb", "k_lo", "k_hi"])
            for s in RUNS:
                for n in sorted(data[s]):
                    r = data[s][n]
                    w.writerow([s, n] + [r[k] for k in KEYS] + [r["keep_lb"], r["k_lo"], r["k_hi"]])


def config_diff(a):
    import yaml

    def load(p):
        return yaml.safe_load(Path(p).read_text()) or {}

    def merge(dst, src):
        for k, v in src.items():
            if isinstance(v, dict) and isinstance(dst.get(k), dict):
                merge(dst[k], v)
            else:
                dst[k] = v
        return dst

    def resolve(cdir, rel):
        cfg = load(cdir / rel)
        out = {}
        for d in cfg.pop("defaults", []) or []:
            if isinstance(d, str) and "@" in d:
                grp, at = d.split("@")
                sub = resolve(cdir, grp + ".yaml")
                node = out
                for part in at.split(".")[:-1]:
                    node = node.setdefault(part, {})
                node[at.split(".")[-1]] = merge(node.get(at.split(".")[-1], {}), sub)
            elif isinstance(d, str) and d != "_self_":
                merge(out, resolve(cdir, d + ".yaml"))
        return merge(out, cfg)

    def flat(d, p=""):
        for k, v in d.items():
            if isinstance(v, dict):
                yield from flat(v, f"{p}{k}.")
            else:
                yield f"{p}{k}", v

    off = dict(flat(resolve(Path(a.cfgdir), "libero_spatial_grpo_evo1.yaml")))
    ours = dict(flat(load(a.ours)))
    skip = re.compile(r"^(hydra|cluster|runner\.logger|.*path|.*dir|.*_name$|.*ckpt)")
    print("| key | official | ours |\n|---|---|---|")
    for k in sorted(set(off) | set(ours)):
        if skip.match(k):
            continue
        o, u = off.get(k, "(none)"), ours.get(k, "(none)")
        if str(o) != str(u) and not (isinstance(o, str) and "${" in o):
            print(f"| `{k}` | {o} | {u} |")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("metrics")
    m.add_argument("--csv", type=Path)
    c = sub.add_parser("config-diff")
    c.add_argument("cfgdir")
    c.add_argument("ours")
    a = ap.parse_args()
    metrics(a) if a.cmd == "metrics" else config_diff(a)


if __name__ == "__main__":
    main()
