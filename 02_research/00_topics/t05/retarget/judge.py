"""Split the grasp residual into constant / between-task / between-demo parts (README criteria). usage: judge.py <out_dir> [out.json]"""
import json, sys
from pathlib import Path
import numpy as np

rows, dropped, reasons = [], [], {}
for p in sorted(Path(sys.argv[1]).glob("*.npz")):
    z = np.load(p, allow_pickle=True); r = list(z["rows"])
    for e in json.loads(str(z["log"])): reasons[e[1]] = reasons.get(e[1], 0) + 1
    if len(r) == 4: rows += [(p.stem, k, x) for k, x in enumerate(r)]
    else: dropped.append([p.stem, len(r)])
tasks = sorted({t for t, _, _ in rows}); K, n = len(tasks), 4


def unit(v): return v / np.linalg.norm(v, axis=-1, keepdims=True)
def hand_axes(h):                              # (..., 21, 3) -> rows are axes: along the hand, across it, normal
    x = unit(h[..., 9, :] - h[..., 0, :]); a = h[..., 5, :] - h[..., 17, :]
    y = unit(a - (a * x).sum(-1, keepdims=True) * x); return np.stack([x, y, np.cross(x, y)], -2)

def vec(x, tips, frame, where):
    e = (x["tips"][:, tips].mean(1) - x["human"][:, [4 * (i + 1) for i in tips]].mean(1)) * 1e3
    if frame == "hand": e = np.einsum("tij,tj->ti", hand_axes(x["human"]), e)
    return e[x["g"]] if where == "grasp" else e.mean(0)

def split(E):                                  # E (K, n, 3): unbiased shares of E|e|^2
    k = len(E); gm = E.mean((0, 1)); tm = E.mean(1)
    msb = n * ((tm - gm) ** 2).sum() / (k - 1); msw = ((E - tm[:, None]) ** 2).sum() / (k * (n - 1))
    tot = (E ** 2).sum(-1).mean()
    return np.array([(gm @ gm) - msb / (k * n), (msb - msw) / n, msw]) / tot

rng = np.random.default_rng(0); boot = rng.integers(0, K, (5000, K)); res = {}
for name, tips in (("pinch", [0, 1]), ("five_tips", [0, 1, 2, 3, 4])):
    for where in ("grasp", "segment_mean"):
        for frame in ("scene", "hand"):
            E = np.array([vec(x, tips, frame, where) for _, _, x in rows]).reshape(K, n, 3)
            s = split(E); b = np.array([split(E[i]) for i in boot]); m = np.linalg.norm(E, axis=-1)
            res[f"{name}/{where}/{frame}"] = dict(
                S_const=s[0], S_task=s[1], S_ep=s[2], consistent=s[0] + s[1],
                consistent_ci95=np.percentile(b[:, 0] + b[:, 1], [2.5, 97.5]).tolist(), S_const_ci95=np.percentile(b[:, 0], [2.5, 97.5]).tolist(),
                mean_vec_mm=E.mean((0, 1)).tolist(), sd_axis_mm=E.reshape(-1, 3).std(0, ddof=1).tolist(),
                size_mm_median=float(np.median(m)), size_mm_p10_p90=np.percentile(m, [10, 90]).tolist(),
                rms_mm=float(np.sqrt((E ** 2).sum(-1).mean())), within_task_sd_axis_mm=float(np.sqrt(s[2] * (E ** 2).sum(-1).mean() / 3)))
err = np.concatenate([x["err"].ravel() for _, _, x in rows]); at = np.array([x["err"][x["g"]] for _, _, x in rows])
def wobble(x): v = (x["tips"][:, :2].mean(1) - x["human"][:, [4, 8]].mean(1)) * 1e3; return np.sqrt(((v - v.mean(0)) ** 2).sum(-1).mean())
wob = [wobble(x) for _, _, x in rows]
tipvec = {f: np.array([np.einsum("ij,j->i", hand_axes(x["human"][x["g"]]), (x["tips"][x["g"], i] - x["human"][x["g"], 4 * (i + 1)]) * 1e3) for _, _, x in rows]).mean(0).tolist()
          for i, f in enumerate(["thumb", "index", "middle", "ring", "little"])}
a, b = res["pinch/grasp/scene"], res["pinch/grasp/hand"]; best = "hand" if b["consistent"] >= a["consistent"] else "scene"
c = max(a["consistent"], b["consistent"]); med = float(np.median(err))
out = dict(tasks=K, episodes=len(rows), dropped=dropped, episode_log=reasons, tip_err_mm_median_all_frames=med, tip_err_mm_median_at_grasp=float(np.median(at)),
           reproduces_paper=bool(15 <= med <= 30), palm_err_mm_median=None, cam_err_mm_median=float(np.median(np.concatenate([x["cam_mm"] for _, _, x in rows]))),
           within_segment_wobble_mm_median=float(np.median(wob)), tip_mean_vec_hand_frame_mm=tipvec, frame=best, consistent=c,
           verdict="constant" if c >= .5 else "per-demo" if c <= .2 else "mixed", splits=res)
del out["palm_err_mm_median"]
if len(sys.argv) > 2: json.dump(out, open(sys.argv[2], "w"), indent=1)
R = lambda v: np.round(v, 2).tolist() if isinstance(v, (float, np.floating)) or (isinstance(v, list) and v and isinstance(v[0], float)) else v
for k, v in out.items():
    if k != "splits": print(k, {a: R(b) for a, b in v.items()} if isinstance(v, dict) else R(v))
for k, v in res.items(): print(k, {a: R(b) for a, b in v.items()})
