"""CPU only: compare runs of sim_eval.py --demo.

compare_replays.py <runs_dir> <out.json> A=run[,run..] B=run[,run..] [C=run[,run..]]
Per demo: success, steps, same trajectory (SHA256 of the MuJoCo qpos of every step), first step that differs, largest object gap.
Images that the policy would get at each query, only where the MuJoCo state of both runs is identical up to that step.
"""
import json, sys
from pathlib import Path
import numpy as np

R = Path(sys.argv[1]); G = dict(a.split("=") for a in sys.argv[3:])
rows, traj, img = {}, {}, {}
for g, runs in G.items():
    rows[g], traj[g], img[g] = {}, {}, {}
    for r in runs.split(","):
        for l in (R / "_traj" / r / "episodes.jsonl").read_text().splitlines():
            e = json.loads(l); rows[g][e["episode"]] = e
            traj[g][e["episode"]] = R / "_traj" / r / f"ep{e['episode']:03d}.npz"
        for p in (R / "_images" / r).glob("*.npy"):
            ep, n = p.stem[2:].split("_"); img[g][(int(ep), int(n))] = p
A, B = list(G)[:2]
out = dict(groups=G, success={g: sum(e["success"] for e in rows[g].values()) for g in G}, n={g: len(rows[g]) for g in G}, demos={}, images={})
first = {}
for ep in sorted(set(rows[A]) & set(rows[B])):
    d = {g: {k: rows[g][ep][k] for k in ("success", "steps", "steps_per_s", "rendered_steps", "qpos_sha256")} for g in G if ep in rows[g]}
    for g in list(G)[1:]:
        if ep not in rows[g]: continue
        a, b = np.load(traj[A][ep]), np.load(traj[g][ep]); n = min(len(a["qpos"]), len(b["qpos"]))
        ne = np.flatnonzero((a["qpos"][:n] != b["qpos"][:n]).any(1))
        first[(g, ep)] = int(ne[0]) if len(ne) else n
        d[f"first_different_step_{A}{g}"] = int(ne[0]) if len(ne) else None
        d[f"max_qpos_gap_{A}{g}"] = float(np.abs(a["qpos"][:n] - b["qpos"][:n]).max())
        d["settle_steps"] = int((~a["policy"]).sum())
    out["demos"][ep] = d
out["split"] = [ep for ep, d in out["demos"].items() if d[A]["success"] != d[B]["success"]]


def images(g1, g2):
    r = []
    for k in sorted(set(img[g1]) & set(img[g2])):
        ep, n = k; fa = first.get((g1, ep), 10 ** 9) if g1 != A else 10 ** 9; fb = first.get((g2, ep), 10 ** 9) if g2 != A else 10 ** 9
        if out["demos"][ep]["settle_steps"] + n > min(fa, fb): continue
        x, y = np.load(img[g1][k]).astype(np.int16), np.load(img[g2][k]).astype(np.int16); e = np.abs(x - y)
        r.append(dict(ep=ep, n=n, mad=float(e.mean()), p99=float(np.percentile(e, 99)), psnr=float(10 * np.log10(255 ** 2 / max((e.astype(float) ** 2).mean(), 1e-9)))))
    if not r: return None
    m = [x["mad"] for x in r]
    return dict(n=len(r), mad_median=float(np.median(m)), mad_max=max(m), psnr_min=min(x["psnr"] for x in r), over_2=sum(x > 2 for x in m), worst=sorted(r, key=lambda x: -x["mad"])[:5])


gs = list(G)
for i in range(len(gs)):
    for j in range(i + 1, len(gs)):
        out["images"][gs[i] + gs[j]] = images(gs[i], gs[j])
Path(sys.argv[2]).write_text(json.dumps(out, indent=1))
print("success", out["success"], "of", out["n"], "split", out["split"])
print("identical trajectories", sum(d[A]["qpos_sha256"] == d[B]["qpos_sha256"] for d in out["demos"].values()), "of", len(out["demos"]))
for ep, d in out["demos"].items():
    print(ep, {g: (d[g]["success"], d[g]["steps"], d[g]["steps_per_s"]) for g in G if g in d}, "first diff", d.get(f"first_different_step_{A}{B}"), "gap", round(d[f"max_qpos_gap_{A}{B}"], 5))
print(json.dumps(out["images"], indent=0))
