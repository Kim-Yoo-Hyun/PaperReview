#!/usr/bin/env bash
# BS-002 §7 stage 0 chain (host), in the pre-registered order a -> b -> d -> c with its stop rules:
#   0. smoke: 2 episodes of LIBERO-10 task 0 per policy (pipeline check, not used for any judgement)
#   a. latency (O1): pi05 p95 = L; smolvla N in {1,2,4,8,16,32}; N* = max N with p95 <= L and
#      peak reserved GPU memory <= 8 GB.  N* < 2 -> stop ("전제 없음(H4)").
#   b. N=1 success (O0): smolvla and pi05, LIBERO-10 500 episodes each.  G = pi05 - smolvla.
#      G < 10 %p -> stop ("LIBERO-10에서 G < 10%p, LIBERO-Plus 미확인"); LIBERO-Plus is not run.
#   d. time per simulation step: from b's episodes (sim_step_ms), no extra run.
#   c. determinism/diversity (O3, O4): not in this chain. Its script and calculation details are
#      fixed and committed after b, before it runs; the chain stops here and lists c's tasks.
# GPU budget 13 h (BS-002 §7, 2026-12-08): checked before each step against the sum of gpu_hours of all
# smolvla/pi05 runs in results/ (every day, so a restarted chain counts what it already used).
# Log: results/stage0-<date>.txt; decisions: results/stage0-<date>.json
set -uo pipefail
SM=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd "$SM"
DAY=$(date +%Y%m%d)
export T04_DAY=$DAY  # run.sh names every step's folder with the chain's start date
LOG="$SM/results/stage0-$DAY.txt"
DEC="$SM/results/stage0-$DAY.json"
BUDGET_H=13
NAS=${T04_SMOLVLA_N_ACTION_STEPS:?set T04_SMOLVLA_N_ACTION_STEPS (user decision, see README)}
log() { echo "$(date +%FT%T) $*" | tee -a "$LOG"; }
used_h() { python3 - "$SM/results" <<'EOF'
import json, pathlib, sys
metas = [json.load(open(p)) for p in pathlib.Path(sys.argv[1]).glob("*/run_meta.json")]
print(round(sum(m.get("gpu_hours", 0) for m in metas if m.get("kind") in ("smolvla", "pi05")), 3))
EOF
}
step() {  # kind name script args...  (stops the chain if the budget is gone or the step fails)
  local u; u=$(used_h)
  if python3 -c "import sys; sys.exit(0 if $u < $BUDGET_H else 1)"; then :; else
    log "STOP: GPU budget used ($u of $BUDGET_H h) before $1-$2"; exit 0; fi
  log "$1 $2 start (GPU used so far $u h)"
  ./run.sh "$@" >> "$LOG" 2>&1; local rc=$?
  log "$1 $2 end rc=$rc"
  [ $rc = 0 ] || { log "STOP: $1 $2 failed"; exit 1; }
}

log "stage 0 start (commit $(git rev-parse --short HEAD), dirty files in smoke: $(git status --porcelain -- . ':!results' | wc -l), smolvla n_action_steps $NAS)"
step pi05 smoke eval_libero.py --policy pi05 --tasks 0 --episodes-per-task 2
step smolvla smoke eval_libero.py --policy smolvla --tasks 0 --episodes-per-task 2 --n-action-steps "$NAS"
step pi05 latency latency.py --policy pi05
step smolvla latency latency.py --policy smolvla --n 1,2,4,8,16,32

python3 - "$SM/results/$DAY-pi05-latency/latency.json" "$SM/results/$DAY-smolvla-latency/latency.json" "$DEC" <<'EOF'
import json, sys
pi, sm = (json.load(open(p)) for p in sys.argv[1:3])
dec = sys.argv[3]
L = pi["per_n"]["1"]["p95_ms"]
ok = [int(n) for n, v in sm["per_n"].items() if v["p95_ms"] <= L and v["peak_gpu_reserved_bytes"] <= 8e9]
n_star = max(ok) if ok else 0
d = {"a": {"L_p95_ms": L, "L_le_100ms": L <= 100, "n_star": n_star,
           "smolvla": {n: {k: v[k] for k in ("p50_ms", "p95_ms", "peak_gpu_reserved_bytes")} for n, v in sm["per_n"].items()}}}
json.dump(d, open(dec, "w"), indent=2)
print(json.dumps(d["a"]))
EOF
NSTAR=$(python3 -c "import json; print(json.load(open('$DEC'))['a']['n_star'])")
log "a: $(python3 -c "import json; a=json.load(open('$DEC'))['a']; print(f\"L={a['L_p95_ms']:.1f} ms, N*={a['n_star']}\")")"
if [ "$NSTAR" -lt 2 ]; then log "STOP: N* < 2 -> 전제 없음(H4), BS-002 §7"; exit 0; fi

step smolvla b eval_libero.py --policy smolvla --n-action-steps "$NAS"
step pi05 b eval_libero.py --policy pi05

python3 - "$SM/results/$DAY-smolvla-b/summary.json" "$SM/results/$DAY-pi05-b/summary.json" "$DEC" <<'EOF'
import json, sys
sm, pi = (json.load(open(p)) for p in sys.argv[1:3])
dec = json.load(open(sys.argv[3]))
G = 100 * (pi["success"] - sm["success"])
per = {t: round(100 * (pi["tasks"][t]["success"] - sm["tasks"][t]["success"]), 1) for t in sm["tasks"]}
c_tasks = [t for t, g in sorted(per.items(), key=lambda kv: -kv[1]) if g >= 10][:4]
dec["b"] = {"smolvla": sm["success"], "pi05": pi["success"], "G_pp": round(G, 2), "G_per_task_pp": per,
            "c_tasks": c_tasks}
dec["d"] = {"sim_step_ms_mean": {"smolvla": sm["sim_step_ms_mean"], "pi05": pi["sim_step_ms_mean"]},
            "policy_s_per_call": {"smolvla": sm["policy_s_per_call"], "pi05": pi["policy_s_per_call"]}}
json.dump(dec, open(sys.argv[3], "w"), indent=2)
print(json.dumps(dec["b"]))
EOF
G=$(python3 -c "import json; print(json.load(open('$DEC'))['b']['G_pp'])")
log "b: G = $G %p ($(python3 -c "import json; b=json.load(open('$DEC'))['b']; print(f\"pi05 {b['pi05']:.3f}, smolvla {b['smolvla']:.3f}, c tasks {b['c_tasks']}\")"))"
if python3 -c "import sys; sys.exit(0 if $G < 10 else 1)"; then
  log "STOP: LIBERO-10 G < 10%p -> 'LIBERO-10에서 G < 10%p, LIBERO-Plus 미확인' (BS-002 §7)"; exit 0; fi
log "chain done before c: c's script is fixed and committed before it runs (GPU used $(used_h) h)"
