#!/usr/bin/env bash
# sample_mem.sh <container> <csv>: GPU memory/util and container RAM every 2 s while the container runs.
# Waits up to 120 s for the container to start; 2 s because 10 s samples hid a RAM spike in t03.
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)
C=$1; CSV=$2
for _ in $(seq 120); do
  "${D[@]}" inspect -f '{{.State.Running}}' "$C" 2>/dev/null | grep -q true && break
  sleep 1
done
echo "time,gpu_mem_mib,gpu_util,container_mem" > "$CSV"
while "${D[@]}" inspect -f '{{.State.Running}}' "$C" 2>/dev/null | grep -q true; do
  echo "$(date +%T),$(nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader,nounits | tr -d ' '),$("${D[@]}" stats --no-stream --format '{{.MemUsage}}' "$C" | cut -d/ -f1 | tr -d ' ')" >> "$CSV"
  sleep 2
done
