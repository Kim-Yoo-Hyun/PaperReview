"""CPU check of shim/ before the GPU evaluations of ../README.md section 3.

run (inside t03-lp:0.1.5 via inside.sh check, OSMesa, no policy, no GPU):
  python shimcheck.py run <config_resolved.yaml> <out.json> <num envs>
  RLinf's LiberoEnv from the resolved env.eval section, as the evaluation builds it. Records the
  first 352 pool entries; then twice: one eval reset (15 settling steps) and 60 fixed actions
  (forward, small rotation, gripper open), with every env's joints after the reset and after
  the actions. The second round reuses the same env objects, so it tests that the step counter
  and the stale target start again at every reset.
compare (host, stdlib only):
  python3 -I shimcheck.py compare <results dir> <date> <spatial_categories.csv> [--json OUT]
  Applies the rules written in README.md section 3 before the check ran; exit 0 only if all pass.
"""
import json
import re
import sys

ROUNDS, ACTIONS, TOL = 2, 60, 0.005


def run(cfg_path, out_path, n):
    import numpy as np
    from omegaconf import OmegaConf
    from rlinf.envs.sim.libero.libero_env import LiberoEnv

    env = LiberoEnv(OmegaConf.load(cfg_path).env.eval, num_envs=n, seed_offset=0,
                    total_num_processes=1, worker_info=None)
    p_task, p_trial = env._get_task_and_trial_ids_from_reset_state_ids(np.asarray(env._eval_reset_pool)[:352])

    def joints():
        return [[float(v) for v in np.asarray(r["robot0_joint_pos"]).ravel()] for r in env.current_raw_obs]

    act = np.tile(np.array([0.3, 0, 0, 0, 0.05, 0, -1.0]), (n, 1))
    rounds = []
    for _ in range(ROUNDS):
        env.is_start = True
        env.reset()
        r = {"task_ids": [int(x) for x in env.task_ids], "trial_ids": [int(x) for x in env.trial_ids],
             "after_reset": joints()}
        for _ in range(ACTIONS):
            env.step(act, auto_reset=False)
        r["after_actions"] = joints()
        rounds.append(r)
    json.dump({"num_envs": n, "pool_first_352": [[int(a), int(b)] for a, b in zip(p_task, p_trial)],
               "rounds": rounds}, open(out_path, "w"), indent=1)
    try:
        env.env.close()
    except Exception as e:  # noqa: BLE001
        print(f"close: {e}")


NUM = r"([\d.]+)"
SWITCH = re.compile(rf"\[t03 phase\] switch cond=(\w) robot=\S+ settle_zero=(\d) moved={NUM} to_stale={NUM} to_restored={NUM} to_now={NUM}")
FIRST = re.compile(rf"\[t03 phase\] first cond=(\w) rot={NUM}")
PROBE = re.compile(rf"\[t03 phase\] probe cond=(\w) to_stale={NUM} to_restored={NUM} to_start={NUM}")
SYNC = re.compile(r"\[t03 nullspace\] sync=(\d) robot=\S+ gap_before=([\d.]+) gap_after=([\d.]+)")
# which target is in force while the policy acts, and whether the inner shim synced at the restore
TARGET = {"N": "stale", "S": "start", "U": "restored", "P": "stale"}
INNER = {"N": 0, "S": 0, "U": 1, "P": 1}


def log_faults(text, cond):
    """Lines that contradict the condition (used by the check and by judge.py on eval.log)."""
    sw = [(a, int(z), *map(float, r)) for a, z, *r in SWITCH.findall(text)]
    pr = [(a, *map(float, r)) for a, *r in PROBE.findall(text)]
    fi = [(a, float(x)) for a, x in FIRST.findall(text)]
    sy = [(int(s), float(b), float(a)) for s, b, a in SYNC.findall(text)]
    bad = []
    for a, z, moved, st, re_, now in sw:
        ok = {"N": st == 0 and moved > 0, "S": now == 0 and moved > 0,
              "U": re_ == 0 and moved < 0.01, "P": st == 0 and re_ > 0 and moved < 0.01}[cond]
        if a != cond or z != 1 or not ok:
            bad.append(["switch", a, z, moved, st, re_, now])
    for a, st, re_, start in pr:
        if a != cond or {"stale": st, "restored": re_, "start": start}[TARGET[cond]] != 0:
            bad.append(["probe", a, st, re_, start])
    for s, b, a in sy:
        if s != INNER[cond] or b <= 0 or (a != 0 if s else a != b):
            bad.append(["sync", s, b, a])
    counts = {"switch": len(sw), "probe": len(pr), "first": len(fi), "sync": len(sy),
              "first_rot_zero": sum(x == 0 for _, x in fi)}
    return bad, counts


