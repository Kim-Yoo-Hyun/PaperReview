#!/usr/bin/env bash
# t06 stage 0: run a list of runs one after another, detached from the session.
# Long runs slow down from episode to episode (pi0.5: 3.6 to 2.2 steps/s over five), so replays go in fives.
#   setsid bash chain.sh <label> "<run.sh args>" "<run.sh args>" ...
# An entry "! <command>" is a check: if it fails, the chain stops there and the rest does not run.
SM=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd); L="$SM/results/chain_$1.txt"; shift
while pgrep -f "smoke/run.sh" > /dev/null; do sleep 3; done   # one run at a time
for a in "$@"; do
  if [ "${a:0:2}" = "! " ]; then
    echo "$(date -Iseconds) check: ${a:2}" >> "$L"
    (cd "$SM" && bash -c "${a:2}") >> "$L" 2>&1 && { echo "$(date -Iseconds) check passed" >> "$L"; continue; }
    echo "$(date -Iseconds) check NOT passed, chain stopped" >> "$L"; notify-send "t06" "chain stopped at a check: $L" 2>/dev/null; exit 1
  fi
  echo "$(date -Iseconds) start: $a" >> "$L"
  bash "$SM/run.sh" $a >> "$L" 2>&1; echo "$(date -Iseconds) exit $?: $a" >> "$L"
done
echo "$(date -Iseconds) chain done" >> "$L"
notify-send "t06" "chain done: $L" 2>/dev/null || true
