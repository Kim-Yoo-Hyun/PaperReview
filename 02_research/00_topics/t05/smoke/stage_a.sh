#!/usr/bin/env bash
# Chain for BS-003 §7 stages A, B1 and R (host): fine-tunes and their evaluations, then analyze.py.
#   train lane: the run list in order, one at a time (default, stage A: i-s0 -> iii-d30-s0 -> i-s1 -> iii-d30-s1)
#   eval lane:  evaluates each finished checkpoint in the same order, alongside the next training
# Gate (BS-003 §7 prerequisite): if a condition-(i) evaluation (stage R: (ir)) is below 0.80, no further training
# starts (STOP file); runs already going finish. Every step records run_meta.json through run.sh,
# plus mem.csv (GPU memory/util and container RAM every 2 s, sample_mem.sh).
# Log: results/chain-<date>.txt
#
# Resume (2026-12-15): ./stage_a.sh [--trained <name>]... [--evaluated <name>]...
#   --trained    training already finished and checked by hand; not run again
#   --evaluated  evaluation already finished; not run again, its summary still goes through the gate
#                and into the analysis (the newest results/*-eval-<name> folder)
# Run list and analysis (2026-12-16, for stage B1; without these the chain is stage A as it ran):
#   --run "<name> <dataset> <seed>"  replaces the run list (repeat, in order). <name> starts with the
#                condition (i|ii|iii|iv|ir|ivr) and a dash; <dataset> is a folder under /derived/lerobot.
#   --stage a|b1|r analyze.py rule; the analysis folder is analyze-stage-<stage>
#                (stage R, 2026-12-17: runs ir-s0, ivr-s0, ir-s1, ivr-s1; the stage-A (i) evaluations may
#                come in as --input i:<seed>:<folder>, recorded only)
#   --input <cond>:<seed>:<folder under results/>  an earlier evaluation that enters the analysis as it
#                is (repeat); stage B1 takes the four stage-A evaluations this way
#   --repeat "<name> <trained run> <seed>"  evaluates that run's checkpoint once more with the same
#                settings, first in the eval lane (alongside the first training), and passes it to
#                analyze.py --repeat. Stage B1: "i-s0-rep i-s0 0" (BS-003 §7, added 2026-12-16).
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
TRAINED=" "; EVALUATED=" "; GIVEN_RUNS=(); INPUTS=(); STAGE=a; REPEAT=""
while [ $# -gt 0 ]; do
  case $1 in
    --trained) TRAINED+="$2 "; shift 2 ;;
    --evaluated) EVALUATED+="$2 "; shift 2 ;;
    --run) GIVEN_RUNS+=("$2"); shift 2 ;;
    --input) INPUTS+=("$2"); shift 2 ;;
    --stage) STAGE=$2; shift 2 ;;
    --repeat) REPEAT=$2; shift 2 ;;
    *) echo "unknown argument $1" >&2; exit 2 ;;
  esac
