"""Replay every saved gate command without model inference or seed replacement."""
import argparse
import json
import shutil
import time
from pathlib import Path

import numpy as np

from environment import make_env, snapshot, instrument_controller, close_env
from prepare import digest, write_json


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--suite", choices=["bootstrap", "exploration-v2"], default="bootstrap")
    args = parser.parse_args()
    root = Path("/data/results")
    stages, expected_n = ("fp_gate", "fp_gate-rl"), 30
    if args.suite == "exploration-v2":
        root = root / args.suite
        stages, expected_n = ("bf16", "text_rtn8", "text_rtn4"), 20
        if (root / "physical_replay.json").exists():
            raise FileExistsError(root / "physical_replay.json")
    report = {"status": "started", "runs": [], "matched_outcomes": 0,
              "max_joint_error": 0.0, "max_pot_position_error_m": 0.0,
              "max_pot_quaternion_component_error": 0.0,
              "matched_pre_action_images": 0, "elapsed_s": 0}
    recipe = root / "replay_recipe"
    recipe.mkdir(exist_ok=True)
    names = ["replay.py", "environment.py", "prepare.py", "pins.json", "protocol.json", "Dockerfile"]
    if args.suite == "exploration-v2":
        names.append("exploration_protocol.json")
    for name in names:
        shutil.copyfile(Path(__file__).with_name(name), recipe / name)
    report["recipe_sha256"] = {p.name:digest(p) for p in recipe.iterdir()}
    start = time.time()
    try:
        for stage in stages:
            directory = root / stage
            original = json.loads((directory / "evaluation.json").read_text())
            assert original["status"] == "completed" and original["completed"] == expected_n
            for episode in original["episodes"]:
                row = {"stage": stage, "seed": episode["seed"], "reset_attempts": [], "controller": []}
                report["runs"].append(row)
                env = None
                try:
                    env, _ = make_env(episode["seed"], row["reset_attempts"])
                    obs, _ = env.reset(env_seeds=[episode["seed"]])
                    counter = instrument_controller(env, row["controller"])
                    for chunk in episode["chunks"]:
                        data = np.load(directory / f"{episode['seed']}-chunk{chunk['chunk']:02d}.npz", allow_pickle=False)
                        assert np.array_equal(obs["main_images"].numpy(), data["image"])
                        assert np.array_equal(obs["states"].numpy(), data["state"])
                        assert obs["task_descriptions"] == data["instruction"].tolist()
                        report["matched_pre_action_images"] += 1
                        obs, _, terminated, truncated, _ = env.step(data["actions"], auto_reset=False)
                        current = snapshot(env, obs)
                        reference = chunk["state"]
                        joint_error = max(np.max(np.abs(np.array(current[k]) - reference[k])) for k in ("state_drive_targets", "physical_joint_state"))
                        pose_error = np.abs(np.array(current["pot_pose_wxyz"]) - reference["pot_pose_wxyz"])
                        report["max_joint_error"] = max(report["max_joint_error"], float(joint_error))
                        report["max_pot_position_error_m"] = max(report["max_pot_position_error_m"], float(pose_error[:3].max()))
                        report["max_pot_quaternion_component_error"] = max(report["max_pot_quaternion_component_error"], float(pose_error[3:].max()))
                        assert joint_error < 1e-6 and pose_error.max() < 1e-6
                        assert bool(terminated.item()) == chunk["terminated"]
                        assert bool(truncated.item()) == chunk["truncated"]
                    assert counter.steps == episode["physics_steps"]
                    assert bool(snapshot(env, obs)["native_success"]) == episode["success"]
                    row.update(status="matched", success=episode["success"], physics_steps=counter.steps)
                    report["matched_outcomes"] += 1
                finally:
                    close_env(env)
                    report["elapsed_s"] = time.time() - start
                    write_json(root / "physical_replay.json", report)
                print(json.dumps({"stage": stage, "seed": episode["seed"], "matched": report["matched_outcomes"]}), flush=True)
        report["status"] = "pass"
    except BaseException as exc:
        report.update(status="fail", error=f"{type(exc).__name__}: {exc}")
        raise
    finally:
        report["elapsed_s"] = time.time() - start
        write_json(root / "physical_replay.json", report)
        print(json.dumps({k:v for k,v in report.items() if k not in {"runs", "recipe_sha256"}}))


if __name__ == "__main__":
    main()
