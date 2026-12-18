#!/usr/bin/env bash
# t03 retest queue (host side): the pre-registered main run (README.md), stopped at the
# first failure. Same structure as ../smoke/queue.sh, which is not changed.
#
#   queue.sh [seed ...]          default: 0 1 2
#
# Per seed: train TRAIN[seed] (60 updates, checkpoint every 10), then evaluate the
# 60-update checkpoint once as s<seed>-u60. Checkpoints 10-50 are kept and not evaluated.
# The start evaluations are not part of the queue: A is ../lp/results/20261216-sp350-init,
# B is results/<date>-sp350-init-b (run.sh eval sp350-init-b, before any training).
# A training name is never reused: /data/runs/rt-<name> keeps the tensorboard,
# metrics.log (appended to) and checkpoints of a failed try. A retried seed gets a new
# name here (s<seed>r2, ...), recorded in README.md.
#
# - A job is skipped when a results/<date>-<name>/run_meta.json with exit_code 0 exists,
#   so a queue restarted after a fix resumes where it stopped.
# - Any other outcome (exit != 0, no run_meta.json) stops the queue.
# - ../smoke/memwatch.sh logs host RAM and GPU memory next to the queue log; run.sh also
#   writes mem.csv (host RAM, env-worker RSS, every 2 s) per job.
#
# Start detached so the queue outlives the launching shell, e.g.
#   setsid nohup ./queue.sh > results/queue-$(date +%Y%m%d).log 2>&1 < /dev/null &
set -u
cd "$(dirname "${BASH_SOURCE[0]}")"
if [ $# -gt 0 ]; then SEEDS=("$@"); else SEEDS=(0 1 2); fi
q() { echo "$(date -Is) $*"; }

declare -A TRAIN=([0]=s0r2 [1]=s1 [2]=s2)
mkdir -p results
../smoke/memwatch.sh "results/queue-$(date +%Y%m%d)-mem.csv" 2 30 &
MW=$!
trap 'pkill -P $MW 2> /dev/null; kill $MW 2> /dev/null' EXIT

done_ok() {  # a finished run of this name with exit_code 0
  python3 - "$1" <<'EOF'
import json, sys
from pathlib import Path
name = sys.argv[1]
for d in Path("results").glob(f"*-{name}"):
    m = d / "run_meta.json"
    if d.name.split("-", 1)[1] == name and m.exists() and json.loads(m.read_text()).get("exit_code") == 0:
        print(d.name); sys.exit(0)
sys.exit(1)
EOF
}

job() {  # job <mode> <name> [overrides...]
  local mode=$1 name=$2 prev rc
  shift 2
  if prev=$(done_ok "$name"); then q "skip $mode $name (done: $prev)"; return 0; fi
  q "start $mode $name"
  ./run.sh "$mode" "$name" "$@"
  rc=$?
  q "end $mode $name exit=$rc"
  if [ $rc -ne 0 ]; then q "queue stopped at $mode $name (exit $rc)"; exit $rc; fi
}

for s in "${SEEDS[@]}"; do
  job train "${TRAIN[$s]}" runner.max_steps=60 runner.save_interval=10 env.train.seed="$s" actor.seed="$s"
  job eval "s${s}-u60" \
    runner.ckpt_path="/data/runs/rt-${TRAIN[$s]}/libero_spatial_grpo_evo1/checkpoints/global_step_60/actor/model_state_dict/full_weights.pt"
done
q "queue done"
