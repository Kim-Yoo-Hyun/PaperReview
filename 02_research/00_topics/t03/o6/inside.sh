#!/usr/bin/env bash
# Runs inside the pinned RLinf image (called by run.sh). The training and eval
# overrides are those of ../smoke/inside.sh; only the lines marked O6 differ.
set -euo pipefail
MODE=$1; NAME=$2; shift 2

source /opt/venv/evo1/bin/activate
export EMBODIED_PATH=/data/RLinf/examples/embodiment
# /o6/pyshim/sitecustomize.py loads the smoke shim unchanged, then adds the O6
# patches selected by the O6_* variables below.
export PYTHONPATH=/o6/pyshim:/data/RLinf:${PYTHONPATH:-}
export ROBOT_PLATFORM=LIBERO LIBERO_TYPE=standard HYDRA_FULL_ERROR=1 TOKENIZERS_PARALLELISM=false
export O6_OUT=/out

trap 'chown -R "${HOST_UID:-0}:${HOST_GID:-0}" /out' EXIT

if [ "$MODE" = moved ]; then
  python -I /o6/moved.py --runs /data/runs --seeds 0 1 2 --out /out/moved.json > /out/moved.log 2>&1
  exit $?
fi

# The O6 patches replace RLinf function bodies; they were written against these files.
sha256sum -c - <<'EOF'
266f9b8f3d1c682c2d12066e24155aa7126b1f241287f4914921ce67682167a6  /data/RLinf/rlinf/models/embodiment/evo1/evo1_action_model.py
2c49b7b3e42cd7e7ff8a9bc8c03e28b9ca1e518a7e101d6d82318102d3a930d4  /data/RLinf/rlinf/models/embodiment/evo1/evo1_rl_head.py
9b8abf1f6ca0f90cbf2ee6969bb6969033d465ebb6765ce7aa405e807bf29d76  /data/RLinf/rlinf/workers/actor/embodied_fsdp_actor_worker.py
EOF

RUN=/data/runs/o6-$NAME
mkdir -p "$RUN"
MODEL=/data/models/Evo1_LIBERO
VLM=/data/models/InternVL3-1B
cd /data/RLinf

# Training run name per seed, as TRAIN in ../smoke/queue.sh (an unknown seed fails under set -u).
declare -A TRAIN=([0]=s0r2 [1]=s1r3 [2]=s2r2)
CK=/data/runs/{R}/libero_spatial_grpo_evo1/checkpoints/global_step_{U}/actor/model_state_dict/full_weights.pt
ckpt() { local c=${CK//\{R\}/${TRAIN[$1]}}; echo "${c//\{U\}/$2}"; }
has_steps() { case " $* " in *" runner.max_steps="*) return 0 ;; *) return 1 ;; esac; }

if [ "$MODE" = kl ] || [ "$MODE" = grad ] || [ "$MODE" = test ]; then
  # O6: task id of each prompt, from the suite the env uses.
  python - > /out/tasks.json <<'PY'
import json
from rlinf.envs.sim.libero.utils import get_benchmark_overridden
suite = get_benchmark_overridden("libero_spatial")()
lang = [suite.get_task(i).language for i in range(suite.get_num_tasks())]
assert len(set(lang)) == len(lang) == 10, lang
print(json.dumps({"suite": "libero_spatial", "language_to_task": {s: i for i, s in enumerate(lang)}}, indent=2))
PY
  SRC=$EMBODIED_PATH/train_embodied_agent.py
  CFG=(--config-path "$EMBODIED_PATH/config/" --config-name libero_spatial_grpo_evo1)
  OV=(
    "runner.logger.log_path=$RUN"
    "actor.model.model_path=$MODEL" "rollout.model.model_path=$MODEL"
    "+actor.model.evo1.vlm_name=$VLM"
    "env.train.total_num_envs=8" "env.train.rollout_epoch=16"
    "actor.global_batch_size=320"
    "rollout.enable_offload=True"
    "env.train.video_cfg.save_video=False"
    "runner.val_check_interval=-1"
    # O6: initial-state and actor seed outside the training seeds 0-2; no checkpoint.
    "env.train.seed=1000" "actor.seed=1000"
    "runner.save_interval=-1"
  )
  export O6_SKETCH_DIM=262144 O6_MICRO=8
  if [ "$MODE" = kl ]; then
    # (e): rollouts of the SFT policy with KL to every saved checkpoint; no training.
    export O6_KL=1 O6_NOTRAIN=1 O6_KL_SEEDS="0 1 2"
    has_steps "$@" || OV+=("runner.max_steps=4")
  elif [ "$MODE" = test ]; then
    # 2-update check of every O6 patch: start at s0 u10 (KL heads see u10 as the
    # running policy), switch the actor to s0 u20 after update 1.
    export O6_KL=1 O6_GRAD=1 O6_KL_SEEDS="0 1 2" O6_SEG_UPDATES=1 O6_FIRST_LABEL=s0u10
    export O6_NEXT_CKPTS="$(ckpt 0 20)"
    OV+=("runner.ckpt_path=$(ckpt 0 10)")
    has_steps "$@" || OV+=("runner.max_steps=2")
  else
    # (b)(c): window [N-20, N) before collapse onset N, 8 updates split evenly over
    # its checkpoints. Name: grad-n10 (SFT only) or grad-s<seed>-n<N>.
    export O6_GRAD=1
    if [[ $NAME =~ ^grad-n10$ ]]; then
      export O6_FIRST_LABEL=u0 O6_SEG_UPDATES=0
    elif [[ $NAME =~ ^grad-s([0-2])-n([2-6]0)$ ]]; then
      S=${BASH_REMATCH[1]}; N=${BASH_REMATCH[2]}; A=$((N - 20)); B=$((N - 10))
      export O6_FIRST_LABEL=u$A O6_SEG_UPDATES=4 O6_NEXT_CKPTS="$(ckpt "$S" "$B")"
      [ "$A" -gt 0 ] && OV+=("runner.ckpt_path=$(ckpt "$S" "$A")")
    else
      echo "grad run name must be grad-n10 or grad-s<0-2>-n<20..60>: $NAME" >&2; exit 2
    fi
    has_steps "$@" || OV+=("runner.max_steps=8")
  fi
elif [ "$MODE" = sde-eval ]; then
  # O6: actions from the training sampler (one stochastic denoising step).
  export O6_SDE_EVAL=1 O6_EXPECT_NOISE=0.5 O6_EXPECT_STEPS=8
  SRC=/data/RLinf/evaluations/eval_embodied_agent.py
  CFG=(--config-path /data/RLinf/evaluations/libero/ --config-name libero_spatial_evo1_eval)
  OV=(
    "runner.logger.log_path=$RUN"
    "rollout.model.model_path=$MODEL" "+rollout.model.evo1.vlm_name=$VLM"
    "env.eval.total_num_envs=20" "env.eval.rollout_epoch=25"
    "env.eval.video_cfg.save_video=False"
  )
else
  echo "unknown mode $MODE" >&2; exit 2
fi

python "$SRC" "${CFG[@]}" "${OV[@]}" "$@" --cfg job --resolve > /out/config_resolved.yaml
python "$SRC" "${CFG[@]}" "${OV[@]}" "$@" > /out/$MODE.log 2>&1 &
PY=$!

# Watchdog as in ../smoke/inside.sh. O6 patch errors carry the same "[t03 pyshim]" tag.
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

if [ "$MODE" = sde-eval ]; then
  python -I /smoke/parse_eval.py /out/$MODE.log /out
fi
exit "$STATUS"
