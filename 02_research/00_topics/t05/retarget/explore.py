"""Post-hoc checks, not part of the verdict: independent split, thumb-index opening, camera-frame direction. usage: explore.py <raw_dir> <egodex_dir>"""
import itertools, sys
from pathlib import Path
import numpy as np
from measure import load, grasp_frame

T = {p.stem: list(np.load(p, allow_pickle=True)["rows"]) for p in sorted(Path(sys.argv[1]).glob("*.npz"))}
data = Path(sys.argv[2])


def scene(x): h, t = x["human"][x["g"]], x["tips"][x["g"]]; return ((t[0] + t[1]) / 2 - (h[4] + h[8]) / 2) * 1e3
def axes(h):
    a = h[9] - h[0]; a = a / np.linalg.norm(a); b = h[5] - h[17]; b = b - (b @ a) * a; b = b / np.linalg.norm(b)
    return np.stack([a, b, np.cross(a, b)])
def hand(x): return axes(x["human"][x["g"]]) @ scene(x)
def camera(x):                                # OpenCV axes (right, down, depth); base->camera rotation from the 21 right-hand points
    cam, kp, ok = load(data / x["file"]); g = grasp_frame(kp["right"], ok["right"])
    c = (kp["right"][g] - cam[g, :3, 3]) @ cam[g, :3, :3]; b = x["human"][x["g"]]
    U, s, Vt = np.linalg.svd((b - b.mean(0)).T @ (c - c.mean(0))); D = np.diag([1, 1, np.sign(np.linalg.det(Vt.T @ U.T))]); R = Vt.T @ D @ U.T
    assert np.abs((b - b.mean(0)) @ R.T - (c - c.mean(0))).max() < 1e-3; return R @ scene(x)


def report(name, E):                          # E: list of (n_i, 3); pair products are unbiased also for unequal n_i
    same = np.mean([np.mean([a @ b for a, b in itertools.permutations(r, 2)]) for r in E if len(r) > 1])
    diff = np.mean([np.mean(np.asarray(r) @ np.asarray(s).T) for r, s in itertools.permutations(E, 2)])
    tot = np.mean([np.mean((np.asarray(r) ** 2).sum(1)) for r in E]); A = np.concatenate(E); m = A.mean(0)
    print(f"{name}: const {diff/tot:.3f} task {(same-diff)/tot:.3f} demo {1-same/tot:.3f} | mean {m.round(1)} (size {np.linalg.norm(m):.1f}) sd {A.std(0, ddof=1).round(1)} "
          f"median size {np.median(np.linalg.norm(A, axis=1)):.1f} rms {tot**.5:.1f} within-task rms {(tot-same)**.5:.1f} | within 60 deg of the mean {np.mean(A @ m / np.linalg.norm(A, axis=1) / np.linalg.norm(m) > .5):.2f}")
    return A


full = {t: r for t, r in T.items() if len(r) == 4}
for name, f in (("scene", scene), ("hand", hand), ("camera", camera)):
    A = report(f"{name}, {len(full)} tasks x 4", [np.array([f(x) for x in r]) for r in full.values()])
some = [r for r in T.values() if r]
for name, f in (("scene", scene), ("hand", hand)): report(f"{name}, all {len(some)} tasks, {sum(map(len, some))} episodes", [np.array([f(x) for x in r]) for r in some])
for sign in (26, -26): B = A + [0, 0, sign]; print(f"camera frame, adding a {sign:+d} mm depth bias: mean {B.mean(0).round(1)} size {np.linalg.norm(B.mean(0)):.1f}, median size {np.median(np.linalg.norm(B, axis=1)):.1f}")
X = [x for r in full.values() for x in r]; gap = lambda P, a, b: np.linalg.norm(P[:, a] - P[:, b], axis=1) * 1e3
h = np.array([gap(x["human"], 4, 8)[x["g"]] for x in X]); r = np.array([gap(x["tips"], 0, 1)[x["g"]] for x in X])
print(f"thumb-index opening at the grasp: human {np.median(h):.1f} robot {np.median(r):.1f} median difference {np.median(r-h):.1f} mm, p10-p90 {np.percentile(r-h, [10, 90]).round(1)}, robot wider by > 20 mm in {np.mean(r-h > 20):.2f}")
ev = [(x["tips"][:, :2].mean(1) - x["human"][:, [4, 8]].mean(1)) * 1e3 for x in X]
print(f"time-constant share of the residual within a segment {sum((v.mean(0)**2).sum() for v in ev)/sum((v**2).sum(1).mean() for v in ev):.2f}")
