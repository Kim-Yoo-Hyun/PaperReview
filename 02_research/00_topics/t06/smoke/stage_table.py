"""Stage 2 table: first unfinished stage of every main run episode, at the verdict distance and at the other distances (../README.md).

stage_table.py <features dir> <out.json>      in psi:sm120, no GPU; writes the judgement of all 360 episodes (F = 1)
"""
import collections, json, pathlib, statistics, sys
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from stages import STAGES, judge

GROUPS = {"two tables, Psi0": ("20261226-psi0-L{l}now{k}", 20), "two tables, pi0.5": ("20261227-pi05-table-L{l}-{k}", 20),
          "trash can, Psi0": ("20261227-psi0-trash-L{l}-{k}", 60), "trash can, pi0.5 (third party)": ("20261227-pi05-trash-L{l}-{k}", 60)}
F, out = pathlib.Path(sys.argv[1]), {}
for g, (pat, cm) in GROUPS.items():
    Z = {(l, k, e): np.load(F / pat.format(l=l, k=k) / f"ep{e:03d}.npz") for l in (0, 1, 2) for k in (1, 2, 3) for e in range(10)}
    st = STAGES["trash_can" if cm == 60 else "between_tables"]; tops = {}
    print(f"\n== {g}: {len(Z)} episodes")
    for f in (5 / 6, 1, 7 / 6, 8 / 6):
        J = {i: judge(z, f) for i, z in Z.items()}; bad = {i: j for i, j in J.items() if not j["success"]}
        n = collections.Counter(j["first_unfinished"] for j in bad.values()); top = [s for s in st if n[s] == max(n.values())]
        used = not (cm == 60 and f < 1); tops[f] = (top, used)
        print(f"{cm * f:5.1f} cm  success {len(J) - len(bad):2d}  failures {len(bad):2d}  " + "  ".join(f"{s} {n[s]}" for s in st)
              + f"  most: {'+'.join(top)}  success without a stage: {sum(j['success_without_stage'] is not None for j in J.values())}" + ("" if used else "  (table only)"))
        if f != 1: continue
        main = J
        for l in (0, 1, 2): print(f"        L{l}: success {sum(j['success'] for i, j in J.items() if i[0] == l)} of 30; failures", dict(collections.Counter(j["first_unfinished"] for i, j in bad.items() if i[0] == l)))
        for s in st: print(f"        {s}: {n[s]} failures in {len({(i[0], i[2]) for i, j in bad.items() if j['first_unfinished'] == s})} scenes")
        per = collections.Counter(sum(J[l, k, e]["success"] for k in (1, 2, 3)) for l in (0, 1, 2) for e in range(10))
        print("        scenes by successes of 3:", {k: per[k] for k in range(4)}, " robot down:", sum(j["robot_down_at"] is not None for j in J.values()), "(failures:", sum(j["robot_down_at"] is not None for j in bad.values()), ")")
        for name, S in (("success", [j for j in J.values() if j["success"]]), ("failure", list(bad.values()))):
            t = [min(v for v in j["hand_closed_at"].values() if v is not None) for j in S if any(v is not None for v in j["hand_closed_at"].values())]
            print(f"        first hand closed, {name}: {len(t)} of {len(S)} episodes, median {0.02 * statistics.median(t):.1f} s, quartiles {0.02 * np.percentile(t, 25):.1f} to {0.02 * np.percentile(t, 75):.1f} s")
        out.update({f"{pat.format(l=i[0], k=i[1])}/{i[2]}": j for i, j in J.items()})
    bad = [j for j in main.values() if not j["success"]]; top = tops[1][0]; share = sum(j["first_unfinished"] == top[0] for j in bad) / len(bad)
    moved = [f"{cm * f:.1f} cm" for f, (t, used) in tops.items() if used and (t != top or len(t) > 1)]
    print("verdict:", "left out (9 or fewer successes)" if len(main) - len(bad) <= 9 else f"stage not determined, changes at {moved}" if moved else
          f"{top[0]}: {share:.0%} of the failures" + (", goes to stage 3" if share >= .5 else ", no stage has half of the failures"))
pathlib.Path(sys.argv[2]).write_text(json.dumps(out, indent=0))
