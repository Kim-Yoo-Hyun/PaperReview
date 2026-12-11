"""t03 확인 1 실행 확인: RLinf v0.4 LIBERO-Plus 경로에서 GRPO group 안 env가 무엇을 공유하는가.

Runs in the t03-lp image on CPU (OSMesa); no policy, no GPU. Builds LiberoEnv with the
env.train section of a t03 stage 1' config (group of 8 envs) under LIBERO_TYPE=plus,
then follows the training reset flow twice (is_start=True, reset, update_reset_state_ids).
For every env it records the reset state id, task id, BDDL file, prompt and the object
positions after the 15 settling steps, plus the RSS of the env worker processes.

Usage (inside the container, from /data/RLinf):
  python check1.py <config_resolved.yaml> <out.json> <suffix: none|all|...> [fog]
With "fog", the group is forced to one noise 31-40 task so that reset goes through fog().
The env workers are started with spawn, so everything runs under main().
"""
import json
import os
import re
import sys
from pathlib import Path

import numpy as np


def rss_mib():
    """RSS of every other python process in the container (the env workers)."""
    out = {}
    for p in Path("/proc").iterdir():
        if not p.name.isdigit() or int(p.name) == os.getpid():
            continue
        try:
            status = (p / "status").read_text()
            cmd = (p / "cmdline").read_bytes().replace(b"\0", b" ").decode(errors="replace")
        except OSError:
            continue
        if "python" not in cmd:
            continue
        m = re.search(r"VmRSS:\s+(\d+) kB", status)
        if m:
            out[p.name] = round(int(m.group(1)) / 1024, 1)
    return out


def objects(raw):
    return {k[:-4]: [round(float(v), 4) for v in np.asarray(raw[k]).ravel()]
            for k in sorted(raw) if k.endswith("_pos") and not k.startswith("robot0_")}


def spread(objs):
    """Largest distance between envs for each object (metres)."""
    keys = set.intersection(*(set(o) for o in objs))
    return {k: round(max(float(np.linalg.norm(np.subtract(a[k], b[k])))
                         for a in objs for b in objs), 4) for k in sorted(keys)}


def main():
    cfg_path, out_path, suffix = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
    fog = len(sys.argv) > 4 and sys.argv[4] == "fog"
    os.environ["LIBERO_TYPE"] = "plus"
    os.environ.pop("LIBERO_PERTURBATION", None)
    if suffix == "none":
        os.environ.pop("LIBERO_SUFFIX", None)
    else:
        os.environ["LIBERO_SUFFIX"] = suffix

    from omegaconf import OmegaConf
    from rlinf.envs.sim.libero.libero_env import LiberoEnv

    recorded = []
    orig = LiberoEnv.get_env_fn_params

    def get_env_fn_params(self, env_idx=None):
        params = orig(self, env_idx)
        recorded.append({"env_idx": None if env_idx is None else [int(i) for i in env_idx],
                         "bddl": [p["bddl_file_name"] for p in params]})
        return params

    LiberoEnv.get_env_fn_params = get_env_fn_params

    cfg = OmegaConf.load(cfg_path).env.train
    group = int(cfg.group_size)
    env = LiberoEnv(cfg, num_envs=group, seed_offset=0, total_num_processes=1, worker_info=None)

    if fog:
        names = [t.name for t in env.task_suite.tasks]
        tid = next(i for i, n in enumerate(names)
                   if (m := re.search(r"_noise_(\d+)", n)) and 31 <= int(m.group(1)) <= 40)
        env.specific_reset_id = int(env.cumsum_trial_id_bins[tid - 1]) if tid > 0 else 0
        env.update_reset_state_ids()

    rounds = []
    for r in range(2):
        env.is_start = True
        env.reset()
        raws = env.current_raw_obs
        rounds.append({
            "round": r,
            "reset_state_ids": [int(x) for x in env.reset_state_ids],
            "task_ids": [int(x) for x in env.task_ids],
            "task_names": [env.task_suite.get_task(int(t)).name for t in env.task_ids],
            "prompts": list(env.task_descriptions),
            "bddl_used": recorded[-1]["bddl"],
            "objects": [objects(raw) for raw in raws],
            "agentview_mean": [round(float(np.asarray(raw["agentview_image"]).mean()), 3)
                               for raw in raws],
            "rss_mib": rss_mib(),
        })
        env.update_reset_state_ids()

    summary = [{
        "round": x["round"],
        "distinct_tasks": len(set(x["task_ids"])),
        "distinct_bddl": len(set(x["bddl_used"])),
        "distinct_prompts": len(set(x["prompts"])),
        "object_spread_m": spread(x["objects"]),
        "env_rss_mib": sorted(x["rss_mib"].values()),
    } for x in rounds]
    out_path.write_text(json.dumps({"suffix": suffix, "fog": fog, "group_size": group,
                                    "seed": int(cfg.seed), "summary": summary, "rounds": rounds},
                                   indent=1, ensure_ascii=False))
    print(json.dumps(summary, indent=1, ensure_ascii=False))
    try:
        env.env.close()
    except Exception as e:  # noqa: BLE001
        print(f"close: {e}")


if __name__ == "__main__":
    main()
