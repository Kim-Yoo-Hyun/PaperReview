#!/usr/bin/env bash
# Runs inside the pinned RLinf image (called by run.sh). Only the overrides
# listed here and passed on the command line differ from RLinf v0.4 configs.
set -euo pipefail
MODE=$1; NAME=$2; shift 2

source /opt/venv/evo1/bin/activate
export EMBODIED_PATH=/data/RLinf/examples/embodiment
# /smoke/pyshim/sitecustomize.py: runtime patches (flash_attn hidden, eager attention
# matched to flash-attn masking, uint8 replay images, frozen VLM under no_grad in
# replay). See the comments there.
export PYTHONPATH=/smoke/pyshim:/data/RLinf:${PYTHONPATH:-}
export ROBOT_PLATFORM=LIBERO LIBERO_TYPE=standard HYDRA_FULL_ERROR=1 TOKENIZERS_PARALLELISM=false

trap 'chown -R "${HOST_UID:-0}:${HOST_GID:-0}" /out' EXIT
RUN=/data/runs/$NAME
mkdir -p "$RUN"
MODEL=/data/models/Evo1_LIBERO
VLM=/data/models/InternVL3-1B

if [ "$MODE" = train ]; then
  SRC=$EMBODIED_PATH/train_embodied_agent.py
  CFG=(--config-path "$EMBODIED_PATH/config/" --config-name libero_spatial_grpo_evo1)
  OV=(
    "runner.logger.log_path=$RUN"
    "actor.model.model_path=$MODEL" "rollout.model.model_path=$MODEL"
    "+actor.model.evo1.vlm_name=$VLM"
    # 1 GPU, 62 GB host RAM (README "단일 GPU로 바꾼 것"):
    # 128 episodes per update = 8 envs (1 group of 8) x 16 rollout epochs.
    # The official 512 (64 envs x 8) does not fit: each LIBERO env process takes
    # ~2.2 GB RSS and 16 envs ran out of RAM at the training phase.
    "env.train.total_num_envs=8" "env.train.rollout_epoch=16"
    # 3200 samples per update (128 x 25 chunks); 320 divides it (10 optimizer
    # steps per update epoch). Micro batch stays at the official 16; it fits once
    # the frozen VLM runs under no_grad in replay (pyshim item 4).
    "actor.global_batch_size=320"
    # Free the rollout model and its CUDA cache while the actor trains.
    "rollout.enable_offload=True"
    # Training-rollout videos (official default on) are buffered in the env
    # worker (9.9 GB over 16 rollout epochs) and ran the host out of RAM after
    # the rollout (20261207-timing-train9). Logging only.
    "env.train.video_cfg.save_video=False"
    # Per-task evaluation is done separately on saved checkpoints (run.sh eval).
    "runner.val_check_interval=-1"
  )
elif [ "$MODE" = eval ]; then
  SRC=/data/RLinf/evaluations/eval_embodied_agent.py
  CFG=(--config-path /data/RLinf/evaluations/libero/ --config-name libero_spatial_evo1_eval)
  OV=(
    "runner.logger.log_path=$RUN"
    "rollout.model.model_path=$MODEL" "+rollout.model.evo1.vlm_name=$VLM"
    # All 500 fixed initial states once: 20 envs x 25 rollout epochs.
    # (50 envs ran out of host RAM.)
    "env.eval.total_num_envs=20" "env.eval.rollout_epoch=25"
    "env.eval.video_cfg.save_video=False"
  )
else
  echo "unknown mode $MODE" >&2; exit 2
fi

cd /data/RLinf
python "$SRC" "${CFG[@]}" "${OV[@]}" "$@" --cfg job --resolve > /out/config_resolved.yaml
python "$SRC" "${CFG[@]}" "${OV[@]}" "$@" > /out/$MODE.log 2>&1 &
PY=$!

# Watchdog: after a Ray OOM kill the driver can wait forever (20261207-timing-train1
# hung ~5 h holding RAM and GPU). Stop the driver when the log shows a fatal error;
# the container then exits.
FATAL='OutOfMemoryError|ActorDiedError|RayActorError|RuntimeError: \[t03 pyshim\]'
(
  while sleep 30; do
    if grep -qaE "$FATAL" /out/$MODE.log; then
      grep -aE "$FATAL" /out/$MODE.log | head -3 > /out/watchdog_stop.txt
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

if [ "$MODE" = eval ]; then
  python -I /smoke/parse_eval.py /out/$MODE.log /out
fi
exit "$STATUS"
