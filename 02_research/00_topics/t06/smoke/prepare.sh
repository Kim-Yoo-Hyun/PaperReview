#!/usr/bin/env bash
# t06 stage 0: put everything the runs need into Docker volumes (run once, needs network, no GPU).
#   prepare.sh <SIMPLE checkout at cb29f05> <Psi0 checkout at e449f77>
# Before this: docker run ... fetch.py filled the volume t06-official (weights, demos, eval scenes).
set -euo pipefail
SIMPLE=$1; PSI0=$2
D="env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock"
T=G1WholebodyLocomotionPickBetweenTablesTeleop-v0
V() { echo "--mount type=volume,src=$1,dst=$2${3:-}"; }

# 1. official sources at the pinned commits
$D run --rm --network none $(V t06-src /src) --mount type=bind,src="$SIMPLE",dst=/a,readonly --mount type=bind,src="$PSI0",dst=/b,readonly \
  --entrypoint /bin/bash psi:sm120 -c 'mkdir -p /src/SIMPLE /src/Psi0
    cd /a && tar --exclude=.git --exclude=./third_party -cf - . | tar -xf - -C /src/SIMPLE
    cd /b && tar --exclude=.git --exclude=./third_party -cf - . | tar -xf - -C /src/Psi0'

# 2. simulator assets with the authors' own script (USC-PSI-Lab/SIMPLE); the HSSD scene is fetched on first use
$D run --rm $(V t06-src /pinned ,readonly) $(V t06-simple-data /workspace/simple/data) --entrypoint /bin/bash simple:20261027 -c '
    cd /workspace/simple && cp -n /pinned/SIMPLE/data/{README.md,_download.sh,_versions.json} data/
    which unzip >/dev/null && bash data/_download.sh --only robots,assets,materials --jobs 4'

# 3. configuration and processor files that the Psi0 server reads by name (no base weights), PaliGemma tokenizer for pi0.5
$D run --rm $(V t06-cache /cache) --entrypoint /workspace/.venv-psi/bin/python psi:sm120 -I -c '
import urllib.request, pathlib
from huggingface_hub import snapshot_download
print(snapshot_download("Qwen/Qwen3-VL-2B-Instruct", cache_dir="/cache/hf/hub", allow_patterns=["*.json", "*.txt", "*.jinja"]))
p = pathlib.Path("/cache/openpi/big_vision/paligemma_tokenizer.model"); p.parent.mkdir(parents=True, exist_ok=True)
urllib.request.urlretrieve("https://storage.googleapis.com/big_vision/paligemma_tokenizer.model", p); print(p, p.stat().st_size)'

# 4. pi0.5 ships without normalisation constants: write them with the authors' script from the April demos
$D run --rm --network none $(V t06-official /official ,readonly) $(V t06-src /pinned ,readonly) $(V t06-cache /cache) --entrypoint /bin/bash psi:sm120 -c "
    mkdir -p /cache/psi_home/data/simple/$T && cp -r /official/demos/2026-04-08/$T/meta /cache/psi_home/data/simple/$T/
    /workspace/.venv-psi/bin/python /pinned/Psi0/src/openpi/rewrite_norm_stats.py --task_path=/cache/psi_home/data/simple/$T"
echo prepared
