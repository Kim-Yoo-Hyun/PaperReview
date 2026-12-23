#!/usr/bin/env bash
# notify_chain.sh <chain log> <chain pid> <label>: desktop notice (notify-send) once a detached chain writes
# its end line ("... chain end ..." from stage_r.sh, "... chain done ..." from stage_a.sh) or a STOP line, or its
# process is gone. Reads only; checks every 60 s.
# Launch detached, from this folder (root CLAUDE.md 실행 환경; session background tasks die with the session):
#   setsid -f ./notify_chain.sh results/chain-<date>.txt <pid> "t05 stage R" >> results/notify-<date>.txt 2>&1 < /dev/null
L=${1:?chain log}; P=${2:?chain pid}; NAME=${3:-chain}
echo "$(date +%FT%T) watching $L (pid $P), notifier pid $$"
until grep -qE "chain (end|done)|STOP" "$L" 2>/dev/null || ! kill -0 "$P" 2>/dev/null; do sleep 60; done
msg=$(grep -E "chain (end|done)|STOP" "$L" | tail -1)
[ -n "$msg" ] || msg="process $P gone without an end or STOP line"
echo "$(date +%FT%T) $msg"
notify-send "$NAME" "$msg"; echo "$(date +%FT%T) notify-send exit $?"
