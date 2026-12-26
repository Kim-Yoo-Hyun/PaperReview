"""CPU only: stage 1 scores against table 1 of the SIMPLE paper (criterion 3 in ../README.md) and a check of the scenes.

summarize_scores.py <results_dir> <runs_dir> <out.json> [<contact_sheet.png>]
Success is taken from episodes.jsonl of sim_eval.py and compared with the success/failed suffix the authors' loop gives to the video.
Scene check: the first video frame of one scene must look the same in every run (a table material can fail to load); every
frame is compared with the pixel-wise median of the runs, and a mean absolute difference above 8 of 255 is flagged.
"""
import glob, json, os, sys
import numpy as np
import av

R, V, OUT = sys.argv[1:4]; T = "G1WholebodyLocomotionPickBetweenTablesTeleop-v0"
PAPER = dict(psi0=(7, 5, 6), act=(5, 5, 5), pi05=(3, 3, 3))
COND = dict(psi0=("psi0", ""), act=("act", ""), pi05=("pi05", ""), psi0_wall=("psi0", "wall"), psi0_clock=("psi0", "clock"))


def wilson(k, n, z=1.959964):
    p = k / n; c = (p + z * z / 2 / n) / (1 + z * z / n); h = z * np.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / (1 + z * z / n)
    return [round(float(c - h), 3), round(float(c + h), 3)]


out, frames = {}, {}
for c, (kind, suf) in COND.items():
    lv = []
    for l in range(3):
        d = [p for p in glob.glob(f"{R}/*-{kind}-L{l}{suf}") if os.path.exists(p + "/episodes.jsonl")]
        if not d: continue
        d = sorted(d)[-1]; run = os.path.basename(d); m = json.load(open(d + "/run_meta.json"))
        rows = [json.loads(x) for x in open(d + "/episodes.jsonl")]
        for e in rows:
            v = glob.glob(f"{V}/{run}/videos/*/*{T}/dr-level-{l}/episode_{e['episode']}/head_stereo_left_*.mp4")
            e["video_success"] = v[0].endswith("_success.mp4") if len(v) == 1 else None
            if v: frames[(l, e["episode"], c)] = next(av.open(v[0]).decode(video=0)).to_ndarray(format="rgb24").astype(np.int16)
        lv.append(dict(level=l, run=run, exit=m["exit_code"], n=len(rows), success=sum(e["success"] for e in rows), ok=[e["episode"] for e in rows if e["success"]],
                       label_mismatch=[e["episode"] for e in rows if e["video_success"] != e["success"]], steps=[e["steps"] for e in rows],
                       steps_per_s=round(float(np.median([e["steps_per_s"] for e in rows])), 1), control_dt=[min(e["control_dt_min"] for e in rows), max(e["control_dt_max"] for e in rows)],
                       minutes=round(m["gpu_hours"] * 60, 1), gpu_mib_peak=m["gpu_mib_peak"]))
    if not lv: continue
    k, n = sum(x["success"] for x in lv), sum(x["n"] for x in lv)
    out[c] = dict(levels=lv, success=k, n=n, wilson95=wilson(k, n), paper=PAPER[kind], difference=k - sum(PAPER[kind]))
    if c in PAPER: out[c]["pass"] = bool(n == 30 and abs(k - sum(PAPER[kind])) <= 8)
    print(f"{c:11s}", "/".join(str(x["success"]) for x in lv), f"= {k} of {n}", "paper", sum(PAPER[kind]), out[c].get("pass", ""), "exit", [x["exit"] for x in lv], "label mismatch", [x["label_mismatch"] for x in lv], "steps/s", [x["steps_per_s"] for x in lv], "min", [x["minutes"] for x in lv])
flag = []
for l, e in sorted({k[:2] for k in frames}):
    g = {c: f for (a, b, c), f in frames.items() if (a, b) == (l, e)}
    if len(g) < 3: continue
    med = np.median(np.stack(list(g.values())), 0)
    for c, f in g.items():
        d = float(np.abs(f - med).mean())
        if d > 8: flag.append(dict(level=l, episode=e, condition=c, difference=round(d, 1)))
print("scenes compared", len({k[:2] for k in frames}), "first frames", len(frames), "flagged", flag)
out["scene_check"] = dict(frames=len(frames), flagged=flag)
json.dump(out, open(OUT, "w"), indent=1)
if len(sys.argv) > 4:
    from PIL import Image
    cs = [c for c in COND if any(k[2] == c for k in frames)]; z = np.zeros((90, 160, 3), np.uint8)
    cell = lambda l, e, c: np.asarray(Image.fromarray(frames[(l, e, c)].astype(np.uint8)).resize((160, 90))) if (l, e, c) in frames else z
    Image.fromarray(np.concatenate([np.concatenate([np.concatenate([cell(l, e, c) for c in cs], 1) for e in range(10)], 0) for l in range(3)], 1)).save(sys.argv[4])
