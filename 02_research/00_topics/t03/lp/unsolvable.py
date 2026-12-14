"""Initial scenes of a check 2 evaluation in which a task object has already fallen off the table.

Runs in the t03-lp image on CPU (OSMesa); no policy. Rebuilds the eval env exactly as
the evaluation did (env.eval of its config_resolved.yaml: 16 envs, seed 0, ordered pool),
resets it through the same sequence (epoch 0 reset, then the ordered auto-reset ids), and
records every object position after the 15 settling steps. Object placement and settling
do not depend on the policy or the renderer, so these are the evaluation's initial scenes
[inference: same seeds, same MuJoCo; not compared against the GPU run].

Counted as unsolvable (a lower bound): an object listed under :obj_of_interest in the
task's BDDL lies below z = 0.5 m (table surfaces are at about 0.9 m, the floor at 0).

Usage (inside the container, from /data/RLinf):
  python unsolvable.py <config_resolved.yaml> <out dir> <spatial_categories.csv> [epochs]
"""
import csv
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

FLOOR_Z = 0.5


def base_bddl(bddl_path):
    # Same rule as liberoplus.envs.env_wrapper.ControlEnv: a "<base>_view_<cam>_initstate_<k>[_noise_<n>]"
    # name is not a file; the env loads <base>.bddl and takes camera, robot init and noise from the suffix.
    if "_view_" in bddl_path and "_initstate_" in bddl_path:
        return bddl_path.split("_view_")[0] + ".bddl"
    return bddl_path


def ooi(bddl_path):
    text = Path(base_bddl(bddl_path)).read_text()
    m = re.search(r"\(:obj_of_interest(.*?)\)", text, re.S)
    return m.group(1).split() if m else []


def main():
    cfg_path, out, cats = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
    epochs = int(sys.argv[4]) if len(sys.argv) > 4 else 151
    os.environ["LIBERO_TYPE"] = "plus"
    os.environ.pop("LIBERO_SUFFIX", None)
    os.environ.pop("LIBERO_PERTURBATION", None)
    from omegaconf import OmegaConf
    from rlinf.envs.sim.libero.libero_env import LiberoEnv

    category = {int(r["task_id"]): r["category"] for r in csv.DictReader(open(cats, newline=""))}
    bddl = {}
    orig = LiberoEnv.get_env_fn_params

    def get_env_fn_params(self, env_idx=None):
        params = orig(self, env_idx)
        for i, p in zip(range(self.num_envs) if env_idx is None else env_idx, params):
            bddl[int(i)] = p["bddl_file_name"]
        return params

    LiberoEnv.get_env_fn_params = get_env_fn_params
    cfg = OmegaConf.load(cfg_path).env.eval
    n = int(cfg.total_num_envs)
    env = LiberoEnv(cfg, num_envs=n, seed_offset=0, total_num_processes=1, worker_info=None)

    rows = []

    def record(epoch, idx):
        for i in idx:
            raw = env.current_raw_obs[i]
            names = ooi(bddl[int(i)])
            pos = {k[:-4]: np.asarray(raw[k]).ravel().tolist() for k in raw
                   if k.endswith("_pos") and not k.startswith("robot0_") and "_to_" not in k}
            z = [pos[o][2] for o in names if o in pos]
            t = int(env.task_ids[i])
            rows.append({"epoch": epoch, "env": int(i), "task_id": t, "trial_id": int(env.trial_ids[i]),
                         "category": category.get(t, "?"), "obj_of_interest": " ".join(names),
                         "ooi_found": len(z), "ooi_min_z": round(min(z), 4) if z else "",
                         "ooi_fell": int(bool(z) and min(z) < FLOOR_Z),
                         "any_fell": int(any(v[2] < FLOOR_Z for v in pos.values())),
                         "bddl": Path(bddl[int(i)]).name})

    env.is_start = True
    env.reset()
    record(0, range(n))
    for e in range(1, epochs):
        ids = env._get_ordered_reset_state_ids(n)
        valid = ids >= 0
        if not valid.any():
            break
        idx = np.arange(n)[valid]
        env.reset_state_ids[idx] = ids[valid]
        env.reset(env_idx=idx, reset_state_ids=env.reset_state_ids[idx])
        record(e, idx)
        if e % 10 == 0:
            print(f"epoch {e}: {len(rows)} scenes", flush=True)

    with open(out / "unsolvable.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    agg = defaultdict(lambda: [0, 0, 0, 0])
    for r in rows:
        if r["trial_id"] != 0:
            continue
        a = agg[r["category"]]
        a[0] += 1
        a[1] += r["ooi_fell"]
        a[2] += r["any_fell"]
        a[3] += r["ooi_found"] == 0
    summary = {"criterion": f"obj_of_interest below z={FLOOR_Z} m after 15 settling steps (lower bound)",
               "scenes_trial0": sum(a[0] for a in agg.values()),
               "categories": {c: {"scenes": a[0], "ooi_fell": a[1], "ooi_fell_pct": round(100 * a[1] / a[0], 2),
                                  "any_object_fell": a[2], "no_ooi_position": a[3]}
                              for c, a in sorted(agg.items())}}
    (out / "unsolvable_summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False))
    print(json.dumps(summary, ensure_ascii=False))
    try:
        env.env.close()
    except Exception as e:  # noqa: BLE001
        print(f"close: {e}")


if __name__ == "__main__":
    main()
