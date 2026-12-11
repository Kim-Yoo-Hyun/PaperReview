#!/usr/bin/env bash
# Download inputs into volumes with the rlinf image's Python (no GPU, network on).
#   fetch_data.sh data    LIBERO-Object original demos (data_manifest.json) -> volume t05-libero
#   fetch_data.sh model   SmolVLM2-500M at a pinned commit (fetch_model.py)   -> volume t05-hf
# Log: results/<date>-fetch[-model]/{fetch.txt, exit_code, image_id} (.txt: *.log is gitignored)
set -uo pipefail
SM=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
IMG=rlinf/rlinf@sha256:b5563d95f681478555c4af63ca988b19d1a113306dbdee15a79fff47d320b5cb
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)
WHAT=${1:-data}
case $WHAT in
  data)  OUT="$SM/results/$(date +%Y%m%d)-fetch"; MOUNT=(--mount type=volume,src=t05-libero,dst=/data/libero)
         CMD=(/smoke/fetch_data.py /smoke/data_manifest.json /data/libero) ;;
  model) OUT="$SM/results/$(date +%Y%m%d)-fetch-model"; MOUNT=(--mount type=volume,src=t05-hf,dst=/hf -e HF_HOME=/hf -e HF_HUB_DISABLE_XET=1)
         CMD=(/smoke/fetch_model.py) ;;
  *) echo "usage: $0 data|model" >&2; exit 2 ;;
esac
C="t05-fetch-$WHAT"
if [ -e "$OUT/exit_code" ]; then echo "exists: $OUT" >&2; exit 2; fi
mkdir -p "$OUT"
# 1 GB killed the first model fetch (exit 137, 2026-12-11); 2 GB with plain HTTP and 2 workers.
"${D[@]}" run -d --pull never --name "$C" --memory 2g "${MOUNT[@]}" \
  --mount type=bind,src="$SM",dst=/smoke,readonly \
  --entrypoint /opt/venv/evo1/bin/python "$IMG" -I "${CMD[@]}" > /dev/null || exit 1
"${D[@]}" wait "$C" > "$OUT/exit_code"
"${D[@]}" logs "$C" > "$OUT/fetch.txt" 2>&1
"${D[@]}" image inspect --format '{{.Id}}' "$IMG" > "$OUT/image_id"
"${D[@]}" rm "$C" > /dev/null
echo "exit $(cat "$OUT/exit_code") -> $OUT"
