#!/usr/bin/env python3
"""BS-003 §7 stage A data: re-render LIBERO demos with a fingertip offset, no physics steps.

For every kept step the recorded MuJoCo state is set. Depending on the condition the arm is
moved by IK so that the grip site sits at p_t + δ(t)·u with the recorded orientation, the grasped
object is moved by δ·u, and observations are regenerated from the edited state. Actions get the
offset increment (offset.py). Conditions, from BS-003 §7:

  i    nothing changes; re-rendered by this same pipeline, so it controls for renderer drift
  ii   images from the recorded state; proprio and actions from the shifted arm
  iii  arm (rendered), proprio and actions shifted; all objects at their recorded poses
  iv   iii plus the grasped object shifted by δ·u for the whole episode

Condition iv sets states without physics, so the moved object can sink into another object or the
basket. For every kept step the deepest overlap of the moved object with the other objects (flag set,
BS-003 §7 B1: a demo above OVERLAP_FLAG_MM goes to the user before training) and with the fixtures
(table, floor; reported only) is measured in the shifted state and, for the same body pairs, in the
recorded state. --compare-flags checks that the IK-flagged demos are the ones of another render
(stage B1: the same 18 demos as iii).

Runs inside the t05 image (Dockerfile: LIBERO, robosuite 1.4.1, MuJoCo, h5py) through run.sh; see
README.md. Nothing here trains or evaluates a policy.

  python render.py --data-root /data/libero --out /derived/render --condition iii --delta-mm 30
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import sys
from pathlib import Path

import h5py
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from offset import first_close_step, kept_steps, offset_profile, shifted_actions, task_direction  # noqa: E402

CONDITIONS = ("i", "ii", "iii", "iv")
IK_TOL_POS = 1e-4   # m
IK_TOL_ROT = 1e-3   # rad
IK_FLAG_POS = 1e-3  # a step whose IK residual is above this is counted in the QA summary
IK_FLAG_ROT = 1e-2
OVERLAP_FLAG_MM = 1.0  # condition iv: moved object inside another object or the basket by more than this


class Scene:
    """The robosuite env behind a LIBERO OffScreenRenderEnv, with the handles this script needs."""

    def __init__(self, bddl: str, size: int, images: bool):
        import mujoco
        from libero.libero.envs import OffScreenRenderEnv
        from robosuite.utils.control_utils import orientation_error

        self._orientation_error = orientation_error
        self.wrapper = OffScreenRenderEnv(bddl_file_name=bddl, camera_heights=size, camera_widths=size,
                                          use_camera_obs=images)
        self.wrapper.seed(0)
        self.wrapper.reset()
        self.env = self.wrapper.env
        self.sim = self.env.sim
        model = self.sim.model
        robot = self.env.robots[0]
        self.qidx = np.asarray(robot._ref_joint_pos_indexes, dtype=int)
        self.vidx = np.asarray(robot._ref_joint_vel_indexes, dtype=int)
        jids = [model.joint_name2id(name) for name in robot.robot_joints]
        self.limited = np.asarray(model.jnt_limited[jids], dtype=bool)
        self.lo, self.hi = np.asarray(model.jnt_range[jids], dtype=float).T
        self.site = robot.controller.eef_name
        c = robot.controller
        out_max, out_min = np.asarray(c.output_max, float), np.asarray(c.output_min, float)
        in_max, in_min = np.asarray(c.input_max, float), np.asarray(c.input_min, float)
        if not (np.allclose(out_max + out_min, 0) and np.allclose(in_max + in_min, 0)):
            raise RuntimeError("OSC ranges are not symmetric; the action correction assumes they are")
        self.pos_scale = (np.abs(out_max - out_min) / np.abs(in_max - in_min) * np.ones(6))[:3]
        gripper = robot.gripper
        self.pad_left = model.geom_name2id(gripper.important_geoms["left_fingerpad"][0])
        self.pad_right = model.geom_name2id(gripper.important_geoms["right_fingerpad"][0])
        raw = model._model
        self.body_name = lambda b: mujoco.mj_id2name(raw, mujoco.mjtObj.mjOBJ_BODY, b) or ""
        self.gripper_bodies = {b for b in range(model.nbody) if self.body_name(b).startswith(gripper.naming_prefix)}
        robot_root = model.body_rootid[next(iter(self.gripper_bodies))]  # the gripper hangs under the robot base
        self.robot_bodies = {b for b in range(model.nbody) if model.body_rootid[b] == robot_root}
        self.state_size = len(self.wrapper.get_sim_state())

    # --- state ------------------------------------------------------------------------------
    def set_state(self, flat: np.ndarray) -> None:
        if len(flat) != self.state_size:
            raise ValueError(f"state size {len(flat)} != env state size {self.state_size}")
        self.wrapper.set_state(flat)
        self.sim.forward()

    def grip_pose(self) -> tuple[np.ndarray, np.ndarray]:
        data = self.sim.data
        return np.array(data.get_site_xpos(self.site)), np.array(data.get_site_xmat(self.site)).reshape(3, 3)

    def closing_axis(self) -> np.ndarray:
        xpos = self.sim.data.geom_xpos
        return np.array(xpos[self.pad_left] - xpos[self.pad_right])

    def nearest_object(self) -> str:
        pos, _ = self.grip_pose()
        dist = {name: np.linalg.norm(self.sim.data.body_xpos[bid] - pos)
                for name, bid in self.env.obj_body_id.items() if name in self.env.objects_dict}
        return min(dist, key=dist.get)

    def object_pos_addr(self, name: str) -> int:
        start, end = self.sim.model.get_joint_qpos_addr(self.env.objects_dict[name].joints[0])
        if end - start != 7:
            raise RuntimeError(f"{name} is not on a free joint")
        return start

    def object_bodies(self, name: str) -> set[int]:
        root = self.env.obj_body_id[name]
        return {b for b in range(self.sim.model.nbody) if self.sim.model.body_rootid[b] == root}

    def min_contact_dist(self, bodies: set[int]) -> float:
        """Smallest contact distance between gripper and the given bodies (< 0: interpenetration)."""
        data, model, best = self.sim.data, self.sim.model, np.inf
        for k in range(data.ncon):
            con = data.contact[k]
            g1, g2 = (con.geom[0], con.geom[1]) if hasattr(con, "geom") else (con.geom1, con.geom2)
            b1, b2 = model.geom_bodyid[g1], model.geom_bodyid[g2]
            if (b1 in self.gripper_bodies and b2 in bodies) or (b2 in self.gripper_bodies and b1 in bodies):
                best = min(best, float(con.dist))
        return best

    def deepest_contact(self, a: set[int], b: set[int]) -> tuple[float, str]:
        """Smallest contact distance between a body in a and a body in b, and that b body's name."""
        data, model, best, name = self.sim.data, self.sim.model, np.inf, ""
        for k in range(data.ncon):
            con = data.contact[k]
            g1, g2 = (con.geom[0], con.geom[1]) if hasattr(con, "geom") else (con.geom1, con.geom2)
            b1, b2 = model.geom_bodyid[g1], model.geom_bodyid[g2]
            other = b2 if (b1 in a and b2 in b) else b1 if (b2 in a and b1 in b) else None
            if other is not None and con.dist < best:
                best, name = float(con.dist), self.body_name(other)
        return best, name

    def overlap_sets(self, obj: str) -> tuple[set[int], set[int]]:
        """Bodies of the other objects (basket included) and of everything else that is not robot."""
        others = set().union(*(self.object_bodies(n) for n in self.env.objects_dict if n != obj))
        rest = set(range(self.sim.model.nbody)) - self.robot_bodies - self.object_bodies(obj) - others
        return others, rest

    # --- IK ---------------------------------------------------------------------------------
    def solve_ik(self, target_pos, target_mat, q_start, iters=100, damping=1e-4):
        """Damped least squares on the arm joints for grip-site position and orientation."""
        data, q = self.sim.data, np.array(q_start, dtype=float)
        for it in range(iters + 1):
            data.qpos[self.qidx] = q
            self.sim.forward()
            pos, mat = self.grip_pose()
            e_pos = target_pos - pos
            e_rot = self._orientation_error(target_mat, mat)
            done = np.linalg.norm(e_pos) < IK_TOL_POS and np.linalg.norm(e_rot) < IK_TOL_ROT
            if done or it == iters:
                break
            jac = np.vstack([data.get_site_jacp(self.site)[:, self.vidx], data.get_site_jacr(self.site)[:, self.vidx]])
            err = np.concatenate([e_pos, e_rot])
            q = q + jac.T @ np.linalg.solve(jac @ jac.T + damping * np.eye(6), err)
            q[self.limited] = np.clip(q[self.limited], self.lo[self.limited], self.hi[self.limited])
        return q, float(np.linalg.norm(e_pos)), float(np.linalg.norm(e_rot)), it

    # --- observation ------------------------------------------------------------------------
    def observe(self) -> dict:
        self.sim.forward()
        self.env._post_process()
        self.env._update_observables(force=True)
        return {k: np.array(v) for k, v in self.env._get_observations().items()}  # copies


