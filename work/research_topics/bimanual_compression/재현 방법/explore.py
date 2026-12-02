"""Fixed RTN perturbations and same-input diagnostics for the v2 pilot."""
import hashlib
import re
from pathlib import Path

import numpy as np

from policy import predict
from prepare import write_json


TARGET = re.compile(r"language_model\.model\.layers\.\d+\.(self_attn\.(q|k|v|o)_proj|mlp\.(gate|up|down)_proj)")


def rtn(weight, bits):
    import torch
    assert bits in (4, 8)
    source = weight.float()
    qmax = 2 ** (bits - 1) - 1
    scale = source.abs().amax(dim=1, keepdim=True) / qmax
    scale = torch.where(scale > 0, scale, torch.ones_like(scale))
    return torch.round(source / scale).clamp(-qmax, qmax).mul(scale).to(weight.dtype)


def weight_hash(tensor):
    import torch
    return hashlib.sha256(tensor.detach().cpu().contiguous().view(torch.uint8).numpy().tobytes()).hexdigest()


def perturb(model, variant):
    import torch
    targets = [(name, module) for name, module in model.named_modules() if TARGET.fullmatch(name)]
    assert len(targets) == 224 and all(isinstance(m, torch.nn.Linear) for _, m in targets)
    report = {"variant": variant, "modules": [], "target_count": len(targets),
              "target_parameters": sum(m.weight.numel() for _, m in targets),
              "total_parameters": sum(p.numel() for p in model.parameters()),
              "execution": "BF16 dequantized numerical weights; no integer kernel or efficiency claim"}
    if variant == "bf16":
        return report
    bits = {"text_rtn8": 8, "text_rtn4": 4}[variant]
    with torch.no_grad():
        for name, module in targets:
            before = weight_hash(module.weight)
            quantized = rtn(module.weight, bits)
            mse = (quantized.float() - module.weight.float()).square().mean().item()
            assert torch.isfinite(quantized).all() and mse > 0
            module.weight.copy_(quantized)
            after = weight_hash(module.weight)
            assert before != after
            report["modules"].append({"name": name, "shape": list(module.weight.shape),
                                      "bits": bits, "mse": mse, "before_sha256": before, "after_sha256": after})
    return report


def same_input(model, baseline, output):
    import torch
    rows = []
    for path in sorted(baseline.glob("*chunk*.npz")):
        record = np.load(path, allow_pickle=False)
        obs = {"main_images": torch.from_numpy(record["image"]), "states": torch.from_numpy(record["state"]),
               "task_descriptions": record["instruction"].tolist(), "wrist_images": None}
        actions, _ = predict(model, obs)
        actual, reference = actions.numpy(), record["actions"]
        diff = actual - reference
        arms = [0, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12]
        grips = [6, 13]
        # All frozen FP frames are diagnostic observations, not independent trials.
        rows.append({"file": path.name, "arm_mse_rad2": float(np.square(diff[..., arms]).mean()),
                     "gripper_mse": float(np.square(diff[..., grips]).mean()),
                     "gripper_half_threshold_disagreements": int(((actual[..., grips] >= .5) != (reference[..., grips] >= .5)).sum()),
                     "changed_action_elements": int(np.count_nonzero(diff)), "action_elements": int(diff.size)})
        np.savez_compressed(output / path.name, actions=actual)
    report = {"frames": rows, "frame_count": len(rows), "scope": "Same FP observations; descriptive, no method selection or training"}
    write_json(output / "summary.json", report)
    return {"frames": len(rows), "arm_mse_rad2_frame_mean": float(np.mean([r["arm_mse_rad2"] for r in rows])),
            "gripper_half_threshold_disagreements": sum(r["gripper_half_threshold_disagreements"] for r in rows)}
