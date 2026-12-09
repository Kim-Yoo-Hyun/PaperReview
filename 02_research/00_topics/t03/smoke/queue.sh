#!/usr/bin/env bash
# t03 stage 1' queue (host side): the pre-registered schedule, stopped at the
# first failure.
#
#   queue.sh [seed ...]          default: 0 1 2
#
# Per seed: train TRAIN[seed] (60 updates, checkpoint every 10), then evaluate the
# checkpoints of updates 10..60 as s<seed>-u<N>, the names analysis/judge.py reads.
# The SFT baseline evaluations (sft-a, sft-b) finished on 20261207 (exit 0) and
# are not repeated. A training name is never reused, because /data/runs/<name>
# keeps the tensorboard, metrics.log (appended to) and checkpoints of a failed try:
#   s<seed>   failed 20261207 (all seeds, before the first checkpoint)
#   s1r2      failed 20261209 at update 30 (checkpoints 10 and 20 kept, unused)
#
# - A job is skipped when a results/<date>-<name>/run_meta.json with exit_code 0
#   exists, so a queue restarted after a fix resumes where it stopped.
# - Any other outcome (exit != 0, no run_meta.json) stops the queue. The 20261207
#   queue kept going and ran 18 evaluations of checkpoints that never existed.
# - memwatch.sh logs host RAM and GPU memory next to the queue log.
#
# Start detached so the queue outlives the launching shell, e.g.
#   setsid nohup ./queue.sh > results/queue-$(date +%Y%m%d).log 2>&1 < /dev/null &
set -u
cd "$(dirname "${BASH_SOURCE[0]}")"
if [ $# -gt 0 ]; then SEEDS=("$@"); else SEEDS=(0 1 2); fi
q() { echo "$(date -Is) $*"; }

declare -A TRAIN=([0]=s0r2 [1]=s1r3 [2]=s2r2)
./memwatch.sh "results/queue-$(date +%Y%m%d)-mem.csv" 2 30 &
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
  for u in 10 20 30 40 50 60; do
    job eval "s${s}-u${u}" \
      runner.ckpt_path="/data/runs/${TRAIN[$s]}/libero_spatial_grpo_evo1/checkpoints/global_step_${u}/actor/model_state_dict/full_weights.pt"
  done
done
q "queue done"
