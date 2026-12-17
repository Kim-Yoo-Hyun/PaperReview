#!/usr/bin/env bash
# hold.sh <gate_gib> <hold_s> <deadline_epoch>: 0 once host RAM (MemTotal - MemAvailable) has stayed
# <= gate for hold_s seconds (2 s samples), 1 at the deadline.
G=$1; HOLD=$2; END=$3; ok=0
while :; do
  used=$(awk '/^MemTotal:/{t=$2} /^MemAvailable:/{a=$2} END{printf "%.2f", (t-a)/1048576}' /proc/meminfo)
  if awk -v u="$used" -v g="$G" 'BEGIN{exit !(u<=g)}'; then ok=$((ok + 2)); else ok=0; fi
  [ "$ok" -ge "$HOLD" ] && { echo "$(date +%T) gate open: host $used GiB, <= $G for ${HOLD} s"; exit 0; }
  [ "$(date +%s)" -ge "$END" ] && { echo "$(date +%T) deadline: host $used GiB"; exit 1; }
  sleep 2
done
