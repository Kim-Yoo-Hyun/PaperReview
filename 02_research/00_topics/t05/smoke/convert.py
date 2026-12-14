#!/usr/bin/env python3
"""Turn one render.py output folder into a LeRobot 0.4.4 dataset for SmolVLA fine-tuning.

Keys follow the LeRobot LIBERO convention (docs/source/libero.mdx, envs/libero.py,
processor/env_processor.py at v0.4.4):
  observation.images.image   agentview, rotated 180° (LeRobot's LIBERO processor rotates raw env
                             frames the same way at evaluation, and eval.py does too)
  observation.images.image2  eye-in-hand, rotated 180°
  observation.state          eef pos (3) + eef axis-angle (3) + gripper qpos (2)
  action                     7-d OSC_POSE command in [-1, 1]
Images are stored as PNG frames (dtype "image"), not video, so no codec loss differs between runs.

  python convert.py --src /derived/render/iii_d30 --out /derived/lerobot/iii_d30 \
      --exclude-from /smoke/results/<date>-render-iii-d30/summary.json

--exclude-from drops every demo with an IK-flagged step in that render summary, so both conditions
keep the same demos (user decision 2026-12-14: 18 demos whose shifted pose is out of reach).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import h5py
import numpy as np

FPS = 20  # LIBERO control frequency


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--src", required=True, type=Path, help="render.py output folder (<cond>_d<mm>)")
    ap.add_argument("--out", required=True, type=Path, help="new dataset root (must not exist)")
    ap.add_argument("--image-writer-threads", type=int, default=8)
    ap.add_argument("--exclude-from", type=Path, help="render summary.json; drop its demos with ik_flagged_steps > 0")
    args = ap.parse_args()

    from lerobot.datasets.lerobot_dataset import LeRobotDataset

    summary = json.loads((args.src / "summary.json").read_text())
    if not summary["images"]:
        raise SystemExit(f"{args.src} was rendered with --no-images")
    size = summary["size"]
    image = {"dtype": "image", "shape": (size, size, 3), "names": ["height", "width", "channel"]}
    features = {
        "observation.images.image": image,
        "observation.images.image2": dict(image),
        "observation.state": {"dtype": "float32", "shape": (8,),
                              "names": ["x", "y", "z", "ax", "ay", "az", "finger_l", "finger_r"]},
        "action": {"dtype": "float32", "shape": (7,),
                   "names": ["dx", "dy", "dz", "drx", "dry", "drz", "gripper"]},
    }
    ds = LeRobotDataset.create(repo_id=f"t05/{args.out.name}", fps=FPS, features=features, root=args.out,
                               robot_type="panda", use_videos=False,
                               image_writer_threads=args.image_writer_threads)
    excluded: dict[str, list[str]] = {}
    if args.exclude_from:
        for task, t in json.loads(args.exclude_from.read_text())["tasks"].items():
            bad = sorted((n for n, d in t["demos"].items() if d["ik_flagged_steps"] > 0), key=lambda n: int(n.split("_")[1]))
            if bad:
                excluded[task] = bad
    sources, n_frames = {}, 0
    for task_name in sorted(summary["tasks"]):
        path = args.src / f"{task_name}.hdf5"
        sources[path.name] = sha256(path)
        with h5py.File(path, "r") as f:
            data = f["data"]
            language = data.attrs["language"]
            for demo in sorted(data.keys(), key=lambda n: int(n.split("_")[1])):
                if demo in excluded.get(task_name, ()):
                    continue
                g = data[demo]
                obs = g["obs"]
                actions = g["actions"][()].astype(np.float32)
                state = np.concatenate([obs["ee_pos"][()], obs["ee_ori"][()], obs["gripper_states"][()]],
                                       axis=1).astype(np.float32)
                agent, wrist = obs["agentview_rgb"], obs["eye_in_hand_rgb"]
                for t in range(len(actions)):
                    ds.add_frame({
                        "observation.images.image": np.ascontiguousarray(agent[t][::-1, ::-1]),
                        "observation.images.image2": np.ascontiguousarray(wrist[t][::-1, ::-1]),
                        "observation.state": state[t],
                        "action": actions[t],
                        "task": language,
                    })
                ds.save_episode()
                n_frames += len(actions)
        print(f"{task_name}: done ({n_frames} frames so far)", flush=True)
    ds.finalize()

    meta = {"src": str(args.src), "src_summary_sha256": sha256(args.src / "summary.json"), "src_hdf5_sha256": sources,
            "condition": summary["condition"], "delta_mm": summary["delta_mm"], "size": size,
            "image_rotation": "180 deg from the rendered frame (img[::-1, ::-1])",
            "state": "ee_pos + ee_ori (robosuite quat2axisangle of robot0_eef_quat) + robot0_gripper_qpos",
            "episodes": ds.meta.total_episodes, "frames": n_frames,
            "exclude_from": str(args.exclude_from) if args.exclude_from else None,
            "exclude_from_sha256": sha256(args.exclude_from) if args.exclude_from else None,
            "excluded": excluded, "n_excluded": sum(len(v) for v in excluded.values())}
    (args.out / "t05_meta.json").write_text(json.dumps(meta, indent=2))
    print(json.dumps({k: v for k, v in meta.items() if k != "src_hdf5_sha256"}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
