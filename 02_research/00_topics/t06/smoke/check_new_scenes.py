"""Which new scenes are complete before the policy starts? (stage 3 of t06)

check_new_scenes.py settle <runs dir> <run> <features models dir> <out.json> <out dir>    states of every object, and sheets of the first images to look at
check_new_scenes.py select <check.json> <looked.json> <out.json>                          first 60 scenes that pass; looked.json = {"not visible": [..], "note": ..}
In psi:sm120, no GPU. A scene is replaced if, when the policy would get its first image, any object (box, basket, four others) is tilted more than
45 degrees from its first recorded pose, or is 10 cm lower, or if the box or the first table is not visible in the first image (by eye).
"""
import json, pathlib, sys
import numpy as np


def up(q):
    w, x, y, z = q / np.linalg.norm(q)
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


def objects(q, J):                    # recorded states up to the start of the policy -> move (cm), tilt (degrees), drop (cm) of every free object
    adr = sorted(J.values()) + [q.shape[1]]; out = {}
    for n, a in J.items():
        if a and adr[adr.index(a) + 1] - a == 7:
            u = up(q[0, a + 3:a + 7]).T @ np.array([0, 0, 1.0])
            tilt = float(np.degrees(np.arccos(np.clip((up(q[-1, a + 3:a + 7]) @ u)[2], -1, 1))))
            out[n.replace("_joint", "")] = dict(move_cm=round(100 * float(np.linalg.norm(q[-1, a:a + 2] - q[0, a:a + 2])), 2), tilt_deg=round(tilt, 1), drop_cm=round(100 * float(q[0, a + 2] - q[-1, a + 2]), 2))
    return out


def bad(o):
    return [n for n, v in o.items() if v["tilt_deg"] > 45 or v["drop_cm"] > 10]


if __name__ == "__main__" and sys.argv[1] == "settle":
    import cv2
    R, run, out, d = pathlib.Path(sys.argv[2]), sys.argv[3], sys.argv[5], pathlib.Path(sys.argv[6]); rep, tiles = {}, []
    for f in sorted((R / "_traj" / run).glob("ep*.npz")):
        z = np.load(f, allow_pickle=False); s = int(z["scene"]); o = objects(z["qpos"], json.loads(str(z["joints"])))
        rep[s] = dict(settle_steps=len(z["policy"]), robot_xy=[round(float(v), 4) for v in z["qpos"][-1, :2]], objects=o, knocked_over=bad(o))
        a = np.load(f.with_name(f.name.replace("ep", "first_ep").replace(".npz", ".npy"))); a = a[0] if a.ndim == 4 else a
        t = cv2.resize(a[:, :, ::-1].copy(), (480, 270)); cv2.putText(t, str(s), (6, 24), 0, 0.8, (0, 0, 255) if rep[s]["knocked_over"] else (0, 255, 0), 2); tiles.append(t)
    for n in range(0, len(tiles), 20):
        t = tiles[n:n + 20]; t += [np.zeros_like(t[0])] * (-len(t) % 4)
        cv2.imwrite(str(d / f"first_{n:02d}.jpg"), np.concatenate([np.concatenate(t[i:i + 4], 1) for i in range(0, len(t), 4)], 0))
    pathlib.Path(out).write_text(json.dumps(rep, indent=0))
    m = lambda k: max(v[k] for r in rep.values() for v in r["objects"].values())
    print("scenes", len(rep), "settle steps", sorted({r["settle_steps"] for r in rep.values()}), "largest move / tilt / drop of any object", m("move_cm"), m("tilt_deg"), m("drop_cm"))
    print("knocked over or fallen:", {s: {n: r["objects"][n] for n in r["knocked_over"]} for s, r in rep.items() if r["knocked_over"]})
elif __name__ == "__main__":
    rep, look = json.load(open(sys.argv[2])), json.load(open(sys.argv[3])); hidden = {int(s) for s in look["not visible"]}
    fail = {int(s): r["knocked_over"] + ["not visible"] * (int(s) in hidden) for s, r in rep.items() if r["knocked_over"] or int(s) in hidden}
    use = [int(s) for s in sorted(rep, key=int) if int(s) not in fail][:60]; assert len(use) == 60
    changed = {s: w for s, w in fail.items() if s < use[-1]}
    json.dump(dict(use=use, replaced=changed, failed_among_all=fail, spare=[int(s) for s in rep if int(s) > use[-1] and int(s) not in fail]), open(sys.argv[4], "w"), indent=1)
    print("replaced", len(changed), changed, "| last scene used", use[-1])
