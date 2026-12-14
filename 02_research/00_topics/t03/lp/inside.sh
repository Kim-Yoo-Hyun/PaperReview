#!/usr/bin/env bash
# Runs inside t03-lp:0.1.5 (called by run.sh). Same eval entry, model and pyshim as the t03
# stage 1' evaluations (../smoke/inside.sh eval); what differs is listed in OV and README.md.
set -euo pipefail
NAME=$1; STEPS=$2; shift 2

ln -sfn /lp_vol/assets /lp_assets   # target of the liberoplus assets symlink in the image
source /opt/venv/evo1/bin/activate
export EMBODIED_PATH=/data/RLinf/examples/embodiment
export PYTHONPATH=/smoke/pyshim:/data/RLinf:${PYTHONPATH:-}
# LP_INITSTATE=1: restore each task's saved initial state in the plus path (initshim/, which
# loads /smoke/pyshim itself). Default 0 = the path sp658/sp350 used.
if [ "${LP_INITSTATE:-0}" = 1 ]; then export PYTHONPATH=/lp/initshim:$PYTHONPATH; fi
export ROBOT_PLATFORM=LIBERO LIBERO_TYPE=plus HYDRA_FULL_ERROR=1 TOKENIZERS_PARALLELISM=false
unset LIBERO_SUFFIX LIBERO_PERTURBATION   # default mode: each task's own perturbed BDDL

trap 'chown -R "${HOST_UID:-0}:${HOST_GID:-0}" /out' EXIT
RUN=/data/runs/lp-$NAME
mkdir -p "$RUN"
SRC=/data/RLinf/evaluations/eval_embodied_agent.py
CFG=(--config-path /data/RLinf/evaluations/libero/ --config-name libero_spatial_evo1_eval)
OV=(
  "runner.logger.log_path=$RUN"
  "rollout.model.model_path=/data/models/Evo1_LIBERO" "+rollout.model.evo1.vlm_name=/data/models/InternVL3-1B"
  # Trial 0 of all 2,402 LIBERO-Plus Spatial tasks: the eval pool lists trial 0 of every
  # task first, so 16 envs x 151 rollout epochs = 2,416 episodes cover them (parse.py keeps
  # trial 0 only). 16 envs, not 20: a LIBERO-Plus env process took ~2.4-2.5 GiB RSS in
  # check 1 (results/20261211-check1), against ~2.2 GiB for standard LIBERO.
  "env.eval.total_num_envs=16" "env.eval.rollout_epoch=151"
  # Step budget: 658 (47 chunks of 14, nearest to Evo-1's official 660) or 350 (t03).
  "env.eval.max_episode_steps=$STEPS" "env.eval.max_steps_per_rollout_epoch=$STEPS"
  "env.eval.video_cfg.save_video=False"
)

cd /data/RLinf
python "$SRC" "${CFG[@]}" "${OV[@]}" "$@" --cfg job --resolve > /out/config_resolved.yaml 2> /out/config_resolve.err
python "$SRC" "${CFG[@]}" "${OV[@]}" "$@" > /out/eval.log 2>&1 &
PY=$!

# Same watchdog as ../smoke/inside.sh.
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