def low_dim(obs: dict) -> dict:
    import robosuite.utils.transform_utils as T

    ori = T.quat2axisangle(np.asarray(obs["robot0_eef_quat"], float))
    pos = np.asarray(obs["robot0_eef_pos"], float)
    return {"ee_pos": pos, "ee_ori": ori, "ee_states": np.concatenate([pos, ori]),
            "gripper_states": np.asarray(obs["robot0_gripper_qpos"], float),
            "joint_states": np.asarray(obs["robot0_joint_pos"], float)}


def depth_mm(dist: float) -> float:
    """Overlap depth in mm from a contact distance (inf: no contact)."""
    return max(0.0, -dist) * 1e3 if np.isfinite(dist) else 0.0


def overlap_qa(rows: list[tuple], t_g: int) -> dict:
    """rows: (src step, recorded others, shifted others, recorded rest, shifted rest), each (dist, body)."""
    if not rows:
        return {}
    d = {k: np.array([depth_mm(r[i][0]) for r in rows]) for i, k in enumerate(("ro", "so", "rf", "sf"), start=1)}
    io, jf = int(d["so"].argmax()), int(d["sf"].argmax())
    to_tg = np.array([r[0] <= t_g for r in rows])  # k̂ is measured at the grasp; these are the frames before it
    return {"iv_overlap_objects_mm_max": round(float(d["so"][io]), 3), "iv_overlap_objects_body": rows[io][2][1],
            "iv_overlap_objects_src_step": int(rows[io][0]),
            "iv_overlap_objects_steps_over_flag": int((d["so"] > OVERLAP_FLAG_MM).sum()),
            "iv_overlap_objects_to_tg_mm_max": round(float(d["so"][to_tg].max()), 3) if to_tg.any() else 0.0,
            "iv_overlap_objects_recorded_mm_max": round(float(d["ro"].max()), 3),
            "iv_overlap_fixtures_mm_max": round(float(d["sf"][jf]), 3), "iv_overlap_fixtures_body": rows[jf][4][1],
            "iv_overlap_fixtures_recorded_mm_max": round(float(d["rf"].max()), 3)}


