#!/usr/bin/env bash
# t03 GPU chain after t05 stage R (user order 2026-12-21: stage R -> (c) evaluation -> (b)).
#   1. wait until the t05 stage R chain (pid given) has exited; its last run must have logged both
#      "chain done (analyze rc=0)" and, after it, "stage R chain end (stage_a.sh rc=0)", and no
#      STOP; any other end stops here (the user decides). Fixed 2026-12-22: the first version
#      looked only at the last line, which is always "chain end", so it stopped after a good run.
#   2. (c) ../lp/nullspace/run_eval.sh eval N, then eval U, then judge_eval.py
#   3. (b) ../retest/run.sh train ups100-s0 (20 updates, update_epoch 10; user decision 2026-12-21),
#      clip_log.py (clip fraction per update, exploration), then eval of its update 20 (T) and of
#      rt-s0r2 update 20 (C), then judge.py
# Before every GPU job, a RAM gate (user rule 2026-12-21, the jobs may start at night):
#   host used RAM (MemTotal - MemAvailable) <= limit and no other GPU compute process, three
#   checks in a row one minute apart; otherwise wait, log every 10 min, desktop notice hourly.
#   limit = 57 GiB (the user's alert level) - largest rise measured above the start level:
#   evaluation 48.2 GiB (14 LIBERO-Plus evaluations, 46.8-48.2) -> 8.5 GiB;
#   training 40.2 GiB (retest s0r2; s1 38.1, s2 39.7) -> 16.0 GiB.
# During every job, 2 s samples: above 57 GiB a log line and a desktop notice (nothing is stopped).
# A failed job stops the chain (log line, notice). Nothing here stops other programs.
# Launch detached from this folder:
#   setsid nohup ./chain.sh <t05 stage_r.sh pid> [c|b] > /dev/null 2>&1 < /dev/null &
# Second argument (2026-12-22): start at (c), the default, or at (b) when (c) is already judged.
set -uo pipefail
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
T03=$(cd "$HERE/.." && pwd)
NS=$T03/lp/nullspace
RT=$T03/retest
T05LOG=$(cd "$T03/../t05/smoke" && pwd)/results/chain-20261221.txt
mkdir -p "$HERE/results"
LOG=$HERE/results/chain-$(date +%Y%m%d).txt
EVAL_LIMIT=8.5 TRAIN_LIMIT=16.0 ALERT=57
T05PID=${1:?t05 stage_r.sh pid}
START=${2:-c}
case $START in c|b) ;; *) echo "start must be c or b: $START" >&2; exit 2 ;; esac

log() { echo "$(date +%FT%T) $*" >> "$LOG"; }
note() { notify-send "t03 연쇄" "$1" 2> /dev/null || true; log "notice: $1"; }
used_gib() { awk '/MemTotal/{t=$2} /MemAvailable/{a=$2} END{printf "%.1f", (t-a)/1048576}' /proc/meminfo; }
gpu_others() { nvidia-smi --query-compute-apps=pid,process_name --format=csv,noheader 2> /dev/null | grep -vc gnome-remote-desktop || true; }
stop() { note "멈춤: $1"; log "chain stop: $1"; exit 1; }

log "chain start (commit $(git -C "$HERE" rev-parse --short HEAD), dirty in t03: $(git -C "$T03" status --porcelain -- . | grep -vc '^??'), pid $$, t05 pid $T05PID, start at $START)"

# 1. t05 stage R
if [ -r "/proc/$T05PID/cmdline" ] && ! tr '\0' ' ' < "/proc/$T05PID/cmdline" | grep -q stage_r.sh; then
  stop "pid $T05PID is not stage_r.sh"
