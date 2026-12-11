#!/usr/bin/env python3
"""Put the SmolVLA VLM backbone into the HF cache at HF_HOME at a pinned commit, for offline training.

`refs/main` is written by hand so that `from_pretrained(name)` with HF_HUB_OFFLINE=1 resolves to the
pinned commit (SmolVLA loads `vlm_model_name` without a revision). Runs in a container (fetch_data.sh).
"""

import os
import sys
from pathlib import Path

from huggingface_hub import snapshot_download

REPO = "HuggingFaceTB/SmolVLM2-500M-Video-Instruct"  # SmolVLAConfig.vlm_model_name in LeRobot 0.4.4
REVISION = "4cde9d208e19519c36917aa170fffc7e381aa0ad"  # main on 2026-12-11 (last modified 2026-11-13)


def main() -> int:
    path = Path(snapshot_download(REPO, revision=REVISION))
    refs = Path(os.environ["HF_HOME"]) / "hub" / f"models--{REPO.replace('/', '--')}" / "refs"
    refs.mkdir(parents=True, exist_ok=True)
    (refs / "main").write_text(REVISION)
    files = sorted(p.name for p in path.iterdir())
    print(f"{REPO}@{REVISION}: {len(files)} files at {path}")
    print("\n".join(files))
    return 0 if any(f.endswith(".safetensors") for f in files) else 1


if __name__ == "__main__":
    sys.exit(main())
