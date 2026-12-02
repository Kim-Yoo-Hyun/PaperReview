"""CPU strict-load probe; optionally infer one saved real observation."""
import argparse
import importlib.metadata as metadata
import json
import resource
import time
from pathlib import Path

from policy import load_policy, predict
from prepare import digest, write_json


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--observation", type=Path)
    args = ap.parse_args()
    started = time.time()
    report = {"started_unix": started, "status": "started", "inference": "not_run"}
    out = Path("/data/results/bootstrap/cpu_policy.json")
    try:
        import numpy as np
        import torch
        torch.set_num_threads(4)
        model, loading = load_policy()
        report.update(loading=loading, strict_load_seconds=time.time() - started)
        if args.observation:
            data = np.load(args.observation, allow_pickle=False)
            obs = {
                "main_images": torch.from_numpy(data["main_images"]),
                "wrist_images": None,
                "states": torch.from_numpy(data["states"]),
                "task_descriptions": data["task_descriptions"].tolist(),
            }
            begin = time.time()
            actions, extra = predict(model, obs)
            report.update(inference="one_real_observation_cpu_only",
                          observation_sha256=digest(args.observation),
                          cpu_forward_seconds=time.time() - begin,
                          action_shape=list(actions.shape), actions=actions.tolist(),
                          token_range=[int(extra["forward_inputs"]["action_tokens"].min()),
                                       int(extra["forward_inputs"]["action_tokens"].max())])
            np.save(out.with_name("cpu_actions.npy"), actions.numpy())
        report["status"] = "pass"
    except Exception as exc:
        report.update(status="fail", error=f"{type(exc).__name__}: {exc}")
        raise
    finally:
        report.update(elapsed_s=time.time() - started,
                      peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                      versions={n: metadata.version(n) for n in ["torch", "transformers", "openvla-oft", "numpy", "sapien", "mplib", "protobuf"]})
        write_json(out, report)
        print(json.dumps({k: report[k] for k in ["status", "inference", "elapsed_s", "peak_rss_kib"]}))


if __name__ == "__main__":
    main()
