#!/usr/bin/env bash
# README.md section 5 GPU chain: smoke of both policies under I (Light tasks) -> eval Evo-1 I -> eval SmolVLA I
# -> judge_intended.py. Before every run: no other GPU process, no running container that is not t03-lpo-*, host
# RAM <= 25 GiB, three checks one minute apart (as in chain.sh).
# Launch: setsid nohup ./chain_intended.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1
LOG=$PWD/results/chain-intended-$(date +%Y%m%d).txt LIMIT=25 ALERT=57
log() { echo "$(date +%FT%T) $*" >> "$LOG"; }
note() { notify-send "t03 (c) 5절" "$1" 2> /dev/null || true; log "notice: $1"; }
stop() { note "멈춤: $1"; log "chain stop: $1"; exit 1; }
used() { awk '/MemTotal/{t=$2} /MemAvailable/{a=$2} END{printf "%.1f", (t-a)/1048576}' /proc/meminfo; }
le() { awk -v u="$1" -v l="$2" 'BEGIN{exit !(u <= l)}'; }
log "chain start (commit $(git rev-parse --short HEAD), dirty: $(git status --porcelain -- . ../null_target.py ../../../smoke/pyshim | grep -vc 'results/'), pid $$)"
gate() {
  local ok=0 w=0 u g c
  while [ $ok -lt 3 ]; do
    u=$(used) g=$(nvidia-smi --query-compute-apps=pid,process_name --format=csv,noheader 2> /dev/null | grep -vc gnome-remote-desktop || true)
    c=$(docker ps --format '{{.Names}}' | grep -vc '^t03-lpo-' || true)
    if le "$u" $LIMIT && [ "$g" = 0 ] && [ "$c" = 0 ]; then ok=$((ok + 1)); else
      ok=0; [ $((w % 10)) = 0 ] && log "gate $1: waiting (host $u GiB, GPU processes $g, other containers $c)"
      [ $((w % 60)) = 59 ] && note "$1 대기 중: GPU, RAM 또는 다른 컨테이너"; w=$((w + 1)); fi
    [ $ok -lt 3 ] && sleep 60
  done
  log "gate $1: pass (host $u GiB, waited $w min)"
}
run() {  # mode policy
  gate "$1 $2 I"; note "$1 $2 I 시작"
  ( while sleep 2; do u=$(used); le "$u" $ALERT || { note "$1 $2 I: 호스트 RAM $u GiB > $ALERT GiB"; break; }; done ) & local w=$!
  ./run.sh "$1" "$2" I >> "$LOG" 2>&1; local rc=$?
  kill $w 2> /dev/null; log "$1 $2 I end rc=$rc"; [ $rc = 0 ] || stop "$1 $2 I exit $rc"
}
smoke() {  # policy minimum
  run smoke "$1"; local n; n=$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["success"])' "$(ls -d results/*-smoke-$1-I | tail -1)/summary.json")
  log "smoke $1 $n/12"; [ "$n" -ge "$2" ] || stop "$1 smoke $n/12 (기준 $2)"
}
smoke evo1 6; smoke smolvla 3
run eval evo1; run eval smolvla
python3 -B -I judge_intended.py --markdown results/judgement-intended.md --json results/judgement-intended.json >> "$LOG" 2>&1 || stop "판정 스크립트 실패 (로그 참고)"
note "5절 판정이 나왔음"; log "chain done"
