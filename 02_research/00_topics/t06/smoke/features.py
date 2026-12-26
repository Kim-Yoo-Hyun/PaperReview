"""From recorded states (qpos, 50 Hz) to pelvis, hands, objects and contacts, with the scene's own MuJoCo model (export_models.py).

features.py <out dir> <scene set> <run> ...    in simple:20261027 through "uv run"; no network, no renderer
<scene set>: <task>/<demo|dr-level-N>. Reads /runs/_traj/<run>/epNNN.npz, writes <out dir>/<run>/epNNN.npz (policy steps only).
Contacts are those of the pose at the end of each control step. The authors' success condition is recomputed from them
and compared with the flag recorded in the run ("done"); the largest difference in steps is printed.
Hand = finger links and the wrist_yaw link that carries the palm; "finger" = the links the authors' check calls hand.
"""
import json, pathlib, re, sys
import mujoco
import numpy as np

OUT, SET, M = pathlib.Path(sys.argv[1]), sys.argv[2], pathlib.Path("/runs/_models")
FLEX = [f"{s}_hand_{f}_{k}_joint" for f in ("middle", "index") for k in (0, 1) for s in ("left", "right")]


def yaw(q):
    return np.degrees(np.arctan2(2 * (q[0] * q[3] + q[1] * q[2]), 1 - 2 * (q[2] ** 2 + q[3] ** 2)))


def features(m, info, q):
    d = mujoco.MjData(m); nm = [m.body(b).name for b in range(m.nbody)]; trash = "articulate_base" in nm
    parent = m.body_parentid
    def under(b, root):
        while b:
            if b == root: return True
            b = parent[b]
        return False
    fing = {s: {b for b, n in enumerate(nm) if n.startswith(f"{s}_hand")} for s in ("left", "right")}
    hand = {s: fing[s] | {nm.index(f"{s}_wrist_yaw_link")} for s in fing}
    robot = {b for b in range(m.nbody) if under(b, nm.index("pelvis"))}
    palm = {s: [nm.index(f"{s}_hand_{k}_0_link") for k in ("thumb", "middle", "index")] for s in fing}
    tgt = nm.index(info["target"]); joint = {m.joint(j).name: m.jnt_qposadr[j] for j in range(m.njnt)}
    grp = dict(left=hand["left"], right=hand["right"], lf=fing["left"], rf=fing["right"], robot=robot, table={nm.index("table")}, world={0})
    if trash:
        base = nm.index("articulate_base"); parts = {b for b in range(m.nbody) if under(b, base)}
        lid = {b for b in parts if any(m.joint(j).name == "articulate_joint_0" for j in range(m.njnt) if m.jnt_bodyid[j] == b)}
        lid = {b for b in parts if any(under(b, l) for l in lid)}; objs = dict(lid=lid, can=parts - lid)
        lg = [g for g in range(m.ngeom) if m.geom_bodyid[g] in lid and (m.geom_contype[g] or m.geom_conaffinity[g])]
        hg = {s: [g for g in range(m.ngeom) if m.geom_bodyid[g] in hand[s] and (m.geom_contype[g] or m.geom_conaffinity[g])] for s in hand}
    else:
        con = nm.index(info["container"]); grp.update(table2={nm.index("table2")}, con={con}); objs = dict(obj={tgt})
    n = len(q); F = dict(pelvis=np.zeros((n, 3)), yaw=np.zeros(n), up=np.zeros(n), palm=np.zeros((n, 2, 3)), flex=np.zeros((n, 2)))
    for o in objs:
        for g in grp: F[f"c_{o}_{g}"] = np.zeros(n, bool)
    F.update(dict(lid=np.zeros(n), can=np.zeros((n, 3)), can_tilt=np.zeros(n), hand_lid=np.zeros((n, 2))) if trash else
             dict(obj=np.zeros((n, 3)), obj_tilt=np.zeros(n), con=np.zeros((n, 3)), authors=np.zeros(n, bool)))
    up0 = None; ft = np.zeros(6)
    for i in range(n):
        d.qpos[:] = q[i]; mujoco.mj_fwdPosition(m, d)
        F["pelvis"][i] = q[i, :3]; F["yaw"][i] = yaw(q[i, 3:7]); F["up"][i] = d.xmat[1].reshape(3, 3)[2, 2]
        for k, s in enumerate(("left", "right")):
            F["palm"][i, k] = d.xpos[palm[s]].mean(0)
            F["flex"][i, k] = np.mean([abs(q[i, joint[j]]) / np.abs(m.jnt_range[m.joint(j).id]).max() for j in FLEX if j.startswith(s)])
        own = d.xmat[base if trash else tgt].reshape(3, 3)
        if up0 is None: up0 = own.T @ np.array([0, 0, 1.0])
        tilt = np.degrees(np.arccos(np.clip((own @ up0)[2], -1, 1)))
        order = False
        for c in range(d.ncon):
            b1, b2 = m.geom_bodyid[d.contact.geom1[c]], m.geom_bodyid[d.contact.geom2[c]]
            for o, bs in objs.items():
                for x, y in ((b1, b2), (b2, b1)):
                    if x in bs:
                        for g, gs in grp.items():
                            if y in gs: F[f"c_{o}_{g}"][i] = True
            if not trash and b1 == tgt and b2 == con: order = True      # the authors' "and/or" skips the 12 cm check in this order
        if trash:
            F["lid"][i] = q[i, joint["articulate_joint_0"]]; F["can"][i] = d.xpos[base]; F["can_tilt"][i] = tilt
            for k, s in enumerate(("left", "right")):
                F["hand_lid"][i, k] = min(mujoco.mj_geomDistance(m, d, a, b, 0.5, ft) for a in hg[s] for b in lg)
        else:
            F["obj"][i] = d.xpos[tgt]; F["con"][i] = d.xpos[con]; F["obj_tilt"][i] = tilt
            near = np.all(np.abs(d.xpos[con][:2] - d.xpos[tgt][:2]) <= 0.12)
            F["authors"][i] = F["c_obj_con"][i] and (near or order) and not (F["c_obj_lf"][i] or F["c_obj_rf"][i])
    if trash: F["authors"] = F["lid"] > 0.5
    return F


