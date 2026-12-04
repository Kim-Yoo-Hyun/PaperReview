"""Verify and summarize paired v2 diagnostics, including gains and losses."""
import json
import math
import shutil
from pathlib import Path

import numpy as np

from prepare import digest, write_json


def wilson(successes, n):
    if n == 0:
        return None
    z = 1.959963984540054
    p = successes / n
    denominator = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denominator
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denominator
    return [max(0., center - half), min(1., center + half)]


def paired(reference, variant):
    kept = int((reference & variant).sum())
    lost = int((reference & ~variant).sum())
    gained = int((~reference & variant).sum())
    neither = int((~reference & ~variant).sum())
    n = len(reference)
    delta = variant.astype(float) - reference.astype(float)
    rng = np.random.default_rng(20261202)
    boot = delta[rng.integers(n, size=(10000, n))].mean(axis=1)
    discordant = lost + gained
    pvalue = min(1., 2 * sum(math.comb(discordant, k) for k in range(min(lost, gained) + 1)) / 2 ** discordant)
    return {"retained": kept, "lost": lost, "gained": gained, "both_failed": neither,
            "retention_denominator": kept + lost, "retention": kept / (kept + lost) if kept + lost else None,
            "retention_wilson95": wilson(kept, kept + lost),
            "recovery_denominator": gained + neither, "recovery": gained / (gained + neither) if gained + neither else None,
            "recovery_wilson95": wilson(gained, gained + neither),
            "success_difference": float(delta.mean()), "paired_bootstrap95": np.quantile(boot, [.025, .975]).tolist(),
            "exploratory_exact_mcnemar_p": pvalue}


def main():
    assert Path("/.dockerenv").exists()
    recipe = Path(__file__).parent
    protocol = json.loads((recipe / "exploration_protocol.json").read_text())
    old = json.loads((recipe / "protocol.json").read_text())
    assert digest(recipe / "protocol.json") == protocol["legacy_protocol_sha256"]
    seeds_path = Path("/data/sources/RLinf/rlinf/envs/sim/robotwin/seeds/eval_seeds.json")
    source_seeds = json.loads(seeds_path.read_text())["lift_pot"]["success_seeds"]
    seeds = protocol["explore"]
    assert seeds == old["paired_screen"] == source_seeds[30:50]
    assert protocol["confirmation_reserve"] == source_seeds[50:100]
    assert len(set(seeds + old["fp_gate"] + old["calibration"] + old["smoke"] + protocol["confirmation_reserve"])) == 111
    root = Path("/data/results/exploration-v2")
    results, runs = {}, {}
    for variant in protocol["variants"]:
        path = root / variant
        run = json.loads((path / "evaluation.json").read_text())
        assert run["status"] == "completed" and run["completed"] == len(seeds) == 20
        assert run["declared_seeds"] == seeds == [e["seed"] for e in run["episodes"]]
        assert run["protocol_sha256"] == digest(recipe / "exploration_protocol.json")
        assert run["model_manifest_sha256"] == digest(Path("/data/manifests/model-rl.json"))
        assert run["perturbation"]["target_count"] == 224
        for name, expected in run["recipe_sha256"].items():
            assert digest(path / "recipe" / name) == expected
        chunks = 0
        for episode in run["episodes"]:
            assert episode["status"] == "completed"
            assert all(a["actual_seed"] == episode["seed"] and a["status"] == "pass" for a in episode["reset_attempts"])
            assert episode["success"] == episode["chunks"][-1]["state"]["native_success"]
            files = sorted(path.glob(f"{episode['seed']}-chunk*.npz"))
            assert len(files) == len(episode["chunks"])
            for file in files:
                frame = np.load(file, allow_pickle=False)
                assert frame["actions"].shape == (1, 25, 14) and np.isfinite(frame["actions"]).all()
            chunks += len(files)
        success = np.array([e["success"] for e in run["episodes"]], dtype=bool)
        assert int(success.sum()) == run["successes"]
        results[variant] = {"successes": int(success.sum()), "episodes": 20, "success_wilson95": wilson(int(success.sum()), 20),
                            "recorded_chunks": chunks, "elapsed_s": run["elapsed_s"],
                            "controller_failures": sum(e["controller_failures"] for e in run["episodes"]),
                            "physics_steps": sum(e["physics_steps"] for e in run["episodes"]),
                            "evaluation_sha256": digest(path / "evaluation.json")}
        if variant != "bf16":
            reference = runs["bf16"]
            results[variant]["paired"] = paired(np.array([e["success"] for e in reference["episodes"]], dtype=bool), success)
            for a, b in zip(reference["episodes"], run["episodes"]):
                for key in ("state_drive_targets", "physical_joint_state", "pot_pose_wxyz", "physical_grippers", "instruction"):
                    assert a["initial"][key] == b["initial"][key]
                name = f"{a['seed']}-chunk00.npz"
                x, y = [np.load(root / v / name, allow_pickle=False) for v in ("bf16", variant)]
                assert np.array_equal(x["image"], y["image"])
            rows = json.loads((path / "same_input/summary.json").read_text())["frames"]
            assert len(rows) == results["bf16"]["recorded_chunks"]
            for row in rows:
                x = np.load(root / "bf16" / row["file"], allow_pickle=False)["actions"]
                y = np.load(path / "same_input" / row["file"], allow_pickle=False)["actions"]
                assert x.shape == y.shape and np.isfinite(y).all()
                assert int(np.count_nonzero(y - x)) == row["changed_action_elements"]
            results[variant]["same_input"] = run["same_input"]
        runs[variant] = run
    assert [r["before_sha256"] for r in runs["text_rtn8"]["perturbation"]["modules"]] == [r["before_sha256"] for r in runs["text_rtn4"]["perturbation"]["modules"]]
    report = {"verified": True, "scope": protocol["scope"], "protocol_sha256": digest(recipe / "exploration_protocol.json"),
              "variants": results, "paired_initial_conditions_equal": 20, "confirmation_seeds_used": 0,
              "calibration_seeds_used": 0, "observed_pot_models": sorted({e["initial"]["pot_model_id"] for e in runs["bf16"]["episodes"]}),
              "target_parameters": runs["bf16"]["perturbation"]["target_parameters"],
              "total_parameters": runs["bf16"]["perturbation"]["total_parameters"],
              "uncertainty": protocol["uncertainty"], "physical_replay": "pending"}
    replay_path = root / "physical_replay.json"
    if replay_path.exists():
        replay = json.loads(replay_path.read_text())
        assert replay["status"] == "pass" and replay["matched_outcomes"] == 60
        assert replay["matched_pre_action_images"] == sum(r["recorded_chunks"] for r in results.values())
        for key in ("max_joint_error", "max_pot_position_error_m", "max_pot_quaternion_component_error"):
            assert replay[key] == 0
        for name, expected in replay["recipe_sha256"].items():
            assert digest(root / "replay_recipe" / name) == expected
        report["physical_replay"] = {k: v for k, v in replay.items() if k not in {"runs", "recipe_sha256"}}
    frozen = root / "analysis_recipe"
    frozen.mkdir(exist_ok=True)
    for name in ("analyze_exploration.py", "prepare.py", "protocol.json", "exploration_protocol.json"):
        shutil.copyfile(recipe / name, frozen / name)
    report["analysis_recipe_sha256"] = {p.name: digest(p) for p in frozen.iterdir()}
    write_json(root / "analysis.json", report)
    print(json.dumps(report))


if __name__ == "__main__":
    main()
