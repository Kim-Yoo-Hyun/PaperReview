#!/usr/bin/env bash
# t06 stage 0: run a list of runs one after another, detached from the session.
# Long runs slow down from episode to episode (pi0.5: 3.6 to 2.2 steps/s over five), so replays go in fives.
#   setsid bash chain.sh <label> "<run.sh args>" "<run.sh args>" ...
SM=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd); L="$SM/results/chain_$1.txt"; shift
while pgrep -f "smoke/run.sh" > /dev/null; do sleep 3; done   # one run at a time
for a in "$@"; do
  echo "$(date -Iseconds) start: $a" >> "$L"
  bash "$SM/run.sh" $a >> "$L" 2>&1; echo "$(date -Iseconds) exit $?: $a" >> "$L"
done
echo "$(date -Iseconds) chain done" >> "$L"
notify-send "t06" "chain done: $L" 2>/dev/null || true