done
[ ${#GIVEN_RUNS[@]} -gt 0 ] && RUNS=("${GIVEN_RUNS[@]}")
# Check everything before the first step, so a typo does not surface hours later.
case $STAGE in a|b1|r) ;; *) echo "--stage must be a, b1 or r" >&2; exit 2 ;; esac
[ "$STAGE" = b1 ] && [ ${#INPUTS[@]} -eq 0 ] && { echo "--stage b1 needs the stage-A evaluations as --input" >&2; exit 2; }
seen=" "
for r in "${RUNS[@]}"; do
  read -r name data seed extra <<< "$r"
  [[ -n $seed && -z ${extra:-} && $seed =~ ^[0-9]+$ ]] || { echo "--run needs \"<name> <dataset> <seed>\": $r" >&2; exit 2; }
  [[ $name =~ ^(i|ii|iii|iv|ir|ivr)- ]] || { echo "run name must start with i-, ii-, iii-, iv-, ir- or ivr-: $name" >&2; exit 2; }
  if [ "$STAGE" = r ]; then [[ $name =~ ^(ir|ivr)- ]] || { echo "stage r trains only ir and ivr: $name" >&2; exit 2; }
  else [[ $name =~ ^(ir|ivr)- ]] && { echo "$name belongs to stage r" >&2; exit 2; }; fi
  [[ $seen == *" $name "* ]] && { echo "run $name given twice" >&2; exit 2; }
  seen+="$name "
done
if [ -n "$REPEAT" ]; then
  read -r rname rrun rseed extra <<< "$REPEAT"
  [ "$STAGE" = r ] && { echo "--repeat is part of stage b1" >&2; exit 2; }
  [[ -n $rseed && -z ${extra:-} && $rseed =~ ^[0-9]+$ && $rname =~ ^(i|ii|iii|iv)- && ${rrun%%-*} == "${rname%%-*}" ]] \
    || { echo "--repeat needs \"<name> <trained run> <seed>\" with the same condition prefix: $REPEAT" >&2; exit 2; }
  [[ $seen == *" $rname "* ]] && { echo "--repeat name $rname is also a run name" >&2; exit 2; }
fi
for x in "${INPUTS[@]}"; do
  IFS=: read -r cond seed folder <<< "$x"
  [[ $cond =~ ^(i|ii|iii|iv|ir|ivr)$ && $seed =~ ^[0-9]+$ && -f results/$folder/episodes.csv && -f results/$folder/summary.json ]] \
    || { echo "--input needs <cond>:<seed>:<folder under results/ with episodes.csv and summary.json>: $x" >&2; exit 2; }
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
  if [ -n "$REPEAT" ]; then  # an earlier checkpoint, so it needs no training; not part of the gate
    read -r rname rrun rseed <<< "$REPEAT"
    log "eval $rname start (repeat of $rrun)"
    out=$(step eval "$rname" --checkpoint "/derived/train/$rrun/checkpoints/last/pretrained_model" \
          --render-summary "$RENDER_SUMMARY" --seed "$rseed"); rc=$?
    log "eval $rname end rc=$rc success=$(python3 -c "import json;print(json.load(open('$out/summary.json'))['success'])" 2>/dev/null || echo none) ($out)"
  fi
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
    if [[ $name == i-* || $name == ir-* ]] && python3 -c "import sys; sys.exit(0 if '$sr' != 'none' and float('$sr') >= 0.80 else 1)"; then :; \
    elif [[ $name == i-* || $name == ir-* ]]; then echo "prerequisite: eval $name success $sr < 0.80" > "$STOP"; log "STOP: prerequisite failed ($name $sr)"; fi
  done
}

log "chain start (commit $(git rev-parse --short HEAD), dirty files in smoke: $(git status --porcelain -- . | wc -l), pid $$, stage $STAGE, runs: ${RUNS[*]}, inputs: ${INPUTS[*]:-none}, repeat: ${REPEAT:-none}, trained:${TRAINED% }, evaluated:${EVALUATED% })"
train_lane & tp=$!
eval_lane & ep=$!
wait $tp $ep
if [ -e "$STOP" ]; then log "chain end without analysis: $(cat "$STOP")"; exit 1; fi
args=()
for x in "${INPUTS[@]}"; do
  IFS=: read -r cond seed folder <<< "$x"
  args+=(--run "$cond:$seed:/smoke/results/$folder")
done
for r in "${RUNS[@]}"; do
  read -r name data seed <<< "$r"
  cond=${name%%-*}
  args+=(--run "$cond:$seed:/smoke/$(ls -dt results/*-eval-"$name" | head -1)")
done
if [ -n "$REPEAT" ]; then
  read -r rname rrun rseed <<< "$REPEAT"
  rout=$(ls -dt results/*-eval-"$rname" 2>/dev/null | head -1)
  rexit=$(python3 -c "import json;print(json.load(open('$rout/run_meta.json'))['exit_code'])" 2>/dev/null || echo none)
  if [ "$rexit" = 0 ]; then args+=(--repeat "${rrun%%-*}:$rseed:/smoke/$rout")
  else log "repeat $rname left out of the analysis: exit $rexit ($rout)"; fi
fi
log "analyze start"
./run.sh analyze "stage-$STAGE" --stage "$STAGE" --delta-mm 30 "${args[@]}" >> "$LOG" 2>&1
log "chain done (analyze rc=$?)"