def compare(root, date, cats, json_out=None):
    import csv
    robot = sorted(int(r["task_id"]) for r in csv.DictReader(open(cats)) if r["category"] == "Robot Initial States")
    d = {c: json.load(open(f"{root}/{date}-check-{c}/check.json")) for c in "NUSP"}
    log = {c: open(f"{root}/{date}-check-{c}/check.log", errors="replace").read() for c in "NUSP"}
    old = {c: json.load(open(f"{root}/../../results/20261221-check-{c}/check.json")) for c in "NU"}
    probe = {t["task_id"]: t for t in json.load(open(f"{root}/{date}-switch-probe/probe.json"))["tasks"]}
    res, ok = {}, True

    def rule(name, passed, detail):
        nonlocal ok
        res[name] = {"pass": bool(passed), "detail": detail}
        ok &= bool(passed)

    def gaps(a, b):
        return [round(max(abs(x - y) for x, y in zip(p, q)), 5) for p, q in zip(a, b)]

    n = d["N"]["num_envs"]
    for c in "NUSP":
        first = d[c]["pool_first_352"][:350]
        rule(f"{c}: 평가 순서 처음 350개가 Robot 과제 350개의 trial 0",
             sorted(t for t, _ in first) == robot and all(k == 0 for _, k in first), "")
        bad, cnt = log_faults(log[c], c)
        want = n * ROUNDS
        rule(f"{c}: 로그의 목표가 조건과 같고, 전환·확인 줄이 reset마다 하나",
             not bad and cnt["switch"] == cnt["probe"] == cnt["first"] == want and cnt["sync"] == want,
             {"counts": cnt, "bad": bad[:4]})
    rule("네 조건이 같은 (과제, trial)을 reset",
         all(d[c]["rounds"][k][f] == d["N"]["rounds"][k][f] for c in "USP" for k in range(ROUNDS)
             for f in ("task_ids", "trial_ids")), d["N"]["rounds"][0]["task_ids"])
    for k in range(ROUNDS):
        r = {c: d[c]["rounds"][k] for c in "NUSP"}
        for a, b in (("S", "N"), ("P", "U")):
            g = gaps(r[a]["after_reset"], r[b]["after_reset"])
            rule(f"{k + 1}회째: 안정화 뒤 관절이 {a} = {b} (0.005 rad 안)", max(g) <= TOL, g)
        for a, b in (("S", "N"), ("P", "U")):
            g = gaps(r[a]["after_actions"], r[b]["after_actions"])
            # 2026-12-23: replaces "min(g) > 0.005 rad", which had no basis (README.md section 3)
            want = [probe[t][f"{a}_{b}_rad"] for t in d["N"]["rounds"][k]["task_ids"]]
            rule(f"{k + 1}회째: 행동 60 step 뒤 {a} − {b}가 shim 없는 구현과 같고(0.0005 rad 안) 0보다 큼",
                 all(abs(x - y) <= 0.0005 and x > 0 for x, y in zip(g, want)), {"shim": g, "probe": [round(y, 5) for y in want]})
    rule("shim 없는 구현에서 N을 두 번 돌린 차이가 0", all(t["repeat_N_rad"] == 0 for t in probe.values()), {"tasks": len(probe)})
    for c in "NU":
        g = gaps(d[c]["rounds"][0]["after_reset"], old[c]["joint_pos"])
        rule(f"{c}: 안정화 뒤 관절이 2절 확인(20261221-check-{c})과 같음 (0.005 rad 안)",
             max(g) <= TOL and d[c]["rounds"][0]["task_ids"] == old[c]["task_ids"], g)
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
        sys.exit(compare(a[0], a[1], a[2], a[a.index("--json") + 1] if "--json" in a else None))
    else:
        sys.exit(f"unknown mode {sys.argv[1]}")
