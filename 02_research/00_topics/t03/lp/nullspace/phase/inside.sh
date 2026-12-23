#!/usr/bin/env bash
# Copy of ../inside.sh for README.md section 3 (called by run_eval.sh here); only the shim path,
# the check script, the condition variable and the run name differ. Section 2 text: the A evaluation path
# of ../inside.sh (LP_INITSTATE=1, 350 steps, trial 0) on the 350 Robot Initial States tasks
# only, with shim/ first on PYTHONPATH (it loads ../initshim, which loads /smoke/pyshim).
#   inside.sh eval  <name>   GPU: Evo-1 SFT, 16 envs x 22 rollout epochs = 352 episodes
#   inside.sh check <name>   CPU: shimcheck.py on the same resolved config (no policy)
# LP_NULLSPACE=0 is condition N, 1 is condition U. ../inside.sh is not changed.
set -euo pipefail
MODE=$1; NAME=$2; shift 2
case "${LP_PHASE:-}:${LP_NULLSPACE:-}" in N:0|U:1|S:0|P:1) ;; *) echo "bad LP_PHASE/LP_NULLSPACE" >&2; exit 2 ;; esac
STEPS=350

ln -sfn /lp_vol/assets /lp_assets   # target of the liberoplus assets symlink in the image
source /opt/venv/evo1/bin/activate
export EMBODIED_PATH=/data/RLinf/examples/embodiment
export PYTHONPATH=/lp/nullspace/phase/shim:/smoke/pyshim:/data/RLinf:${PYTHONPATH:-}
export ROBOT_PLATFORM=LIBERO LIBERO_TYPE=plus HYDRA_FULL_ERROR=1 TOKENIZERS_PARALLELISM=false
unset LIBERO_SUFFIX LIBERO_PERTURBATION   # default mode: each task's own perturbed BDDL

trap 'chown -R "${HOST_UID:-0}:${HOST_GID:-0}" /out' EXIT
RUN=/data/runs/lp-ns-phase-$NAME
mkdir -p "$RUN"
ROBOT_IDS=$(python -I - /lp/spatial_categories.csv <<'EOF'
import csv, sys
ids = [int(r["task_id"]) for r in csv.DictReader(open(sys.argv[1])) if r["category"] == "Robot Initial States"]
assert len(ids) == 350, len(ids)
print("[" + ",".join(map(str, ids)) + "]")
EOF
)
SRC=/data/RLinf/evaluations/eval_embodied_agent.py
CFG=(--config-path /data/RLinf/evaluations/libero/ --config-name libero_spatial_evo1_eval)
OV=(
  # ../inside.sh, unchanged except the task set and the number of rollout epochs.
  "runner.logger.log_path=$RUN"
  "rollout.model.model_path=/data/models/Evo1_LIBERO" "+rollout.model.evo1.vlm_name=/data/models/InternVL3-1B"
  # The shim orders the filtered pool trial 0 first, so 16 x 22 = 352 episodes cover trial
  # 0 of the 350 tasks (and trial 1 of two, which parse.py drops).
  "+env.eval.task_id_filter=$ROBOT_IDS"
  "env.eval.total_num_envs=16" "env.eval.rollout_epoch=22"
  "env.eval.max_episode_steps=$STEPS" "env.eval.max_steps_per_rollout_epoch=$STEPS"
  "env.eval.video_cfg.save_video=False"
)

cd /data/RLinf
python "$SRC" "${CFG[@]}" "${OV[@]}" "$@" --cfg job --resolve > /out/config_resolved.yaml 2> /out/config_resolve.err

if [ "$MODE" = check ]; then
  python /lp/nullspace/phase/shimcheck.py run /out/config_resolved.yaml /out/check.json 4 > /out/check.log 2>&1
  exit $?
fi

python "$SRC" "${CFG[@]}" "${OV[@]}" "$@" > /out/eval.log 2>&1 &
PY=$!

# Same watchdog as ../inside.sh.
FATAL='OutOfMemoryError|ActorDiedError|RayActorError|RuntimeError: \[t03 pyshim\]'
(
  while sleep 30; do
    if grep -qaE "$FATAL" /out/eval.log; then
      grep -aE "$FATAL" /out/eval.log | head -3 > /out/watchdog_stop.txt
      kill -TERM "$PY" 2> /dev/null; sleep 30; kill -KILL "$PY" 2> /dev/null
      break
    fi
  done
) &
WATCH=$!

set +e
wait "$PY"; STATUS=$?
set -e
kill "$WATCH" 2> /dev/null || true
python -I /lp/parse.py /out/eval.log /out "$STEPS" /lp/spatial_categories.csv || true
exit "$STATUS"
