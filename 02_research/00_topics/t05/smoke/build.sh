#!/usr/bin/env bash
# Build the t05 image from Dockerfile (network, no GPU), then check imports on CPU.
# Output: results/<date>-build/{build.txt, image_id, freeze.txt, imports.txt} (.txt: *.log is gitignored)
set -uo pipefail
SM=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)
TAG=t05:0.1
OUT="$SM/results/$(date +%Y%m%d)-build"
if [ -e "$OUT/image_id" ]; then echo "exists: $OUT" >&2; exit 2; fi
mkdir -p "$OUT"
# No build context: the Dockerfile copies nothing.
"${D[@]}" build --pull=false --progress=plain -t "$TAG" - < "$SM/Dockerfile" > "$OUT/build.txt" 2>&1 || { echo "build failed: $OUT/build.txt"; exit 1; }
"${D[@]}" image inspect --format '{{.Id}}' "$TAG" > "$OUT/image_id"
"${D[@]}" run --rm --network none --memory 4g --entrypoint cat "$TAG" /opt/venv/t05/freeze.txt > "$OUT/freeze.txt"
"${D[@]}" run --rm --network none --memory 4g --entrypoint python "$TAG" -c '
import importlib.metadata as m, sys
for p in ("lerobot", "torch", "torchvision", "transformers", "rlinf-libero", "robosuite", "mujoco", "numpy", "h5py",
          "pandas", "datasets", "opencv-python-headless"):
    print(p, m.version(p))
import importlib.util
print("rerun-sdk installed:", importlib.util.find_spec("rerun") is not None)
import cv2, pandas, torch, robosuite, libero.libero.envs
import lerobot.scripts.lerobot_train, lerobot.datasets.lerobot_dataset, lerobot.policies.factory
import lerobot.policies.smolvla.modeling_smolvla
print("imports ok")
print("python", sys.version.split()[0], "cuda build", torch.version.cuda, "arch list", torch.cuda.get_arch_list() if torch.cuda.is_available() else "(no GPU in this check)")
' > "$OUT/imports.txt" 2>&1
echo "exit $? -> $OUT ($(cat "$OUT/image_id"))"
