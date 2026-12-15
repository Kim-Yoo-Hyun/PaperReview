#!/usr/bin/env bash
# Stage A chain (host): 4 fine-tunes and their evaluations, then analyze.py.
#   train lane: i-s0 -> iii-d30-s0 -> i-s1 -> iii-d30-s1   (one at a time)
#   eval lane:  evaluates each finished checkpoint in the same order, alongside the next training
# Gate (BS-003 §7 prerequisite): if a condition-(i) evaluation is below 0.80, no further training
# starts (STOP file); runs already going finish. Every step records run_meta.json through run.sh,
# plus mem.csv (GPU memory/util and container RAM every 2 s, sample_mem.sh).
# Log: results/chain-<date>.txt
#
# Resume (2026-12-15): ./stage_a.sh [--trained <name>]... [--evaluated <name>]...
#   --trained    training already finished and checked by hand; not run again
#   --evaluated  evaluation already finished; not run again, its summary still goes through the gate
#                and into the analysis (the newest results/*-eval-<name> folder)
# Launch detached from the terminal session, from this folder:
#   setsid -f ./stage_a.sh ... >> results/chain-$(date +%Y%m%d).txt 2>&1 < /dev/null
set -uo pipefail
SM=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd "$SM"
LOG="$SM/results/chain-$(date +%Y%m%d).txt"
STOP="$SM/results/.stage_a_stop"
DONE="$SM/results/.stage_a_done"   # one line per finished training: <name> <exit code> <result folder>
RENDER_SUMMARY=/smoke/results/20261214-render-i/summary.json
RUNS=("i-s0 i_d0_x18 0" "iii-d30-s0 iii_d30_x18 0" "i-s1 i_d0_x18 1" "iii-d30-s1 iii_d30_x18 1")
TRAINED=" "; EVALUATED=" "
while [ $# -gt 0 ]; do
  case $1 in
    --trained) TRAINED+="$2 "; shift 2 ;;
    --evaluated) EVALUATED+="$2 "; shift 2 ;;
    *) echo "unknown argument $1" >&2; exit 2 ;;
  esac
done
rm -f "$STOP" "$DONE"
log() { echo "$(date +%FT%T) $*" >> "$LOG"; }

step() {  # step <kind> <name> [args...]: run.sh with memory sampling; prints the result folder
  local kind=$1 name=$2; shift 2
  local tmp="$SM/results/.mem-$kind-$name.csv"   # in the repo, so a cut-off run leaves it in sight
  ./sample_mem.sh "t05-$kind-$name" "$tmp" & local sp=$!
  ./run.sh "$kind" "$name" "$@" >> "$LOG" 2>&1; local rc=$?
  wait "$sp" 2>/dev/null
  local out; out=$(ls -dt results/*-"$kind-$name" 2>/dev/null | head -1)
  [ -n "$out" ] && mv "$tmp" "$out/mem.csv" || rm -f "$tmp"
  echo "$out"
  return $rc
}

train_lane() {
  for r in "${RUNS[@]}"; do
    read -r name data seed <<< "$r"
    if [[ $TRAINED == *" $name "* ]]; then log "train $name not run: given as finished (--trained)"; echo "$name 0 given" >> "$DONE"; continue; fi
    if [ -e "$STOP" ]; then log "train $name skipped: $(cat "$STOP")"; echo "$name skipped -" >> "$DONE"; continue; fi
    log "train $name start"
    out=$(step train "$name" "$data" "$seed"); rc=$?
    exit_code=$(python3 -c "import json;print(json.load(open('$out/run_meta.json'))['exit_code'])" 2>/dev/null || echo none)
    log "train $name end rc=$rc exit=$exit_code ($out)"
    echo "$name $exit_code $out" >> "$DONE"
    [ "$exit_code" = 0 ] || { echo "training $name failed" > "$STOP"; log "STOP: training $name failed"; }
  done
}

eval_lane() {
  for r in "${RUNS[@]}"; do
    read -r name data seed <<< "$r"
    until grep -q "^$name " "$DONE" 2>/dev/null; do sleep 30; done   # this training's line
    read -r _ train_exit _ <<< "$(grep "^$name " "$DONE")"
    [ "$train_exit" = 0 ] || { log "eval $name skipped: training $train_exit"; continue; }
    if [[ $EVALUATED == *" $name "* ]]; then
      out=$(ls -dt results/*-eval-"$name" 2>/dev/null | head -1); rc=given
      log "eval $name not run: given as finished (--evaluated, $out)"
    else
      log "eval $name start"
      out=$(step eval "$name" --checkpoint "/derived/train/$name/checkpoints/last/pretrained_model" \
            --render-summary "$RENDER_SUMMARY" --seed "$seed"); rc=$?
    fi
    sr=$(python3 -c "import json;print(json.load(open('$out/summary.json'))['success'])" 2>/dev/null || echo none)
    log "eval $name end rc=$rc success=$sr ($out)"
    if [[ $name == i-* ]] && python3 -c "import sys; sys.exit(0 if '$sr' != 'none' and float('$sr') >= 0.80 else 1)"; then :; \
    elif [[ $name == i-* ]]; then echo "prerequisite: eval $name success $sr < 0.80" > "$STOP"; log "STOP: prerequisite failed ($name $sr)"; fi
  done
}

log "chain start (commit $(git rev-parse --short HEAD), dirty files in smoke: $(git status --porcelain -- . | wc -l), pid $$, trained:${TRAINED% }, evaluated:${EVALUATED% })"
train_lane & tp=$!
eval_lane & ep=$!
wait $tp $ep
if [ -e "$STOP" ]; then log "chain end without analysis: $(cat "$STOP")"; exit 1; fi
args=()
for r in "${RUNS[@]}"; do
  read -r name data seed <<< "$r"
  cond=${name%%-*}
  args+=(--run "$cond:$seed:/smoke/$(ls -dt results/*-eval-"$name" | head -1)")
done
log "analyze start"
./run.sh analyze stage-a --delta-mm 30 "${args[@]}" >> "$LOG" 2>&1
log "chain done (analyze rc=$?)"
