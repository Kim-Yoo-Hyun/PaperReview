"""Did anything on the table move before the policy started? (added 2026-12-26 after looking at the first images of repeat 1,
before any success rate was computed)

object_start.py <runs dir> <out.json> <run> ...    in psi:sm120, no GPU
Reads the recorded MuJoCo state of every step. For each free object: horizontal move and tilt between the first recorded step
and the first policy step, and the step at which it first moved 0.5 cm or tilted 3 degrees (0.02 s per step).
"knocked over" = tilted more than 45 degrees when the policy starts.
"""
import json, pathlib, sys
import numpy as np

RUNS = pathlib.Path(sys.argv[1]); out = {}


def up(q):
    w, x, y, z = q / np.linalg.norm(q)
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


for r in sys.argv[3:]:
    n = 0
    for f in sorted((RUNS / "_traj" / r).glob("ep*.npz")):
        z = np.load(f, allow_pickle=False); q, p, J = z["qpos"], z["policy"], json.loads(str(z["joints"])); n += 1
        assert p.any(), f
        k = int(np.argmax(p)); adr = sorted(J.values()) + [q.shape[1]]
        for name, a in J.items():
            if a == 0 or adr[adr.index(a) + 1] - a != 7:    # the robot's own base is at 0
                continue
            u = up(q[0, a + 3:a + 7]).T @ np.array([0, 0, 1.0])
            tilt = np.array([np.degrees(np.arccos(np.clip((up(q[i, a + 3:a + 7]) @ u)[2], -1, 1))) for i in range(k + 1)])
            move = np.linalg.norm(q[:k + 1, a:a + 2] - q[0, a:a + 2], axis=1) * 100
            hit = np.nonzero((tilt > 3) | (move > 0.5))[0]
            if len(hit) and (move[-1] > 1.5 or tilt[-1] > 45):
                out[f"{r}/{int(f.stem[2:])}/{name.replace('_joint', '')}"] = dict(move_cm=round(float(move[-1]), 1), tilt_deg=round(float(tilt[-1]), 1), first_step=int(hit[0]), knocked_over=bool(tilt[-1] > 45))
    print(r, n, "episodes", {k[len(r) + 1:]: (v["move_cm"], v["tilt_deg"], v["first_step"]) for k, v in out.items() if k.startswith(r + "/")})
json.dump(out, open(sys.argv[2], "w"), indent=1)
