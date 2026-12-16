#!/usr/bin/env bash
# Build t04-openpi:0.1 from Dockerfile.openpi (network, no GPU), then check imports on CPU.
# Output: results/<date>-build/{build.txt, image_id, freeze.txt, imports.txt} (.txt: *.log is gitignored)
# The SmolVLA steps use t05:0.1 as it is (../../t05/smoke/Dockerfile); nothing is built for them.
set -uo pipefail
SM=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)
TAG=t04-openpi:0.1
OUT="$SM/results/$(date +%Y%m%d)-build"
if [ -e "$OUT/image_id" ]; then echo "exists: $OUT" >&2; exit 2; fi
mkdir -p "$OUT"
# No build context: the Dockerfile copies nothing.
"${D[@]}" build --pull=false --progress=plain -t "$TAG" - < "$SM/Dockerfile.openpi" > "$OUT/build.txt" 2>&1 || { echo "build failed: $OUT/build.txt"; exit 1; }
"${D[@]}" image inspect --format '{{.Id}}' "$TAG" > "$OUT/image_id"
"${D[@]}" run --rm --network none --memory 8g --entrypoint cat "$TAG" /opt/venv/t04_openpi/freeze.txt > "$OUT/freeze.txt"
"${D[@]}" run --rm --network none --memory 8g --entrypoint python "$TAG" -c '
import importlib.metadata as m, sys
for p in ("openpi", "openpi-client", "jax", "jaxlib", "flax", "torch", "transformers", "rlinf-libero", "robosuite",
          "mujoco", "numpy"):
    print(p, m.version(p))
import robosuite, libero.libero.envs
from openpi.training import config as _config
from openpi.policies import policy_config
from openpi_client import image_tools
c = _config.get_config("pi05_libero")
print("pi05_libero action_horizon", c.model.action_horizon, "dtype", c.model.dtype)
print("imports ok, python", sys.version.split()[0])
' > "$OUT/imports.txt" 2>&1
echo "exit $? -> $OUT ($(cat "$OUT/image_id"))"