def process_demo(scene: Scene, states, actions, cond, delta_m, u, drop_noops, images):
    T = len(actions)
    if len(states) != T:
        raise ValueError(f"{len(states)} states for {T} actions")
    t_g = first_close_step(actions[:, -1])
    offsets = offset_profile(T, t_g, delta_m, u)
    keep = kept_steps(actions, drop_noops)
    if cond == "i":
        acts, clip = actions[keep].copy(), {"n_clipped": 0, "max_excess": 0.0}
    else:
        acts, clip = shifted_actions(actions, offsets, keep, scene.pos_scale)

    scene.set_state(states[t_g])
    obj = scene.nearest_object()
    obj_addr, obj_bodies = scene.object_pos_addr(obj), scene.object_bodies(obj)
    obj_shift = delta_m * np.asarray(u) if cond == "iv" else np.zeros(3)
    if cond == "iv":
        others, rest = scene.overlap_sets(obj)
    overlap_rows = []

    rec = {k: [] for k in ("ee_pos", "ee_ori", "ee_states", "gripper_states", "joint_states", "states")}
    if images:
        rec["agentview_rgb"], rec["eye_in_hand_rgb"] = [], []
    ik_pos, ik_rot, ik_iters, qa_tg = [], [], [], {}
    for t in keep:
        scene.set_state(states[t])
        if cond == "iv":  # the recorded state, for the same body pairs
            recorded_overlap = (scene.deepest_contact(obj_bodies, others), scene.deepest_contact(obj_bodies, rest))
        p0, r0 = scene.grip_pose()
        rel0 = p0 - scene.sim.data.body_xpos[scene.env.obj_body_id[obj]]
        recorded = scene.observe() if cond in ("i", "ii") else None
        if cond == "i":
            img_obs = prop_obs = recorded
        else:
            _, e_pos, e_rot, it = scene.solve_ik(p0 + offsets[t], r0, scene.sim.data.qpos[scene.qidx])
            ik_pos.append(e_pos)
            ik_rot.append(e_rot)
            ik_iters.append(it)
            scene.sim.data.qpos[obj_addr : obj_addr + 3] += obj_shift
            shifted = scene.observe()
            if cond == "iv":
                overlap_rows.append((t, recorded_overlap[0], scene.deepest_contact(obj_bodies, others),
                                     recorded_overlap[1], scene.deepest_contact(obj_bodies, rest)))
            prop_obs = shifted
            img_obs = recorded if cond == "ii" else shifted
        rec_state = np.array(scene.wrapper.get_sim_state())
        if t == t_g:
            p1, _ = scene.grip_pose()
            rel1 = p1 - scene.sim.data.body_xpos[scene.env.obj_body_id[obj]]
            rendered_rel = 0.0 if cond in ("i", "ii") else float(np.linalg.norm(rel1 - rel0)) * 1e3
            if cond == "ii":  # images come from the recorded state
                scene.set_state(states[t])
            contact = scene.min_contact_dist(obj_bodies)
            qa_tg = {"proprio_offset_along_u_mm": float((p1 - p0) @ u) * 1e3 if cond != "i" else 0.0,
                     "rendered_grip_object_shift_mm": rendered_rel,
                     "rendered_min_contact_dist_mm": contact * 1e3 if np.isfinite(contact) else None}
        for key, value in low_dim(prop_obs).items():
            rec[key].append(value)
        rec["states"].append(rec_state)
        if images:
            rec["agentview_rgb"].append(np.asarray(img_obs["agentview_image"], np.uint8))
            rec["eye_in_hand_rgb"].append(np.asarray(img_obs["robot0_eye_in_hand_image"], np.uint8))

    ik_pos, ik_rot = np.asarray(ik_pos or [0.0]), np.asarray(ik_rot or [0.0])
    qa = {"t_g": int(t_g), "steps": int(T), "kept": int(len(keep)), "grasp_object": obj,
          "ik_pos_err_max_mm": float(ik_pos.max() * 1e3), "ik_rot_err_max_rad": float(ik_rot.max()),
          "ik_flagged_steps": int(((ik_pos > IK_FLAG_POS) | (ik_rot > IK_FLAG_ROT)).sum()),
          "ik_iters_max": int(max(ik_iters or [0])), **clip, **qa_tg, **overlap_qa(overlap_rows, t_g)}
    arrays = {k: np.stack(v) for k, v in rec.items()}
    return acts, keep, arrays, qa


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-root", required=True, type=Path, help="folder holding <suite>/<task>_demo.hdf5")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--suite", default="libero_object")
    ap.add_argument("--condition", required=True, choices=CONDITIONS)
    ap.add_argument("--delta-mm", type=float, default=30.0, help="ignored (0) for condition i")
    ap.add_argument("--tasks", default="all", help="'all' or comma-separated task indices")
    ap.add_argument("--max-demos", type=int, default=0, help="0 = all demos")
    ap.add_argument("--size", type=int, default=256, help="camera height and width")
    ap.add_argument("--keep-noops", action="store_true", help="keep no-op steps (default: drop, OpenVLA rule)")
    ap.add_argument("--no-images", action="store_true", help="QA only: IK, offsets and contacts, no cameras")
    ap.add_argument("--summary-copy", type=Path, help="also write summary.json here (run.sh result folder)")
    ap.add_argument("--compare-flags", type=Path,
                    help="another render summary.json; report whether the IK-flagged demos are the same")
    args = ap.parse_args()

    import mujoco
    import robosuite
    import robosuite.macros as macros
    from libero.libero import benchmark

    delta_m = 0.0 if args.condition == "i" else args.delta_mm / 1000.0
    images = not args.no_images
    bench = benchmark.get_benchmark(args.suite)()
    indices = range(bench.get_num_tasks()) if args.tasks == "all" else [int(x) for x in args.tasks.split(",")]
    run_dir = args.out / f"{args.condition}_d{0 if args.condition == 'i' else args.delta_mm:g}"
    run_dir.mkdir(parents=True, exist_ok=True)
    summary = {"condition": args.condition, "delta_mm": delta_m * 1e3, "suite": args.suite, "size": args.size,
               "drop_noops": not args.keep_noops, "images": images, "image_convention": macros.IMAGE_CONVENTION,
               "versions": {"mujoco": mujoco.__version__, "robosuite": robosuite.__version__},
               "started": dt.datetime.now().astimezone().isoformat(timespec="seconds"), "tasks": {}}

    for i in indices:
        task = bench.get_task(i)
        src = args.data_root / bench.get_task_demonstration(i)
        scene = Scene(bench.get_task_bddl_file_path(i), args.size, images)
        with h5py.File(src, "r") as f:
            names = sorted(f["data"].keys(), key=lambda n: int(n.split("_")[1]))
            if args.max_demos:
                names = names[: args.max_demos]
            demos = {n: (f[f"data/{n}/states"][()], f[f"data/{n}/actions"][()]) for n in names}

        axes = []  # pass 1: one u per task from the closing axes at t_g
        for states, actions in demos.values():
            scene.set_state(states[first_close_step(actions[:, -1])])
            axes.append(scene.closing_axis())
        u, angles = task_direction(np.stack(axes))

        out_path = run_dir / f"{task.name}.hdf5"
        task_qa = {"u": u.tolist(), "u_angle_deg_max": float(angles.max()), "source": str(src),
                   "source_sha256": sha256(src), "pos_scale": scene.pos_scale.tolist(), "demos": {}}
        with h5py.File(out_path, "w") as g:
            data = g.create_group("data")
            data.attrs.update({"condition": args.condition, "delta_mm": delta_m * 1e3, "u": u, "task": task.name,
                               "language": task.language, "source_sha256": task_qa["source_sha256"],
                               "image_convention": macros.IMAGE_CONVENTION, "size": args.size,
                               "drop_noops": not args.keep_noops})
            for n, (states, actions) in demos.items():
                acts, keep, arrays, qa = process_demo(scene, states, actions, args.condition, delta_m, u,
                                                      not args.keep_noops, images)
                grp = data.create_group(n)
                grp.create_dataset("actions", data=acts)
                grp.create_dataset("src_steps", data=keep)
                grp.create_dataset("states", data=arrays.pop("states"))
                obs = grp.create_group("obs")
                for key, value in arrays.items():
                    kwargs = {"compression": "gzip", "compression_opts": 4, "chunks": (1, *value.shape[1:])} \
                        if value.ndim == 4 else {}
                    obs.create_dataset(key, data=value, **kwargs)
                grp.attrs.update({k: v for k, v in qa.items() if v is not None and not isinstance(v, str)})
                grp.attrs.update({k: v for k, v in qa.items() if isinstance(v, str)})
                task_qa["demos"][n] = qa
                print(f"[{args.condition} δ={delta_m * 1e3:g}mm] {task.name} {n}: {json.dumps(qa)}", flush=True)
        scene.wrapper.close()
        summary["tasks"][task.name] = task_qa

    summary["qa"] = qa = render_qa(summary, args.compare_flags)
    summary["finished"] = dt.datetime.now().astimezone().isoformat(timespec="seconds")
    text = json.dumps(summary, indent=2, ensure_ascii=False)
    (run_dir / "summary.json").write_text(text)
    if args.summary_copy:
        args.summary_copy.write_text(text)
    flagged = sum(d["ik_flagged_steps"] for t in summary["tasks"].values() for d in t["demos"].values())
    print(f"done: {run_dir} (IK-flagged steps: {flagged}, demos: {qa['n_ik_flagged_demos']})")
    if "compare_flags" in qa:
        c = qa["compare_flags"]
        print(f"IK-flagged demos same as {c['reference']}: {c['same']} "
              f"(only here {c['only_here']}, only there {c['only_reference']})")
    if "n_overlap_over_flag_demos" in qa:
        print(f"demos with the moved object > {OVERLAP_FLAG_MM:g} mm inside another object: "
              f"{qa['n_overlap_over_flag_demos']} {qa['overlap_over_flag_demos']}")
    return 0


