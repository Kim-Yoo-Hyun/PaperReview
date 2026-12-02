"""Evaluation-only native RLinf policy with explicit checkpoint integrity checks."""
import json
import os
from pathlib import Path


def load_policy(model_path=Path("/data/model"), device="cpu"):
    assert Path("/.dockerenv").exists(), "Local Docker required"
    assert os.environ.get("ROBOT_PLATFORM") == "ALOHA"
    import torch
    import tensorflow as tf
    tf.config.set_visible_devices([], "GPU")
    from prismatic.extern.hf.processing_prismatic import PrismaticProcessor, PrismaticImageProcessor
    from transformers import AutoTokenizer
    from prismatic.vla import constants
    from rlinf.models.embodiment.openvla_oft.official.openvla_oft_action_model import (
        OpenVLAOFTForRLActionPrediction, OpenVLAOFTRLConfig,
    )

    assert (constants.ACTION_DIM, constants.NUM_ACTIONS_CHUNK, constants.PROPRIO_DIM) == (14, 25, 14)
    assert constants.ACTION_PROPRIO_NORMALIZATION_TYPE.value == "bounds"
    conf = json.loads((model_path / "config.json").read_text())
    conf.update(action_dim=14, num_action_chunks=25, add_value_head=False,
                value_type="action_level", proprio_dim=14, use_proprio=True,
                use_film=False, max_prompt_length=512, unnorm_key="lift_pot_1k")
    config = OpenVLAOFTRLConfig(**conf)
    model, info = OpenVLAOFTForRLActionPrediction.from_pretrained(
        str(model_path), config=config, torch_dtype=torch.bfloat16,
        low_cpu_mem_usage=True, output_loading_info=True,
        attn_implementation="sdpa", local_files_only=True,
    )
    # The released projector is a separate state dict. All other missing,
    # unexpected, mismatched or error keys must fail the qualification.
    projector_keys = {"proprio_projector." + k for k in model.proprio_projector.state_dict()}
    # HF's low-memory loader can collapse missing meta-tensor keys while
    # detecting tied weights. Check the full indexed schema independently.
    indexed_keys = set(json.loads((model_path / "model.safetensors.index.json").read_text())["weight_map"])
    assert set(model.state_dict()) - indexed_keys <= projector_keys
    assert not indexed_keys - set(model.state_dict())
    assert set(info["missing_keys"]) <= projector_keys, info
    assert not info["unexpected_keys"] and not info["mismatched_keys"] and not info["error_msgs"], info
    files = list(model_path.glob("proprio_projector*.pt"))
    assert len(files) == 1
    state = torch.load(files[0], map_location="cpu", weights_only=True)
    state = {k.removeprefix("module."): v for k, v in state.items()}
    for key, value in state.items():
        if "proprio_projector." + key in indexed_keys:
            current = model.proprio_projector.state_dict()[key]
            assert torch.equal(current, value.to(current.dtype)), key
    model.proprio_projector.load_state_dict(state, strict=True, assign=True)
    assert not any(p.is_meta for p in model.parameters())
    model.norm_stats = json.loads((model_path / "dataset_statistics.json").read_text())
    model.unnorm_key = "lift_pot_1k"
    stats = model.norm_stats[model.unnorm_key]
    for kind in ("action", "proprio"):
        assert len(stats[kind]["min"]) == len(stats[kind]["max"]) == 14
    model.vision_backbone.set_num_images_in_input(1)
    # Instantiate the pinned installed processor explicitly; do not execute
    # auto_map Python files from the model repository.
    processor = PrismaticProcessor(
        PrismaticImageProcessor.from_pretrained(str(model_path), local_files_only=True),
        AutoTokenizer.from_pretrained(str(model_path), local_files_only=True, trust_remote_code=False),
    )
    model.set_processor(processor)
    model.to(device=device, dtype=torch.bfloat16).eval()
    assert type(model.language_model.model.layers[0].self_attn).__name__ == "LlamaSdpaAttention"
    report = {
        "core_load": info, "indexed_schema_exact": True, "separate_projector_strict": True,
        "parameter_count": sum(p.numel() for p in model.parameters()),
        "parameter_bytes": sum(p.numel() * p.element_size() for p in model.parameters()),
        "device": str(next(model.parameters()).device),
        "dtype": str(next(model.parameters()).dtype),
        "action_dim": model.action_dim, "horizon": model.num_action_chunks,
        "normalization": constants.ACTION_PROPRIO_NORMALIZATION_TYPE.value,
        "action_mask": stats["action"]["mask"],
        "attention_class": type(model.language_model.model.layers[0].self_attn).__name__,
        "bin_centers": len(model.bin_centers), "logit_classes": config.n_action_bins,
    }
    return model, report


def predict(model, obs):
    import torch
    with torch.inference_mode():
        actions, extra = model.predict_action_batch(
            env_obs=obs, do_sample=False, temperature=1.0, top_k=-1,
            calulate_logprobs=False, calulate_values=False,
        )
    assert tuple(actions.shape) == (1, 25, 14)
    assert torch.isfinite(actions).all()
    return actions, extra
