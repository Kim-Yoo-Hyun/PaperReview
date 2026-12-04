"""Verify retained qualification evidence; does not rerun model inference."""
import json
import hashlib
from pathlib import Path

import numpy as np

from prepare import digest, write_json


def main():
    assert Path("/.dockerenv").exists()
    recipe = Path(__file__).parent
    root = Path("/data")
    protocol = json.loads((recipe / "protocol.json").read_text())
    splits = [protocol[k] for k in ("smoke", "calibration", "fp_gate", "paired_screen")]
    assert [len(s) for s in splits] == [1, 10, 30, 20]
    assert len(set(sum(splits, []))) == 61
    seeds = root / "sources/RLinf/rlinf/envs/sim/robotwin/seeds"
    train = json.loads((seeds / "train_seeds.json").read_text())["lift_pot"]["success_seeds"]
    evaluation = json.loads((seeds / "eval_seeds.json").read_text())["lift_pot"]["success_seeds"]
    assert splits == [train[:1], train[1:11], evaluation[:30], evaluation[30:50]]
    boot = root / "results/bootstrap"
    policy = json.loads((boot / "cpu_policy.json").read_text())
    env = json.loads((boot / "environment_cpu_action.json").read_text())
    assert policy["status"] == env["status"] == "pass"
    assert policy["loading"]["indexed_schema_exact"]
    assert policy["loading"]["separate_projector_strict"]
    assert policy["loading"]["attention_class"] == "LlamaSdpaAttention"
    assert policy["observation_sha256"] == digest(boot / "observation.npz") == env["observation_sha256"]
    assert env["actions_sha256"] == digest(boot / "cpu_actions.npy")
    actions = np.load(boot / "cpu_actions.npy", allow_pickle=False)
    assert actions.shape == (1, 25, 14) and np.isfinite(actions).all()
    assert np.array_equal(actions, np.array(policy["actions"]))
    for check in ["state_max_abs", "physical_joint_max_abs", "pot_pose_max_abs", "image_mean_abs_u8"]:
        assert env["repeat_reset"][check] == 0
    assert env["repeat_reset"]["instruction_equal"]
    assert all(a["actual_seed"] == protocol["smoke"][0] and a["status"] == "pass" for a in env["reset_attempts"])
    assert env["physics_steps"] > 0 and all(x["status"] == "pass" for x in env["controller"])
    smoke = json.loads((root / "results/smoke/evaluation.json").read_text())
    assert smoke["protocol_sha256"] == digest(recipe / "protocol.json")
    assert smoke["completed"] == 1 and smoke["status"] == "completed"
    assert smoke["device"] == "cuda" and smoke["declared_seeds"] == protocol["smoke"]
    episode = smoke["episodes"][0]
    records = sorted((root / "results/smoke").glob("*chunk*.npz"))
    assert len(records) == len(episode["chunks"])
    image_hashes = []
    for p in records:
        d = np.load(p, allow_pickle=False)
        assert d["actions"].shape == (1, 25, 14) and np.isfinite(d["actions"]).all()
        assert d["state"].shape == (1, 14) and d["image"].shape == (1, 224, 224, 3)
        image_hashes.append(hashlib.sha256(d["image"].tobytes()).hexdigest())
    assert len(set(image_hashes)) > 1, "Rendered observations must respond to motion"
    report = {
        "verified": True, "protocol_sha256": digest(recipe / "protocol.json"),
        "split_sizes": [len(s) for s in splits], "cpu_observation_action_link": True,
        "strict_model_schema_and_projector": True, "same_seed_reset_equal": True,
        "gpu_smoke": {"episodes": 1, "successes": smoke["successes"], "chunks": len(records),
                      "controller_failures": episode["controller_failures"], "physics_steps": episode["physics_steps"]},
        "gates": {}, "compression_episodes": 0,
        "limits": ["Smoke episodes are excluded from the declared 30-seed gate.",
                   "Official seed lists are expert-filtered; no unfiltered-reset claim.",
                   "No PTQ, speedup, energy or memory-saving result is claimed."],
    }
    libraries = env["loaded_oidn_libraries"]
    assert libraries and all("2.3.3" in p for p in libraries)
    report["loaded_oidn_libraries"] = libraries
    for stage in ("fp_gate", "fp_gate-rl"):
        directory = root / "results" / stage
        if not (directory / "evaluation.json").exists():
            continue
        gate = json.loads((directory / "evaluation.json").read_text())
        assert gate["status"] == "completed" and gate["completed"] == 30
        assert gate["declared_seeds"] == protocol["fp_gate"]
        assert gate["protocol_sha256"] == digest(recipe / "protocol.json")
        assert [r["seed"] for r in gate["episodes"]] == protocol["fp_gate"]
        for name, expected in gate["recipe_sha256"].items():
            assert digest(directory / "recipe" / name) == expected
        frame_count = 0
        for episode in gate["episodes"]:
            assert episode["status"] == "completed"
            assert all(a["actual_seed"] == episode["seed"] and a["status"] == "pass" for a in episode["reset_attempts"])
            files = sorted(directory.glob(f"{episode['seed']}-chunk*.npz"))
            assert len(files) == len(episode["chunks"])
            assert episode["physics_steps"] == sum(c["physics_steps"] for c in episode["chunks"])
            assert episode["success"] == episode["chunks"][-1]["state"]["native_success"]
            for p in files:
                data = np.load(p, allow_pickle=False)
                assert data["actions"].shape == (1,25,14) and np.isfinite(data["actions"]).all()
                assert data["state"].shape == (1,14) and data["image"].shape == (1,224,224,3)
            frame_count += len(files)
        successes = sum(e["success"] for e in gate["episodes"])
        assert successes == gate["successes"]
        assert gate["gate_passed"] == (successes >= 24)
        report["gates"][stage] = {
            "episodes": 30, "successes": successes, "gate_passed": gate["gate_passed"],
            "recorded_chunks": frame_count, "elapsed_s": gate["elapsed_s"],
            "controller_failures": sum(e["controller_failures"] for e in gate["episodes"]),
            "reset_substitutions": 0,
            "physics_steps": sum(e["physics_steps"] for e in gate["episodes"]),
        }
    expert = json.loads((root / "results/expert_smoke.json").read_text())
    report["expert_smoke"] = {k: expert[k] for k in ("seed", "status", "plan_success", "native_success")}
    report["limits"].append("The MPLib expert failed on the smoke seed; its old expert-filter tag is not a present feasibility certificate.")
    if "fp_gate-rl" in report["gates"]:
        sft = json.loads((root / "results/fp_gate/evaluation.json").read_text())
        rl = json.loads((root / "results/fp_gate-rl/evaluation.json").read_text())
        model_ids = []
        for a, b in zip(sft["episodes"], rl["episodes"]):
            assert a["seed"] == b["seed"]
            for key in ("state_drive_targets", "physical_joint_state", "pot_pose_wxyz", "instruction"):
                assert a["initial"][key] == b["initial"][key]
            name = f"{a['seed']}-chunk00.npz"
            x = np.load(root / "results/fp_gate" / name, allow_pickle=False)
            y = np.load(root / "results/fp_gate-rl" / name, allow_pickle=False)
            assert np.array_equal(x["image"], y["image"])
            model_ids.append(a["initial"]["pot_model_id"])
        report["paired_initial_states_and_images_equal"] = 30
        report["observed_pot_models"] = sorted(set(model_ids))
        replay = json.loads((root / "results/physical_replay.json").read_text())
        assert replay["status"] == "pass" and replay["matched_outcomes"] == 60
        assert replay["matched_pre_action_images"] == sum(g["recorded_chunks"] for g in report["gates"].values())
        for key in ("max_joint_error", "max_pot_position_error_m", "max_pot_quaternion_component_error"):
            assert replay[key] == 0
        for name, expected in replay["recipe_sha256"].items():
            assert digest(root / "results/replay_recipe" / name) == expected
        report["physical_replay"] = {k:v for k,v in replay.items() if k not in {"runs", "recipe_sha256"}}
    write_json(root / "results/verification.json", report)
    print(json.dumps(report))


if __name__ == "__main__":
    main()
