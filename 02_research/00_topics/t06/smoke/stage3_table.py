"""Stage 3 of t06: does the stage "place" repeat on new scenes? Rules fixed before the runs (../README.md#3단계).

stage3_table.py <features dir> <selected.json> <out.json> <run> ...     in psi:sm120, no GPU
Verdict at 20 cm (box to basket, end of "carry"); recount at 16.7, 23.3 and 26.7 cm. A tie counts as a change of the most frequent stage.
  fewer than 20 failures                                                          not determined
  a stage has at least half of the failures at 20 cm and is alone in first place at all four distances:
      place -> place repeats        another stage -> place is no longer the target
  otherwise                                                                       not determined
95% interval of the share of place among the failures: bootstrap over scenes (60 scenes drawn with replacement, 20000 times, percentiles).
"""
import collections, json, pathlib, sys
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from stages import STAGES, judge
from place_end import end_state

F, SEL, OUT, runs = pathlib.Path(sys.argv[1]), json.load(open(sys.argv[2]))["use"], sys.argv[3], sys.argv[4:]
Z = {(r, int(z["scene"])): z for r in runs for z in (np.load(f) for f in sorted((F / r).glob("ep*.npz")))}
ST = STAGES["between_tables"]; per = collections.Counter(s for _, s in Z); full = len(Z) == 180 and sorted(per) == sorted(SEL) and set(per.values()) == {3}
print(f"episodes {len(Z)}, scenes {len(per)}" + ("" if full else "   *** NOT the planned 60 x 3: no verdict ***"))
top, J1 = {}, None
for f in (5 / 6, 1, 7 / 6, 8 / 6):
    J = {k: judge(z, f) for k, z in Z.items()}; n = collections.Counter(j["first_unfinished"] for j in J.values() if not j["success"]); fails = sum(n.values())
    top[f] = [s for s in ST if n[s] == max(n.values(), default=0)]
    print(f"{20 * f:5.1f} cm  success {len(J) - fails}  failures {fails}  " + "  ".join(f"{s} {n[s]}" for s in ST) + f"  most: {'+'.join(top[f])}  success without a stage: {sum(j['success_without_stage'] is not None for j in J.values())}")
    if f == 1: J1, N1 = J, n
fails = sum(N1.values()); A = np.array([[sum(not j["success"] for (r, s), j in J1.items() if s == c), sum(j["first_unfinished"] == "place" and not j["success"] for (r, s), j in J1.items() if s == c)] for c in sorted(per)])
g = np.random.default_rng(0); b = A[g.integers(0, len(A), (20000, len(A)))].sum(1); b = b[b[:, 0] > 0]; ci = np.percentile(b[:, 1] / b[:, 0], [2.5, 97.5]) if fails else [np.nan, np.nan]
lead = next((s for s in ST if fails and N1[s] >= fails / 2 and all(t == [s] for t in top.values())), None)
verdict = "no verdict" if not full else "not determined (fewer than 20 failures)" if fails < 20 else "not determined" if lead is None else "place repeats" if lead == "place" else f"place is no longer the target ({lead})"
print(f"place: {N1['place']} of {fails} failures, 95% interval over scenes {ci[0]:.0%} to {ci[1]:.0%}"); print("VERDICT:", verdict)
for s in ST: print(f"  {s}: {N1[s]} failures in {len({k[1] for k, j in J1.items() if j['first_unfinished'] == s and not j['success']})} scenes")
print("  scenes by successes of 3:", dict(sorted(collections.Counter(3 - int(a) for a in A[:, 0]).items())), " success by run:", {r.split("-", 1)[1]: sum(j["success"] for k, j in J1.items() if k[0] == r) for r in runs}, " robot down:", sum(j["robot_down_at"] is not None for j in J1.values()))
E = {k: end_state(Z[k]) for k, j in J1.items() if j["first_unfinished"] == "place" and not j["success"]}
print("  end of the place failures (does not decide):", dict(collections.Counter(e["end"] for e in E.values())), " stopped by the time limit:", sum(e["reached_limit"] for e in E.values()))
json.dump(dict(verdict=verdict, failures={s: N1[s] for s in ST}, interval=[float(x) for x in ci], episodes={f"{r}/{s}": dict(j, end=E.get((r, s))) for (r, s), j in J1.items()}), open(OUT, "w"), indent=0)
