"""Does the robot's start position change Psi0's success? 30 scenes x 2 start positions x 3 repeats.

summarize_start.py <results dir> <out.json>    standard library only
Added 2026-12-26 after the runs, before any success rate was computed: the same estimate without the scenes in which
object_start.json says the box was knocked over before the policy started ("without_knocked_over"; does not decide).
Runs: results/*-psi0-L{0,1,2}{now,apr}{1,2,3}. Fixed before the runs (../README.md):
  d(scene) = success rate at the April position - success rate at the current position
  estimate = mean of d over the 30 scenes; L0 scene i and L1 scene i have the same object placement and form one cluster (20 clusters)
  95% interval: cluster-robust standard error (CR1) with t(19); a cluster bootstrap is reported next to it but does not decide
"""
import glob, json, math, random, re, sys

R, T19 = sys.argv[1], 2.0930
T = {15: 2.1314, 16: 2.1199, 17: 2.1098, 18: 2.1009, 19: T19}
S, bad, meta = {}, [], []
starts = json.load(open(__file__.rsplit("/", 1)[0] + "/starts_april.json"))
for p in sorted(glob.glob(f"{R}/*-psi0-L[012]*[123]")):
    m = re.search(r"-psi0-L([012])(now|apr)([123])$", p)
    if not m:
        continue
    l, c, k = int(m[1]), m[2], int(m[3]); lv = f"dr-level-{l}"
    meta.append(json.load(open(p + "/run_meta.json")))
    own = {int(a): b == "True" for a, b in re.findall(r"episode_(\d+): (True|False)", open(p + "/out/eval_stats.txt").read())}
    for line in open(p + "/episodes.jsonl"):
        e = json.loads(line); i = e["episode"]; S[(l, i, c, k)] = e["success"]
        if own.get(i) != e["success"]:
            bad.append(f"{p}: episode {i} differs from the authors' flag")
        st = starts[lv][str(i)]; w = st["scene_position"] if c == "now" else st["position"]; h = e["robot_xy_yaw_at_policy_start"]
        if math.dist(w[:2], h[:2]) > 0.005:
            bad.append(f"{p}: episode {i} started {100 * math.dist(w[:2], h[:2]):.2f} cm from the planned position")
assert len(S) == 180, len(S)
rate = lambda l, i, c: sum(S[(l, i, c, k)] for k in (1, 2, 3)) / 3
d = {(l, i): rate(l, i, "apr") - rate(l, i, "now") for l in range(3) for i in range(10)}
cl = [[d[(0, i)], d[(1, i)]] for i in range(10)] + [[d[(2, i)]] for i in range(10)]


def fit(c):
    x = [v for g in c for v in g]; m = sum(x) / len(x); G = len(c)
    return m, math.sqrt(G / (G - 1) * sum(sum(v - m for v in g) ** 2 for g in c)) / len(x)


m, se = fit(cl); ci = [m - T19 * se, m + T19 * se]
obj = json.load(open(sys.argv[2].rsplit("/", 1)[0] + "/object_start.json"))
kn = sorted({(int(a), int(b)) for a, b in (re.match(r".*-psi0-L([012])(?:now|apr)[123]/(\d+)/", k).groups() for k, v in obj.items() if v["knocked_over"] and "-psi0-" in k)})
c2 = [g for g in ([d[k] for k in ks if k not in kn] for ks in [[(0, i), (1, i)] for i in range(10)] + [[(2, i)] for i in range(10)]) if g]
m2, se2 = fit(c2); t2 = T[len(c2) - 1]; keep = [(l, i) for l in range(3) for i in range(10) if (l, i) not in kn]
rnd = random.Random(0); b = sorted(fit([rnd.choice(cl) for _ in cl])[0] for _ in range(20000))
out = dict(successes={c: {f"L{l}": sum(S[(l, i, c, k)] for i in range(10) for k in (1, 2, 3)) for l in range(3)} for c in ("now", "apr")},
           by_repeat={c: [sum(S[(l, i, c, k)] for l in range(3) for i in range(10)) for k in (1, 2, 3)] for c in ("now", "apr")},
           per_scene={f"L{l}-{i}": dict(now=[int(S[(l, i, "now", k)]) for k in (1, 2, 3)], apr=[int(S[(l, i, "apr", k)]) for k in (1, 2, 3)]) for l in range(3) for i in range(10)},
           scenes_not_unanimous={c: sum(0 < rate(l, i, c) < 1 for l in range(3) for i in range(10)) for c in ("now", "apr")},
           mean_difference=round(m, 4), se=round(se, 4), ci95=[round(v, 4) for v in ci], bootstrap95=[round(b[500], 4), round(b[19499], 4)],
           without_knocked_over=dict(scenes_left_out=[f"L{l}-{i}" for l, i in kn], scenes=len(keep), clusters=len(c2), mean_difference=round(m2, 4), ci95=[round(m2 - t2 * se2, 4), round(m2 + t2 * se2, 4)],
                                     successes={c: sum(S[(l, i, c, k)] for l, i in keep for k in (1, 2, 3)) for c in ("now", "apr")},
                                     left_out_successes={c: sum(S[(l, i, c, k)] for l, i in kn for k in (1, 2, 3)) for c in ("now", "apr")}),
           verdict="effect" if ci[0] > 0 or ci[1] < 0 else "not visible with this many runs", problems=bad,
           commits=sorted({x["commit"][:8] for x in meta}), cards=sorted({x["card_sha256"] for x in meta}), seeds=sorted({x["config"]["server_seed"] for x in meta}),
           exit_codes=sorted({x["exit_code"] for x in meta}), gpu_hours=round(sum(x["gpu_hours"] for x in meta), 2))
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "per_scene"}, indent=1))
