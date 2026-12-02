"""Reset reproducibility and one native controller call, not a success-rate test."""
import argparse
import json
import subprocess
import time
from pathlib import Path

from environment import make_env, snapshot, instrument_controller, close_env
from prepare import digest, write_json


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--actions", type=Path)
    args = ap.parse_args()
    assert Path("/.dockerenv").exists()
    import numpy as np
    from PIL import Image
    seed = json.loads(Path(__file__).with_name("protocol.json").read_text())["smoke"][0]
    root = Path("/data/results/bootstrap")
    root.mkdir(parents=True, exist_ok=True)
    report = {"seed": seed, "reset_attempts": [], "controller": [], "status": "started",
              "kind": "cpu_policy_chunk" if args.actions else "hold_smoke"}
    start = time.time()
    env = None
    try:
        free = int(subprocess.check_output(["nvidia-smi", "--query-gpu=memory.free", "--format=csv,noheader,nounits"]).decode().strip())
        if free < 8192:
            raise RuntimeError(f"Need 8 GiB free for isolated renderer probe; found {free} MiB")
        report["gpu_free_before_mib"] = free
        env, cfg = make_env(seed, report["reset_attempts"])
        report["config"] = cfg
        report["loaded_oidn_libraries"] = sorted({line.split()[-1] for line in Path("/proc/self/maps").read_text().splitlines() if "libOpenImageDenoise" in line})
        obs, _ = env.reset(env_seeds=[seed])
        before = snapshot(env, obs)
        report["initial"] = before
        pixels = obs["main_images"].numpy()
        if args.actions:
            saved = np.load(root / "observation.npz", allow_pickle=False)
            assert np.array_equal(pixels, saved["main_images"])
            assert np.array_equal(obs["states"].numpy(), saved["states"])
            assert obs["task_descriptions"] == saved["task_descriptions"].tolist()
        else:
            np.savez(root / "observation.npz", main_images=pixels, states=obs["states"].numpy(),
                     task_descriptions=np.array(obs["task_descriptions"]))
        Image.fromarray(pixels[0]).save(root / "initial.png")
        report["observation_sha256"] = digest(root / "observation.npz")
        obs2, _ = env.reset(env_seeds=[seed])
        after = snapshot(env, obs2)
        report["repeat_reset"] = {
            "state_max_abs": float(np.max(np.abs(np.array(before["state_drive_targets"]) - after["state_drive_targets"]))),
            "physical_joint_max_abs": float(np.max(np.abs(np.array(before["physical_joint_state"]) - after["physical_joint_state"]))),
            "pot_pose_max_abs": float(np.max(np.abs(np.array(before["pot_pose_wxyz"]) - after["pot_pose_wxyz"]))),
            "scene_info_equal": before["native_scene_info"] == after["native_scene_info"],
            "instruction_equal": before["instruction"] == after["instruction"],
            "image_mean_abs_u8": float(np.abs(pixels.astype(float) - obs2["main_images"].numpy()).mean()),
        }
        if args.actions:
            actions = np.load(args.actions, allow_pickle=False)
            assert actions.shape == (1, 25, 14)
            report["actions_sha256"] = digest(args.actions)
        else:
            actions = obs2["states"].numpy()[:, None, :]
        counter = instrument_controller(env, report["controller"])
        result = env.step(actions, auto_reset=False)
        report.update(physics_steps=counter.steps, action_waypoints=int(actions.shape[1]),
                      post_action=snapshot(env, result[0]),
                      gpu_free_after_mib=int(subprocess.check_output(["nvidia-smi", "--query-gpu=memory.free", "--format=csv,noheader,nounits"]).decode().strip()),
                      status="pass")
    except BaseException as exc:
        report.update(status="fail", error=f"{type(exc).__name__}: {exc}")
        raise
    finally:
        report["elapsed_s"] = time.time() - start
        write_json(root / ("environment_cpu_action.json" if args.actions else "environment.json"), report)
        close_env(env)
        print(json.dumps({k:report[k] for k in ["status", "kind", "elapsed_s"]}))


if __name__ == "__main__":
    main()
