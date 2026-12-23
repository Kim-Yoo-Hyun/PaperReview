#!/usr/bin/env bash
# (c) section 3 GPU chain: eval S -> eval P -> judge.py. The RAM gate, the 57 GiB notice and the
# stop rule are those of ../../../ratio/chain.sh (evaluation limit 8.5 GiB, no other GPU process,
# three checks one minute apart). Refuses to start unless the CPU check passed (results/check.json).
# Launch: setsid nohup ./chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd); cd "$HERE"
LOG=$HERE/results/chain-$(date +%Y%m%d).txt LIMIT=8.5 ALERT=57
log() { echo "$(date +%FT%T) $*" >> "$LOG"; }
note() { notify-send "t03 (c) 3절" "$1" 2> /dev/null || true; log "notice: $1"; }
stop() { note "멈춤: $1"; log "chain stop: $1"; exit 1; }
used_gib() { awk '/MemTotal/{t=$2} /MemAvailable/{a=$2} END{printf "%.1f", (t-a)/1048576}' /proc/meminfo; }
gpu_others() { nvidia-smi --query-compute-apps=pid,process_name --format=csv,noheader 2> /dev/null | grep -vc gnome-remote-desktop || true; }
le() { awk -v u="$1" -v l="$2" 'BEGIN{exit !(u <= l)}'; }
log "chain start (commit $(git rev-parse --short HEAD), dirty in nullspace: $(git status --porcelain -- .. | grep -vc 'results/'), pid $$)"
python3 -I -c 'import json,sys; sys.exit(not json.load(open(sys.argv[1]))["pass"])' results/check.json 2>> "$LOG" || stop "CPU 확인이 통과하지 않음"
for c in S P; do
  ok=0 waited=0
  while :; do
    u=$(used_gib) g=$(gpu_others)
    if le "$u" "$LIMIT" && [ "$g" = 0 ]; then ok=$((ok + 1)); [ $ok -ge 3 ] && break
    else
      ok=0
      [ $((waited % 10)) = 0 ] && log "gate eval $c: waiting (host used $u GiB, limit $LIMIT; other GPU processes $g)"
      [ $((waited % 60)) = 0 ] && note "eval $c 대기: 호스트 RAM $u GiB > $LIMIT GiB 또는 GPU 사용 중"
      waited=$((waited + 1))
    fi
    sleep 60
  done
  log "gate eval $c: pass (host used $u GiB, waited $waited min)"; note "eval $c 시작"
  ( while sleep 2; do u=$(used_gib); le "$u" "$ALERT" || { note "eval $c: 호스트 RAM $u GiB > $ALERT GiB"; break; }; done ) &
  w=$!
  ./run_eval.sh eval "$c" >> "$LOG" 2>&1; rc=$?
  kill "$w" 2> /dev/null; log "eval $c end rc=$rc"; [ $rc = 0 ] || stop "eval $c exit $rc"
done
python3 -B -I judge.py --markdown results/judgement.md --json results/judgement.json >> "$LOG" 2>&1 \
  || stop "판정 스크립트 실패 (로그 참고)"
note "판정: $(head -1 results/judgement.md)"; log "chain done"
