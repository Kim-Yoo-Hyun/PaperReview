#!/bin/sh
set -eu
packet=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
[ "$#" -eq 1 ] && [ ! -e "$1" ]
sh "$packet/resume.sh" check
if [ -n "${DOCKER_CONTEXT:-}" ]; then
  endpoint=$(docker context inspect "$DOCKER_CONTEXT" --format '{{.Endpoints.docker.Host}}')
elif [ -n "${DOCKER_HOST:-}" ]; then endpoint=$DOCKER_HOST
else endpoint=$(docker context inspect "$(docker context show)" --format '{{.Endpoints.docker.Host}}'); fi
[ "$endpoint" = unix:///var/run/docker.sock ]
d() (unset DOCKER_CONTEXT DOCKER_HOST; docker --host "$endpoint" "$@")
image=$(d image inspect --format '{{.Id}}' paper-revision-p0:7329c159)
[ "$image" = sha256:9ca0e14cfe436930629c15681c49e8a044b73d327ee097ee8eaf780f5d7be7a7 ]
[ "$(d volume inspect --format '{{index .Labels "paperreview.task"}}' paper-revision-p0-data)" = instruction-revision-p0 ]
parent=$(CDPATH= cd -- "$(dirname -- "$1")" && pwd)
gpu=${REVISION_GPU_DEVICE:-0}
case "$gpu" in ''|*[!0-9]*) exit 2;; esac
info=$(d info --format '{"name":{{json .Name}},"os":{{json .OSType}},"architecture":{{json .Architecture}},"cpus":{{.NCPU}},"memory_bytes":{{.MemTotal}}}')
d run --rm --pull never --network none --gpus "device=$gpu" --shm-size 2g \
  -e PYTHONDONTWRITEBYTECODE=1 -e PYTHONPATH=/packet -e MUJOCO_EGL_DEVICE_ID=0 \
  -e OPENBLAS_NUM_THREADS=1 -e OMP_NUM_THREADS=1 -e "REVISION_IMAGE_ID=$image" \
  -e "REVISION_DOCKER_INFO=$info" -e "REVISION_DOCKER_ENDPOINT=$endpoint" \
  -v "$packet:/packet:ro" -v "$parent:/runs" -v paper-revision-p0-data:/data:ro \
  --entrypoint /opt/resteer/.venv/bin/python "$image" \
  /packet/drawer_command_cross.py "/runs/$(basename -- "$1")" collect
