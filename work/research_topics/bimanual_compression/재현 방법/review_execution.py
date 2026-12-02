"""Read-only, bounded review of two lift_pot policy/task combinations.

Run in Docker. Fetch metadata and small JSON files, never model weights.
Paper results are manually checked citations, not new policy measurements.
"""
import argparse
import hashlib
import json
import time
import urllib.request
from pathlib import Path

import yaml

from prepare import digest, write_json


def fetch(url):
    with urllib.request.urlopen(url, timeout=60) as response:
        data = response.read()
    return json.loads(data), hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    assert Path("/.dockerenv").exists(), "Run in local Docker"
    if args.output.exists():
        raise FileExistsError(args.output)
    recipe = Path(__file__).parent
    data = Path("/data")
    rlinf = data / "sources/RLinf"
    pins = json.loads((recipe / "pins.json").read_text())
    protocol = json.loads((recipe / "protocol.json").read_text())
    paths = {
        "training": rlinf / "examples/embodiment/config/robotwin_lift_pot_grpo_openvlaoft.yaml",
        "environment": rlinf / "examples/embodiment/config/env/robotwin_lift_pot.yaml",
        "model": rlinf / "examples/embodiment/config/model/openvla_oft.yaml",
        "loader": rlinf / "rlinf/models/embodiment/openvla_oft/official/__init__.py",
        "author_results": rlinf / "docs/source-en/rst_source/examples/embodied/robotwin.rst",
        "controller": data / "sources/RoboTwin/envs/_base_task.py",
        "attention": Path("/opt/venv/openvla-oft/lib/python3.11/site-packages/transformers/models/llama/modeling_llama.py"),
    }
    configs = {k: yaml.safe_load(paths[k].read_text()) for k in ("training", "environment", "model")}
    train = configs["training"]
    expected_env = configs["environment"]
    expected_model = train["actor"]["model"]
    checks, local = [], {}
    for stage, pin_key, manifest_name in [("fp_gate", "model", "model.json"), ("fp_gate-rl", "model_rl", "model-rl.json")]:
        report_file = data / "results" / stage / "evaluation.json"
        run = json.loads(report_file.read_text())
        manifest = data / "manifests" / manifest_name
        if "model_manifest_sha256" in run:
            assert run["model_manifest_sha256"] == digest(manifest)
            manifest_link = "evaluation records manifest SHA256"
        else:
            # The first SFT evaluator predates the explicit manifest link.
            # Retain that limitation instead of backfilling historical evidence.
            assert stage == "fp_gate"
            frozen_eval = data / "results" / stage / "recipe/evaluate.py"
            assert digest(frozen_eval) == run["recipe_sha256"]["evaluate.py"]
            assert "load_policy(device=args.device)" in frozen_eval.read_text()
            assert 'model_path=Path("/data/model")' in (frozen_eval.parent / "policy.py").read_text()
            manifest_link = "frozen loader default and separate manifest; no contemporaneous manifest hash in evaluation"
        assert json.loads(manifest.read_text())["repo"] == pins[pin_key]
        assert run["loading"]["action_dim"] == expected_model["action_dim"] == 14
        assert run["loading"]["horizon"] == expected_model["num_action_chunks"] == protocol["horizon"] == protocol["execute"] == 25
        assert run["loading"]["dtype"] == "torch.bfloat16" and configs["model"]["precision"] == "bf16"
        assert run["loading"]["normalization"] == "bounds"
        assert run["loading"]["indexed_schema_exact"] and run["loading"]["separate_projector_strict"]
        for episode in run["episodes"]:
            actual = episode["config"]
            for key in ("center_crop", "camera_near", "max_episode_steps"):
                assert actual[key] == expected_env[key], (stage, key)
            for key in ("task_name", "step_lim", "planner_backend", "embodiment", "domain_randomization", "camera", "data_type"):
                assert actual["task_config"][key] == expected_env["task_config"][key], (stage, key)
            assert actual["max_episode_steps"] == train["env"]["eval"]["max_episode_steps"] == protocol["max_action_waypoints"] == 200
        frozen_policy = data / "results" / stage / "recipe/policy.py"
        assert digest(frozen_policy) == run["recipe_sha256"]["policy.py"]
        assert "do_sample=False" in frozen_policy.read_text()
        assert train["rollout"]["sampling_params"]["temperature_eval"] == -1
        local[stage] = {"episodes": len(run["episodes"]), "successes": run["successes"], "evaluation_sha256": digest(report_file)}
        checks.append({"stage": stage, "status": "pass", "episodes_checked": len(run["episodes"]), "manifest_link": manifest_link})
    attention = paths["attention"].read_text().split("class LlamaSdpaAttention", 1)[1].split("class ", 1)[0]
    assert "is_causal=False" in attention and "last_row.unsqueeze(2).expand" in attention
    results_text = paths["author_results"].read_text()
    assert "3.13% <https://huggingface.co/" + pins["model"]["repo"] in results_text
    assert "70.31% <https://huggingface.co/" + pins["model_rl"]["repo"] in results_text

    metadata = []
    alternative = {
        "repo": "Haozhan72/twin2_lift_pot_seed1k_sft_20k_batch64_rl_seed1000_max200_step40",
        "revision": "ed1d1cd992c3a40821849a58dad82521f9a69160",
    }
    for pin in (pins["model"], pins["model_rl"], alternative):
        head, head_sha = fetch(f"https://huggingface.co/api/models/{pin['repo']}")
        remote, remote_sha = fetch(f"https://huggingface.co/api/models/{pin['repo']}/revision/{pin['revision']}?blobs=true")
        assert remote["sha"] == pin["revision"]
        metadata.append({"repo": pin["repo"], "revision": pin["revision"], "head_revision": head["sha"],
                         "head_matches_reviewed_revision": head["sha"] == pin["revision"],
                         "head_response_sha256": head_sha, "pinned_response_sha256": remote_sha,
                         "weight_file_bytes": sum(s.get("size", 0) for s in remote["siblings"] if s["rfilename"].endswith(".safetensors"))})
    small_files = {}
    for filename in ("config.json", "dataset_statistics.json", "model.safetensors.index.json"):
        value, sha = fetch(f"https://huggingface.co/{alternative['repo']}/resolve/{alternative['revision']}/{filename}")
        small_files[filename] = {"sha256": sha}
        if filename == "config.json":
            small_files[filename].update(torch_dtype=value.get("torch_dtype"), proprio_dim=value.get("proprio_dim"))
        elif filename == "dataset_statistics.json":
            small_files[filename]["normalization_keys"] = list(value)
        else:
            small_files[filename].update(total_size=value["metadata"]["total_size"],
                                        projector_keys=[k for k in value["weight_map"] if k.startswith("proprio_projector.")])
    report = {
        "reviewed_at_unix": time.time(), "status": "bounded_review_complete_hold",
        "candidate_count": 2, "new_policy_episodes": 0, "new_weights_downloaded_bytes": 0,
        "source_pins": pins["sources"], "source_hashes": {k: digest(p) for k, p in paths.items()},
        "script_sha256": digest(Path(__file__)), "contract_checks": checks, "local_results": local,
        "metadata": metadata, "alternative_small_files": small_files,
        "author_reported_results": [
            {"policy": "RLinf OpenVLA-OFT", "task": "lift_pot", "sft_percent": 3.13, "rl_percent": 70.31,
             "source": f"https://github.com/RLinf/RLinf/blob/{pins['sources']['RLinf']['revision']}/docs/source-en/rst_source/examples/embodied/robotwin.rst#L388"},
            {"policy": "SimpleVLA-RL OpenVLA-OFT", "task": "lift_pot", "sft_percent": 10.1, "rl_percent": 64.1,
             "source": "https://arxiv.org/html/2509.09674v1#S4.T4", "verification": "Manual reading of Table 4 and section 4.1; not a local measurement"},
        ],
        "limits": [
            "Selected fields and recorded episodes were audited; this is not full upstream evaluation equivalence.",
            "Our fixed first 30 seeds differ from upstream shuffled parallel evaluation; denominator/distribution differ.",
            "Single env, no auto-reset, stop on native success; OIDN 2.3.3 and explicit SDPA remain recorded runtime choices.",
            "Bidirectional SDPA source checked; no FlashAttention-vs-SDPA numerical equivalence claim.",
            "SimpleVLA-RL paper performance is not cryptographically bound to the named checkpoint.",
            "OpenReview PDF required browser verification; SimpleVLA numbers refer only to arXiv v1.",
            "These two combinations do not exhaust all bimanual policies or refute relation-preserving PTQ.",
        ],
        "decision": "No supported corrective change or stronger qualified baseline found; do not lower 24/30, download alternative weights, retrain, or repeat the gate on this evidence.",
    }
    write_json(args.output, report)
    print(json.dumps({k: report[k] for k in ("status", "candidate_count", "new_policy_episodes", "contract_checks")}))


if __name__ == "__main__":
    main()
