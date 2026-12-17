#!/usr/bin/env bash
# guard.sh <container> <csv> [limit_gib]: every 1 s, host RAM (MemTotal - MemAvailable, the same
# quantity as t03's mem.csv) and this container's cgroup memory; kills only this container when
# host RAM goes over the limit (default 55 GiB).
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)
C=$1; CSV=$2; LIM=${3:-55}
id=""
for _ in $(seq 240); do
  id=$("${D[@]}" inspect -f '{{.Id}}' "$C" 2>/dev/null) && [ -d "/sys/fs/cgroup/system.slice/docker-$id.scope" ] && break
  sleep 0.5
done
CG=/sys/fs/cgroup/system.slice/docker-$id.scope
echo "time,host_used_gib,container_current_gib,container_anon_gib,container_peak_gib" > "$CSV"
while [ -d "$CG" ]; do
  used=$(awk '/^MemTotal:/{t=$2} /^MemAvailable:/{a=$2} END{printf "%.2f", (t-a)/1048576}' /proc/meminfo)
  cur=$(awk '{printf "%.3f",$1/1073741824}' "$CG/memory.current" 2>/dev/null) || break
  anon=$(awk '$1=="anon"{printf "%.3f",$2/1073741824}' "$CG/memory.stat" 2>/dev/null)
  pk=$(awk '{printf "%.3f",$1/1073741824}' "$CG/memory.peak" 2>/dev/null)
  [ -n "$cur" ] && echo "$(date +%T),$used,$cur,$anon,$pk" >> "$CSV"
  if awk -v u="$used" -v l="$LIM" 'BEGIN{exit !(u>l)}'; then
    "${D[@]}" kill "$C" > /dev/null 2>&1
    echo "$(date +%T),KILLED,host_used $used > $LIM" >> "$CSV"
    break
  fi
  sleep 1
done
