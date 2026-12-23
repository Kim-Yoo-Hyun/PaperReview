"""Residual vectors of HuRo's retargeting on EgoDex at the grasp. usage: measure.py <data_dir> <plan.json> <out_dir> <part i/n> [--need 4]"""
import json, os, sys, time
from pathlib import Path
import h5py
import jaxls
import numpy as np
from pipeline.stage8_robot_retarget import (ActionCalculator, check_camera_drift, check_wrong_hand_outlier)
from common.robot_config import load_robot_config

F = ["IndexFinger", "MiddleFinger", "RingFinger", "LittleFinger"]
P4 = ["Knuckle", "IntermediateBase", "IntermediateTip", "Tip"]
NAMES = lambda s: [f"{s}Hand"] + [f"{s}Thumb{p}" for p in P4] + [f"{s}{f}{p}" for f in F for p in P4]
YUP_TO_ZUP = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], float)
HALF, HOLD, MIN_RANGE_MM, MIN_CONF = 60, 10, 25.0, 0.5
TASKS, LINEAR_SOLVER = 30, os.environ.get("LINEAR_SOLVER", "cholmod")
_solve = jaxls.AnalyzedLeastSquaresProblem.solve
jaxls.AnalyzedLeastSquaresProblem.solve = lambda self, *a, **k: _solve(self, *a, linear_solver=LINEAR_SOLVER, **k)


def load(path):
    with h5py.File(path) as h:
        cam = YUP_TO_ZUP @ h["transforms/camera"][()].astype(float)
        kp, ok = {}, {}
        for s in ("left", "right"):
            w = np.stack([h[f"transforms/{n}"][()][:, :3, 3] for n in NAMES(s)], 1).astype(float)
            kp[s] = w @ YUP_TO_ZUP[:3, :3].T
            ok[s] = (h[f"confidences/{s}Hand"][()] >= MIN_CONF) if "confidences" in h else np.ones(len(cam), bool)
    return cam, kp, ok


def grasp_frame(right, ok):
    d = np.linalg.norm(right[:, 4] - right[:, 8], axis=1) * 1e3
    lo, hi = np.percentile(d, [5, 95])
    if hi - lo < MIN_RANGE_MM: return None
    opened = False
    for t in range(len(d) - HOLD):
        if d[t] > lo + 0.6 * (hi - lo): opened = True
        if opened and (d[t:t + HOLD + 1] < lo + 0.25 * (hi - lo)).all() and ok[max(0, t - HOLD):t + HOLD].all(): return t
    return None


def main():
    data, plan, out = Path(sys.argv[1]), json.load(open(sys.argv[2])), Path(sys.argv[3])
    i, n = map(int, sys.argv[4].split("/")); need = int(sys.argv[6]) if len(sys.argv) > 6 else 4
    out.mkdir(parents=True, exist_ok=True)
    cfg = load_robot_config("allex"); calc = ActionCalculator(cfg, cfg.state_slices, pad_lens=(2 * HALF,))
    for task in plan["tasks"][:TASKS][i - 1::n]:
        if (out / f"{task}.npz").exists(): continue
        rows, log = [], []
        for f in sorted(data.glob(f"{task}__*.hdf5"), key=lambda p: int(p.name.split("__")[1])):
            if len(rows) == need: break
            cam, kp, ok = load(f); g = grasp_frame(kp["right"], ok["right"])
            if g is None: log.append([f.name, "no_grasp"]); continue
            a, b = max(0, g - HALF), min(len(cam), g + HALF); cam, g = cam[a:b], g - a
            L, R, okl, okr = kp["left"][a:b], kp["right"][a:b], ok["left"][a:b], ok["right"][a:b]
            inv = np.linalg.inv(cam); cf = lambda w: np.einsum("tij,tnj->tni", inv[:, :3, :3], w) + inv[:, None, :3, 3]
            Lc, Rc, valid = cf(L), cf(R), np.ones(len(cam), bool)
            if check_camera_drift(cam, valid)[0]: log.append([f.name, "camera_drift"]); continue
            t0 = time.time(); r = calc.process_segment(Lc, Rc, okl, okr, cam, valid)
            if check_wrong_hand_outlier(Lc, Rc, okl, okr, cam, valid, r["optimized_offset_4dof"])[0]:
                log.append([f.name, "wrong_hand"]); continue
            from pipeline.retargeting.retargeter import offset_4dof_to_se3
            import jax.numpy as jnp
            T = np.array(offset_4dof_to_se3(jnp.array(r["optimized_offset_4dof"])).as_matrix())
            human = R @ T[:3, :3].T + T[:3, 3]
            fk = calc.retargeter.compute_fk_positions_for_diagnostics(r["state_qpos"])
            rows.append(dict(file=f.name, g=g, human=human, tips=fk["global_pos"][:, 5:], palm=fk["palm_pos"][:, 1],
                             err=r["err_tip_mm_right"], cam_mm=r["err_cam_pos_mm"], hand_z_cam=Rc[g, 0, 2]))
            log.append([f.name, "used", round(time.time() - t0, 1), len(cam)])
        print(task, json.dumps(log), flush=True)
        np.savez(out / f"{task}.npz", rows=np.array(rows, dtype=object), log=np.array(json.dumps(log)))


if __name__ == "__main__":
    main()
