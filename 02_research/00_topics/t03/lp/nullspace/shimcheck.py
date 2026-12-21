"""CPU check of shim/ before the GPU evaluation (README.md section 2, "U를 켜는 방법").

run (inside t03-lp:0.1.5 via inside.sh check, OSMesa, no policy, no GPU):
  python shimcheck.py run <config_resolved.yaml> <out.json> <num envs>
  Builds RLinf's LiberoEnv from the resolved env.eval section exactly as the evaluation
  will (Robot task filter, shim pool order), records the first 352 pool entries as
  (task, trial), does one eval reset (initshim restore, shim, 15 settling steps) and
  records every env's task, trial and joint positions after the reset.
compare (host, stdlib only):
  python3 -I shimcheck.py compare <N dir> <U dir> <replay.jsonl> <spatial_categories.csv> [--json OUT]
  Applies the pass rules written in README.md before the check ran; exit 0 only if all pass.
"""
import json
import re
import sys


def run(cfg_path, out_path, n):
    import numpy as np
    from omegaconf import OmegaConf
    from rlinf.envs.sim.libero.libero_env import LiberoEnv

    cfg = OmegaConf.load(cfg_path).env.eval
    env = LiberoEnv(cfg, num_envs=n, seed_offset=0, total_num_processes=1, worker_info=None)
    pool = np.asarray(env._eval_reset_pool)
    p_task, p_trial = env._get_task_and_trial_ids_from_reset_state_ids(pool[:352])
    env.is_start = True
    env.reset()
    raws = env.current_raw_obs
    out = {
        "num_envs": n, "pool_size": int(len(pool)),
        "pool_first_352": [[int(a), int(b)] for a, b in zip(p_task, p_trial)],
        "task_ids": [int(x) for x in env.task_ids], "trial_ids": [int(x) for x in env.trial_ids],
        "joint_pos": [[float(v) for v in np.asarray(r["robot0_joint_pos"]).ravel()] for r in raws],
        "eef_pos": [[float(v) for v in np.asarray(r["robot0_eef_pos"]).ravel()] for r in raws],
    }
    json.dump(out, open(out_path, "w"), indent=1)
    print(json.dumps({k: out[k] for k in ("num_envs", "pool_size", "task_ids", "trial_ids")}))
    try:
        env.env.close()
    except Exception as e:  # noqa: BLE001
        print(f"close: {e}")


SHIM = re.compile(r"\[t03 nullspace\] sync=(\d) robot=(\S+) gap_before=([\d.]+) gap_after=([\d.]+)")


def compare(n_dir, u_dir, replay, cats, json_out=None):
    import csv
    robot = sorted(int(r["task_id"]) for r in csv.DictReader(open(cats))
                   if r["category"] == "Robot Initial States")
    settle = {}
    for line in open(replay):
        r = json.loads(line)
        settle[r["task_id"]] = r["seqs"]["Z"]["dq_settle_rad"]
    d, logs = {}, {}
    for c, p in (("N", n_dir), ("U", u_dir)):
        d[c] = json.load(open(f"{p}/check.json"))
        logs[c] = open(f"{p}/check.log", errors="replace").read()
    res, ok = {}, True

    def rule(name, passed, detail):
        nonlocal ok
        res[name] = {"pass": bool(passed), "detail": detail}
        ok &= bool(passed)

    for c in ("N", "U"):
        pool = d[c]["pool_first_352"]
        first = pool[:350]
        rule(f"{c}: pool trial 0 of all 350 Robot tasks first",
             sorted(t for t, _ in first) == robot and all(k == 0 for _, k in first),
             {"pool_size": d[c]["pool_size"], "after_350": pool[350:]})
        rule(f"{c}: shim pool line and initshim restore line in log",
             "eval pool trial-major over 350 filtered tasks" in logs[c]
             and "[t03 lp initshim] plus: saved initial state restored after reset" in logs[c], "")
    lines = {c: [(int(a), b, float(g0), float(g1)) for a, b, g0, g1 in SHIM.findall(logs[c])]
             for c in ("N", "U")}
    n_envs = d["U"]["num_envs"]
    rule("U: every set_init_state synced (gap after 0, gap before > 0)",
         len(lines["U"]) >= n_envs and all(s == 1 and g1 == 0.0 and g0 > 0 for s, _, g0, g1 in lines["U"]),
         [x[1:] for x in lines["U"]])
    rule("N: no sync (gap after equals gap before, > 0)",
         len(lines["N"]) >= n_envs and all(s == 0 and g1 == g0 and g0 > 0 for s, _, g0, g1 in lines["N"]),
         [x[1:] for x in lines["N"]])
    rule("N and U reset the same (task, trial)",
         d["N"]["task_ids"] == d["U"]["task_ids"] and d["N"]["trial_ids"] == d["U"]["trial_ids"]
         and all(k == 0 for k in d["U"]["trial_ids"]), {"tasks": d["U"]["task_ids"]})
    per = []
    for i, t in enumerate(d["U"]["task_ids"]):
        dq = max(abs(a - b) for a, b in zip(d["N"]["joint_pos"][i], d["U"]["joint_pos"][i]))
        per.append({"task_id": t, "dq_after_reset_rad": round(dq, 4), "replay_dq_settle_rad": settle.get(t)})
    rule("N-U joint difference after the reset matches the CPU replay (within 0.005 rad)",
         all(p["replay_dq_settle_rad"] is not None and abs(p["dq_after_reset_rad"] - p["replay_dq_settle_rad"]) <= 0.005
             for p in per), per)
    report = {"pass": bool(ok), "rules": res}
    print(json.dumps(report, indent=1, ensure_ascii=False))
    if json_out:
        json.dump(report, open(json_out, "w"), indent=1, ensure_ascii=False)
    return 0 if ok else 1


if __name__ == "__main__":
    if sys.argv[1] == "run":
        run(sys.argv[2], sys.argv[3], int(sys.argv[4]))
    elif sys.argv[1] == "compare":
        a = sys.argv[2:]
        jo = a[a.index("--json") + 1] if "--json" in a else None
        sys.exit(compare(a[0], a[1], a[2], a[3], jo))
    else:
        sys.exit(f"unknown mode {sys.argv[1]}")