def flagged_demos(summary: dict, only: dict | None = None) -> dict[str, list[str]]:
    """Task -> demos with an IK-flagged step; restricted to the demos in `only` when given."""
    out = {}
    for task, t in summary["tasks"].items():
        names = [n for n, d in t["demos"].items() if d["ik_flagged_steps"] > 0
                 and (only is None or n in only.get(task, {}).get("demos", {}))]
        if names and (only is None or task in only):
            out[task] = sorted(names, key=lambda n: int(n.split("_")[1]))
    return out


def render_qa(summary: dict, compare: Path | None) -> dict:
    """Run-level QA lists: IK-flagged demos, condition-iv overlaps above the flag, flag comparison."""
    flagged = flagged_demos(summary)
    qa = {"ik_flagged_demos": flagged, "n_ik_flagged_demos": sum(map(len, flagged.values()))}
    if summary["condition"] == "iv":
        over = {task: [{"demo": n, "mm": d["iv_overlap_objects_mm_max"], "body": d["iv_overlap_objects_body"],
                        "src_step": d["iv_overlap_objects_src_step"]}
                       for n, d in t["demos"].items() if d["iv_overlap_objects_mm_max"] > OVERLAP_FLAG_MM]
                for task, t in summary["tasks"].items()}
        over = {k: v for k, v in over.items() if v}
        qa.update({"overlap_flag_mm": OVERLAP_FLAG_MM, "overlap_over_flag_demos": over,
                   "n_overlap_over_flag_demos": sum(map(len, over.values()))})
    if compare:
        ref = flagged_demos(json.loads(compare.read_text()), only=summary["tasks"])
        here = {(t, n) for t, v in flagged.items() for n in v}
        there = {(t, n) for t, v in ref.items() for n in v}
        qa["compare_flags"] = {"reference": str(compare), "same": here == there,
                               "only_here": sorted(f"{t}/{n}" for t, n in here - there),
                               "only_reference": sorted(f"{t}/{n}" for t, n in there - here)}
    return qa


if __name__ == "__main__":
    sys.exit(main())
