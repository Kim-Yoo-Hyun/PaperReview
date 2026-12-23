#!/usr/bin/env bash
# README.md section 4 GPU chain: wait for session 3's t05 chain to end -> smoke of both policies -> eval
# Evo-1 N, U -> eval SmolVLA N, U -> judge.py. Starts nothing on the GPU before the wait is over.
# The t05 files are only read. Before every run: no t05 container, no other GPU process, host RAM <= 25 GiB,
# three checks one minute apart.
# Launch: setsid nohup ./chain.sh <pid of the t05 chain> <its log> > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1
T05PID=${1:?pid} T05LOG=${2:?log}
LOG=$PWD/results/chain-$(date +%Y%m%d).txt LIMIT=25 ALERT=57
log() { echo "$(date +%FT%T) $*" >> "$LOG"; }
note() { notify-send "t03 (c) 4절" "$1" 2> /dev/null || true; log "notice: $1"; }
stop() { note "멈춤: $1"; log "chain stop: $1"; exit 1; }
used() { awk '/MemTotal/{t=$2} /MemAvailable/{a=$2} END{printf "%.1f", (t-a)/1048576}' /proc/meminfo; }
le() { awk -v u="$1" -v l="$2" 'BEGIN{exit !(u <= l)}'; }
log "chain start (commit $(git rev-parse --short HEAD), dirty: $(git status --porcelain -- . ../null_target.py | grep -vc 'results/'), pid $$, waiting for t05 pid $T05PID)"
[ -r "$T05LOG" ] || stop "t05 연쇄 로그를 읽지 못함"
while kill -0 "$T05PID" 2> /dev/null; do sleep 30; done
last=$(grep -E 'chain (done|end)' "$T05LOG" | tail -1)
[ -n "$last" ] || stop "t05 연쇄가 끝 줄 없이 사라짐. GPU 평가를 시작하지 않는다"
log "t05 chain ended: $last"
gate() {
  local ok=0 w=0 u g c
  while [ $ok -lt 3 ]; do
    u=$(used) g=$(nvidia-smi --query-compute-apps=pid,process_name --format=csv,noheader 2> /dev/null | grep -vc gnome-remote-desktop || true)
    c=$(docker ps --format '{{.Names}}' | grep -c '^t05-' || true)
    if le "$u" $LIMIT && [ "$g" = 0 ] && [ "$c" = 0 ]; then ok=$((ok + 1)); else
      ok=0; [ $((w % 10)) = 0 ] && log "gate $1: waiting (host $u GiB, GPU processes $g, t05 containers $c)"
      [ $((w % 60)) = 59 ] && note "$1 대기 중: GPU 또는 RAM 사용 중"; w=$((w + 1)); fi
    [ $ok -lt 3 ] && sleep 60
  done
  log "gate $1: pass (host $u GiB, waited $w min)"
}
run() {  # mode policy cond
  gate "$*"; note "$* 시작"
  ( while sleep 2; do u=$(used); le "$u" $ALERT || { note "$*: 호스트 RAM $u GiB > $ALERT GiB"; break; }; done ) & local w=$!
  ./run.sh "$@" >> "$LOG" 2>&1; local rc=$?
  kill $w 2> /dev/null; log "$* end rc=$rc"; [ $rc = 0 ] || stop "$* exit $rc"
}
successes() { python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["success"])' "$(ls -d results/*-smoke-$1-N | tail -1)/summary.json"; }
run smoke evo1 N;    n=$(successes evo1);    log "smoke evo1 $n/12";    [ "$n" -ge 6 ] || stop "Evo-1 smoke $n/12 (기준 6)"
run smoke smolvla N; n=$(successes smolvla); log "smoke smolvla $n/12"; [ "$n" -ge 3 ] || stop "SmolVLA smoke $n/12 (기준 3)"
for p in evo1 smolvla; do for c in N U; do run eval $p $c; done; done
python3 -B -I judge.py --markdown results/judgement.md --json results/judgement.json >> "$LOG" 2>&1 || stop "판정 스크립트 실패 (로그 참고)"
note "판정: $(head -1 results/judgement.md)"; log "chain done"
