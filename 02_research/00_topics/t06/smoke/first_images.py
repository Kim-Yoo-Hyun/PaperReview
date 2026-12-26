"""Are the tables and objects all there in the first image the policy gets?

first_images.py <runs dir> <official dir> <out dir> <run> ...    in psi:sm120, no GPU
Compares every first image with a reference of the same scene and draws contact sheets to look at.
  demo runs     the first frame of the official demo video. Flag: mean absolute difference > 25 of 255
                (stage 1: 5 to 15 for complete scenes; the glass table of demo 9 gave 42 when visible, 36 when missing).
                The number only points to images to look at; every image is looked at.
  policy runs   the pixelwise median over all given runs with the same level and start position. Flag: > 10.
"""
import collections, glob, json, pathlib, re, sys
import cv2, numpy as np

RUNS, OFF, OUT = map(pathlib.Path, sys.argv[1:4]); IM = collections.OrderedDict(); G = collections.defaultdict(list)
for r in sys.argv[4:]:
    for f in sorted((RUNS / "_traj" / r).glob("first_ep*.npy")):
        a = np.load(f); a = a[0] if a.ndim == 4 else a
        IM[(r, int(f.stem[-3:]))] = a
key = lambda r: re.sub(r"[123]$", "", r.split("-", 1)[1])
for (r, e), a in IM.items():
    G[(key(r), e)].append(a)
rep = {}
for r in sys.argv[4:]:
    eps = [e for q, e in IM if q == r]; tiles = []
    for e in eps:
        a = IM[(r, e)]
        if "-demo-" in r:
            t = json.load(open(glob.glob(f"/smoke/results/{r}/run_meta.json")[0]))["config"]["task"]
            _, f = cv2.VideoCapture(glob.glob(f"{OFF}/demos/2026-11-12/{t}/videos/**/episode_{e:06d}.mp4", recursive=True)[0]).read()
            ref, lim = f[:, :, ::-1], 25
        else:
            ref, lim = np.median(np.stack(G[(key(r), e)]), 0), 10
        d = float(np.abs(a.astype(float) - ref).mean()); rep[f"{r}/{e}"] = dict(diff=round(d, 2), flag=d > lim)
        s = cv2.resize(a[:, :, ::-1].copy(), (384, 216)); cv2.putText(s, f"{e}  {d:.1f}", (6, 20), 0, 0.6, (0, 0, 255) if d > lim else (0, 255, 0), 2); tiles.append(s)
    while len(tiles) % 5:
        tiles.append(np.zeros((216, 384, 3), np.uint8))
    if tiles:
        cv2.imwrite(str(OUT / f"{r}.jpg"), np.concatenate([np.concatenate(tiles[i:i + 5], 1) for i in range(0, len(tiles), 5)], 0))
    v = [rep[f"{r}/{e}"]["diff"] for e in eps]
    print(r, len(eps), "images, difference", (min(v), max(v)) if v else None, "flagged", [e for e in eps if rep[f"{r}/{e}"]["flag"]])
json.dump(rep, open(OUT / "first_images.json", "w"), indent=1)
