#!/bin/sh
set -eu
packet=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
sh "$packet/resume.sh" check
[ "$#" -eq 1 ]
[ ! -e "$1" ]
parent=$(CDPATH= cd -- "$(dirname -- "$1")" && pwd)
image=$(docker image inspect --format '{{.Id}}' paper-revision-p0:7329c159)
[ "$image" = sha256:9ca0e14cfe436930629c15681c49e8a044b73d327ee097ee8eaf780f5d7be7a7 ]
[ "$(docker volume inspect --format '{{index .Labels "paperreview.task"}}' paper-revision-p0-data)" = instruction-revision-p0 ]
gpu=${REVISION_GPU_DEVICE:-0}
case "$gpu" in ''|*[!0-9]*) exit 2;; esac
context=$(docker context show)
endpoint=$(docker context inspect "$context" --format '{{.Endpoints.docker.Host}}')
[ "$endpoint" = unix:///var/run/docker.sock ]
info=$(docker info --format '{"name":{{json .Name}},"os":{{json .OSType}},"architecture":{{json .Architecture}},"cpus":{{.NCPU}},"memory_bytes":{{.MemTotal}}}')
exec docker run --rm --pull never --network none --hostname localhost --gpus "device=$gpu" --shm-size 2g \
  -e CUDA_VISIBLE_DEVICES=0 -e MUJOCO_EGL_DEVICE_ID=0 -e OPENBLAS_NUM_THREADS=1 -e OMP_NUM_THREADS=1 \
  -e PYTHONDONTWRITEBYTECODE=1 -e "REVISION_IMAGE_ID=$image" \
  -e "REVISION_DOCKER_INFO=$info" -e "REVISION_DOCKER_ENDPOINT=$endpoint" \
  --mount "type=bind,src=$packet,dst=/packet,readonly" \
  --mount type=volume,src=paper-revision-p0-data,dst=/data,readonly \
  --mount "type=bind,src=$parent,dst=/runs" \
  --entrypoint /opt/resteer/third_party/openpi/.venv/bin/python "$image" \
  /packet/drawer_basic_control.py "/runs/$(basename -- "$1")" collect
