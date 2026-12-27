"""Blind check of the stage judge: contact sheets of 20 episode videos without outcome or stage.

video_check.py make <results dir> <out dir> <run>:<scene> ...   sheets v01.jpg.. in shuffled order, key.json (not to be opened before labels.json is written)
video_check.py pick <results dir> <first key.json>              prints the 20 episodes of the second check (5 per task and model)
video_check.py one  <results dir> <out.jpg> <run>:<scene>       one sheet
In psi:sm120, no GPU. Frames come from the recorded head camera video (50 per second), evenly spaced over the episode;
the number is the policy step. Frames between two policy queries were drawn by MuJoCo, the others by Isaac Sim.
"""
import glob, json, pathlib, random, sys
import cv2
import numpy as np


def sheet(res, run, ep, cols=6, rows=6, w=426):
    f = glob.glob(f"{res}/{run}/videos/**/episode_{ep}/head_stereo_left_*.mp4", recursive=True); assert len(f) == 1, (run, ep, f)
    v = cv2.VideoCapture(f[0]); fr = []
    while True:
        ok, a = v.read()
        if not ok: break
        fr.append(cv2.resize(a, (w, w * 9 // 16)))
    tiles = []
    for i in np.linspace(0, len(fr) - 1, cols * rows).round().astype(int):
        a = fr[i].copy(); cv2.rectangle(a, (0, 0), (62, 20), (0, 0, 0), -1); cv2.putText(a, str(i), (3, 16), 0, 0.55, (0, 255, 255), 2); tiles.append(a)
    return np.concatenate([np.concatenate(tiles[k:k + cols], 1) for k in range(0, cols * rows, cols)], 0)


res, out, items = sys.argv[2], pathlib.Path(sys.argv[3]), [a.rsplit(":", 1) for a in sys.argv[4:]]
if sys.argv[1] == "pick":
    seen, g, names = set(json.loads(out.read_text()).values()), random.Random(2), ("psi0-L{l}now{k}", "pi05-table-L{l}-{k}", "psi0-trash-L{l}-{k}", "pi05-trash-L{l}-{k}")
    for n in names:                      # 90 episodes each, in the order repeat, level, scene
        runs = [glob.glob(f"{res}/2026????-{n.format(l=l, k=k)}") for k in (1, 2, 3) for l in (0, 1, 2)]; assert all(len(r) == 1 for r in runs), (n, runs)
        eps = [f"{pathlib.Path(r[0]).name}/{e}" for r in runs for e in range(10)]
        print(*(e.replace("/", ":") for e in g.sample([e for e in eps if e not in seen], 5)))
elif sys.argv[1] == "one":
    cv2.imwrite(str(out), sheet(res, items[0][0], int(items[0][1])))
else:
    random.Random(1).shuffle(items)
    for k, (r, e) in enumerate(items, 1):
        cv2.imwrite(str(out / f"v{k:02d}.jpg"), sheet(res, r, int(e)))
    (out / "key.json").write_text(json.dumps({f"v{k:02d}": f"{r}/{e}" for k, (r, e) in enumerate(items, 1)}, indent=1))
    print("sheets", len(items))