def authors_done(ok, need):                                         # env.step evaluates the reward twice
    run = 0
    for i, v in enumerate(ok):
        run = run + 1 if v else 0
        if run >= need: return i
    return None


if __name__ == "__main__":
    for r in sys.argv[3:]:
        (OUT / r).mkdir(parents=True, exist_ok=True); off, bad, n = [], [], 0
        for f in sorted(pathlib.Path(f"/runs/_traj/{r}").glob("ep*.npz")):
            n += 1; e = int(f.stem[2:]); z = np.load(f, allow_pickle=False); p = z["policy"]; k = int(np.argmax(p))
            idx = int(z["scene"]) if "scene" in z else e
            info = json.loads((M / SET / f"ep{idx:03d}.json").read_text()); m = mujoco.MjModel.from_binary_path(str(M / SET / f"ep{idx:03d}.mjb"))
            q = z["qpos"][k:]; done = z["done"][k:]
            assert m.nq == q.shape[1] and {m.joint(j).name: int(m.jnt_qposadr[j]) for j in range(m.njnt)} == json.loads(str(z["joints"])), f
            F = features(m, info, q); trash = "lid" in F
            a = authors_done(F["authors"], int(np.ceil(info["success_criteria"] / (0.06 if trash else 0.04) - 1e-9)))
            b = int(np.argmax(done)) if done.any() else None
            if (a is None) != (b is None): bad.append((e, a, b))
            elif a is not None: off.append(a - b)
            np.savez_compressed(OUT / r / f"ep{e:03d}.npz", scene=idx, done_step=-1 if b is None else b, **F)
        print(r, "episodes", n, "successes", len(off), "success step differs by at most", max(map(abs, off), default=None), "steps; outcome differs:", bad, flush=True)
