"""t03 O6 (f): which elements changed between consecutive saved checkpoints.

Runs inside the pinned image on CPU (run.sh moved moved). For each seed and each
window 10->20, ..., 50->60 it compares the two full_weights.pt files key by key.
Per module (the nn.Module that owns the tensor: the key without its last
component) it writes the number of elements and how many differ bit-for-bit,
and per part ("vlm" = keys with "embedder.", "action_head", "other") the
relative change ||w_b - w_a|| / ||w_a||. report.py applies BS-001 §7
prediction f to these counts. The window SFT->10 comes from the kl run
(o6_kl_meta_pid*.json), which holds the SFT weights in the same key space.

  python -I moved.py --runs /data/runs --seeds 0 1 2 --out /out/moved.json
"""
import argparse
import json
import math
from pathlib import Path

import torch

UPDATES = (10, 20, 30, 40, 50, 60)
TRAIN = {0: "s0r2", 1: "s1r3", 2: "s2r2"}  # as TRAIN in ../smoke/queue.sh
CKPT = "{run}/libero_spatial_grpo_evo1/checkpoints/global_step_{u}/actor/model_state_dict/full_weights.pt"


def part_of(key: str) -> str:
    if "embedder." in key:
        return "vlm"
    if "action_head." in key:
        return "action_head"
    return "other"


def compare(a: dict, b: dict) -> dict:
    if set(a) != set(b):
        raise SystemExit(f"key sets differ: {sorted(set(a) ^ set(b))[:5]}")
    modules, parts = {}, {}
    for k in sorted(a):
        x, y = a[k], b[k]
        if x.shape != y.shape or x.dtype != y.dtype:
            raise SystemExit(f"{k}: {tuple(x.shape)} {x.dtype} vs {tuple(y.shape)} {y.dtype}")
        changed = int((x != y).sum())
        m = modules.setdefault(k.rsplit(".", 1)[0], {"numel": 0, "changed": 0})
        m["numel"] += x.numel()
        m["changed"] += changed
        p = parts.setdefault(part_of(k), {"numel": 0, "changed": 0, "sq_diff": 0.0, "sq_norm": 0.0, "dtypes": set()})
        p["numel"] += x.numel()
        p["changed"] += changed
        p["dtypes"].add(str(x.dtype))
        if x.is_floating_point():
            p["sq_diff"] += float((y.double() - x.double()).pow(2).sum())
            p["sq_norm"] += float(x.double().pow(2).sum())
    for p in parts.values():
        p["rel_l2"] = math.sqrt(p.pop("sq_diff") / p["sq_norm"]) if p["sq_norm"] else None
        p.pop("sq_norm")
        p["dtypes"] = sorted(p["dtypes"])
    return {"modules": modules, "parts": parts}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--runs", type=Path, required=True)
    ap.add_argument("--seeds", nargs="+", type=int, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args(argv)
    windows = []
    for s in args.seeds:
        for u0, u1 in zip(UPDATES, UPDATES[1:]):
            pa, pb = (args.runs / CKPT.format(run=TRAIN[s], u=u) for u in (u0, u1))
            a = torch.load(pa, map_location="cpu", mmap=True, weights_only=True)
            b = torch.load(pb, map_location="cpu", mmap=True, weights_only=True)
            res = compare(a, b)
            windows.append({"seed": s, "from": u0, "to": u1, **res})
            print(f"s{s} {u0}->{u1}: " + ", ".join(
                f"{n} changed {p['changed']}/{p['numel']}" for n, p in sorted(res["parts"].items())), flush=True)
            del a, b
    args.out.write_text(json.dumps({"updates": UPDATES, "windows": windows}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