fi
while kill -0 "$T05PID" 2> /dev/null; do sleep 60; done
while [ -n "$(docker ps --filter name=t05- --format '{{.Names}}')" ]; do sleep 60; done
last=$(grep -E 'chain start|chain done|chain end|STOP: ' "$T05LOG" | tail -2 | paste -sd'|')
log "t05 stage R ended: $last"
awk '/stage R chain start/{d=e=s=0} / STOP: /{s=1} /chain done \(analyze rc=0\)/{d=1}
  /stage R chain end \(stage_a.sh rc=0\)/{e=d} END{exit !(d && e && !s)}' "$T05LOG" \
  || stop "t05 stage R did not finish cleanly (see its log)"

gate() {  # gate <limit GiB> <job>
  local ok=0 waited=0 used gpu
  while :; do
    used=$(used_gib); gpu=$(gpu_others)
    if awk -v u="$used" -v l="$1" 'BEGIN{exit !(u <= l)}' && [ "$gpu" = 0 ]; then
      ok=$((ok + 1)); [ $ok -ge 3 ] && break
    else
      ok=0
      [ $((waited % 10)) = 0 ] && log "gate $2: waiting (host used $used GiB, limit $1; other GPU processes $gpu)"
      [ $((waited % 60)) = 0 ] && note "$2 대기: 호스트 RAM $used GiB > $1 GiB 또는 GPU 사용 중"
      waited=$((waited + 1))
    fi
    sleep 60
  done
  log "gate $2: pass (host used $used GiB <= $1, waited ${waited} min)"
}

job() {  # job <limit> <label> <command...>
  local limit=$1 label=$2; shift 2
  gate "$limit" "$label"
  log "$label start: $*"
  note "$label 시작"
  ( told=0; while sleep 2; do u=$(used_gib)
      if [ $told = 0 ] && awk -v u="$u" -v l="$ALERT" 'BEGIN{exit !(u > l)}'; then
        told=1; note "$label: 호스트 RAM $u GiB > $ALERT GiB"; fi; done ) &
  local w=$!
  "$@" >> "$LOG" 2>&1
  local rc=$?
  kill "$w" 2> /dev/null
  log "$label end rc=$rc"
  [ $rc = 0 ] || stop "$label exit $rc"
}

# 2. (c)
if [ "$START" = b ]; then
  [ -s "$NS/results/judgement-eval.json" ] || stop "start at b, but (c) has no judgement"
  log "(c) already judged, skipped"
else
cd "$NS" || stop "no $NS"
job "$EVAL_LIMIT" "(c) eval N" ./run_eval.sh eval N
job "$EVAL_LIMIT" "(c) eval U" ./run_eval.sh eval U
python3 -B -I judge_eval.py --markdown results/judgement-eval.md --json results/judgement-eval.json >> "$LOG" 2>&1 \
  && note "(c) 판정: $(head -1 results/judgement-eval.md)" || note "(c) 판정 스크립트 실패"
fi

# 3. (b)
cd "$RT" || stop "no $RT"
CK=libero_spatial_grpo_evo1/checkpoints/global_step_20/actor/model_state_dict/full_weights.pt
job "$TRAIN_LIMIT" "(b) train ups100-s0" ./run.sh train ups100-s0 runner.max_steps=20 runner.save_interval=10 \
  env.train.seed=0 actor.seed=0 algorithm.update_epoch=10
python3 -B -I "$HERE/clip_log.py" >> "$LOG" 2>&1 || note "(b) clip 기록 스크립트 실패"
job "$EVAL_LIMIT" "(b) eval T ups100-s0-u20" ./run.sh eval ups100-s0-u20 runner.ckpt_path=/data/runs/rt-ups100-s0/$CK
job "$EVAL_LIMIT" "(b) eval C s0-u20" ./run.sh eval s0-u20 runner.ckpt_path=/data/runs/rt-s0r2/$CK
cd "$HERE"
python3 -B judge.py --markdown results/judgement.md --json results/judgement.json >> "$LOG" 2>&1 \
  && note "(b) 판정: $(head -1 results/judgement.md)" || note "(b) 판정 스크립트 실패"
log "chain done"
note "연쇄 끝"
