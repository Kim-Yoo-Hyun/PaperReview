#!/usr/bin/env bash
# Stage R chain (BS-003 §7, host), the README "실행" commands for stage R in order:
#   render (ir) and (ivr) from the plan -> rendering QA (README check 8) -> convert both -> stage_a.sh --stage r
# The QA gate stops the chain before conversion (STOP line in the log); the user decides what follows.
# Each render/convert records run_meta.json through run.sh and mem.csv through sample_mem.sh (2 s), as in stage_a.sh.
# Launch detached, from this folder (root CLAUDE.md 실행 환경, 2026-12-17 rule):
#   setsid -f ./stage_r.sh >> results/chain-$(date +%Y%m%d).txt 2>&1 < /dev/null
set -uo pipefail
SM=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd "$SM"
LOG="$SM/results/chain-$(date +%Y%m%d).txt"
PLAN=results/20261217-plan-r50/summary.json        # = /derived/render/plan_r50_d30/shifts.json
UREF=results/20261214-render-iii-d30/summary.json  # stage B1 u per task (the plan matched it, difference 0)
INPUT_I=(20261214-eval-i-s0 20261215-eval-i-s1)    # stage A (i) evaluations, recorded only (k̂ ir vs i)
log() { echo "$(date +%FT%T) $*" >> "$LOG"; }
die() { log "STOP: $*"; exit 1; }

step() {  # step <kind> <name> [args...]: run.sh with memory sampling; prints the result folder (as in stage_a.sh)
  local kind=$1 name=$2; shift 2
  local tmp="$SM/results/.mem-$kind-$name.csv"
  ./sample_mem.sh "t05-$kind-$name" "$tmp" & local sp=$!
  ./run.sh "$kind" "$name" "$@" >> "$LOG" 2>&1; local rc=$?
  wait "$sp" 2>/dev/null
  local out; out=$(ls -dt results/*-"$kind-$name" 2>/dev/null | head -1)
  [ -n "$out" ] && mv "$tmp" "$out/mem.csv" || rm -f "$tmp"
  echo "$out"
  return $rc
}
exit_of() { python3 -c "import json;print(json.load(open('$1/run_meta.json'))['exit_code'])" 2>/dev/null || echo none; }

# Check the inputs before the first step, so a missing file does not surface hours later.
for f in "$PLAN" "$UREF"; do [ -f "$f" ] || die "missing $f"; done
for x in "${INPUT_I[@]}"; do [ -f "results/$x/episodes.csv" ] && [ -f "results/$x/summary.json" ] || die "missing results/$x"; done
python3 -c "import json,sys; t=json.load(open('$PLAN'))['totals']; sys.exit(0 if not t['over_limit'] and t['n_accepted_with_clipped_actions'] <= 0.05*t['n_accepted'] else 1)" \
  || die "plan totals over a pre-registered limit (10% rejected or 5% clipped): $PLAN"

log "stage R chain start (commit $(git rev-parse --short HEAD), dirty files in smoke: $(git status --porcelain -- . | wc -l), pid $$)"
log "start check: GPU $(nvidia-smi --query-gpu=memory.used,memory.total,utilization.gpu --format=csv,noheader), host RAM used $(awk '/MemTotal/{t=$2}/MemAvailable/{a=$2}END{printf "%.1f of %.1f GiB",(t-a)/1048576,t/1048576}' /proc/meminfo)"

declare -A RDIR
for spec in "ir-r50 ir" "ivr-r50-d30 ivr"; do
  read -r name cond <<< "$spec"
  log "render $name start"
  out=$(step render "$name" --condition "$cond" --delta-mm 30 --radius-mm 50 --shifts "/smoke/$PLAN"); rc=$?
  ex=$(exit_of "$out")
  log "render $name end rc=$rc exit=$ex ($out)"
  [ "$ex" = 0 ] || die "render $name failed"
  RDIR[$cond]=$out
done

# README check 8 after rendering: IK flags 0 and no excess overlap in both conditions, the same demos in both
# (= the plan's accepted demos), u per task the same as stage B1; clipped actions only reported (5% rule).
log "rendering QA start"
python3 - "$PLAN" "$UREF" "${RDIR[ir]}/summary.json" "${RDIR[ivr]}/summary.json" >> "$LOG" 2>&1 <<'EOF' || die "rendering QA failed (README check 8)"
import json, sys
plan, uref, *runs = (json.load(open(p)) for p in sys.argv[1:])
accepted = {(t, n) for t, v in plan["tasks"].items() for n, d in v["demos"].items() if d["status"] == "accepted"}
bad = []
for s in runs:
    c, qa = s["condition"], s["qa"]
    demos = {(t, n) for t, v in s["tasks"].items() for n in v["demos"]}
    clipped = sum(1 for v in s["tasks"].values() for d in v["demos"].values() if d.get("n_clipped", 0))
    du = max(max(abs(a - b) for a, b in zip(v["u"], uref["tasks"][t]["u"])) for t, v in s["tasks"].items())
    print(f"QA {c}: demos {qa['n_demos']}, IK-flagged demos {qa['n_ik_flagged_demos']}, "
          f"excess-over-flag demos {qa['n_excess_over_flag_demos']}, left out {qa['n_left_out_demos']}, "
          f"demos with clipped actions {clipped}, max |u - u(B1)| {du:.2e}, tasks {len(s['tasks'])}", flush=True)
    if qa["n_ik_flagged_demos"]:
        bad.append(f"{c}: IK-flagged demos {qa['ik_flagged_demos']}")
    if qa["n_excess_over_flag_demos"]:
        bad.append(f"{c}: excess overlap over the flag {qa['excess_over_flag_demos']}")
    if demos != accepted:
        bad.append(f"{c}: demos differ from the plan's accepted demos ({len(demos)} vs {len(accepted)})")
    if set(s["tasks"]) != set(uref["tasks"]) or du > 1e-9:
        bad.append(f"{c}: u or tasks differ from stage B1 (max {du})")
    if clipped > 0.05 * len(demos):
        bad.append(f"{c}: {clipped} demos with clipped actions, over 5% (report before training)")
print("QA result: " + ("ok" if not bad else "; ".join(bad)), flush=True)
sys.exit(1 if bad else 0)
EOF
log "rendering QA ok"

for spec in "ir-r50 /derived/render/ir_r50 /derived/lerobot/ir_r50" \
            "ivr-r50 /derived/render/ivr_r50_d30 /derived/lerobot/ivr_r50_d30"; do
  read -r name src dst <<< "$spec"
  log "convert $name start"
  out=$(step convert "$name" --src "$src" --out "$dst"); rc=$?
  ex=$(exit_of "$out")
  log "convert $name end rc=$rc exit=$ex ($out)"
  [ "$ex" = 0 ] || die "convert $name failed"
done

log "stage_a.sh --stage r start"
./stage_a.sh --stage r \
  --run "ivr-r50-s0 ivr_r50_d30 0" --run "ir-r50-s0 ir_r50 0" --run "ivr-r50-s1 ivr_r50_d30 1" --run "ir-r50-s1 ir_r50 1" \
  --input "i:0:${INPUT_I[0]}" --input "i:1:${INPUT_I[1]}"
rc=$?
log "stage R chain end (stage_a.sh rc=$rc)"
exit $rc
