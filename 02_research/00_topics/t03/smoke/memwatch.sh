#!/usr/bin/env bash
# Host-side memory log for t03 runs (reads /proc/meminfo and nvidia-smi only).
#   memwatch.sh <out.csv> [interval_s]      runs until killed
# host_used_gib = MemTotal - MemAvailable, the quantity Ray's memory monitor
# compares with its 95% kill threshold (20261207 main run: killed at 60.65 of
# 62.43 GiB). gpu_used_mib includes the display (~1.6 GB). Every 6th sample also
# appends the top host processes by RSS to <out.csv>.top.
set -u
OUT=${1:?out.csv}; DT=${2:-5}; n=0
echo "time,host_used_gib,gpu_used_mib" > "$OUT"
while :; do
  used=$(awk '/^MemTotal:/{t=$2} /^MemAvailable:/{a=$2} END{printf "%.2f", (t-a)/1048576}' /proc/meminfo)
  gpu=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits 2>/dev/null | head -1)
  echo "$(date +%FT%T),$used,$gpu" >> "$OUT"
  if [ $((n % 6)) -eq 0 ]; then
    { echo "# $(date +%FT%T)"; ps -eo rss=,args= --sort=-rss | head -8 | awk '{printf "%.2f GiB %s\n", $1/1048576, substr($0, index($0,$2), 90)}'; } >> "$OUT.top"
  fi
  n=$((n + 1)); sleep "$DT"
done
