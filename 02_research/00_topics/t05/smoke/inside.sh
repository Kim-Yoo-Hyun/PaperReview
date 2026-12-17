#!/usr/bin/env bash
# Runs inside the t05 image; run.sh starts it. Usage: inside.sh <step> <run-name> [args...]
#   test     unit tests (numpy only)
#   render   render.py --data-root /data/libero --out /derived/render <args>
#   plan     the same with --plan-shifts (stage R: draw and check s_j, no images; CPU, OSMesa)
#   convert  convert.py <args>
#   train    lerobot-train: SmolVLA from the VLM weights (LeRobot LIBERO recipe) on one dataset.
#            args: <dataset name under /derived/lerobot> <seed> [extra lerobot-train args]
#   eval     eval.py --out /out <args>
#   analyze  analyze.py --out /out <args>
#   layout   layout_spread.py: object start positions of demos and eval init states (CPU, OSMesa)
set -euo pipefail
trap 'chown -R "$HOST_UID:$HOST_GID" /out' EXIT
STEP=$1; NAME=$2; shift 2
cd /smoke
python -c 'import importlib.metadata as m; print({p: m.version(p) for p in ("lerobot", "torch", "rlinf-libero", "robosuite", "mujoco")})'

# Fixed training settings, the same for every condition. Change only before the first stage-A
# training run and write the reason in smoke/README.md.
STEPS=30000      # = SmolVLA's default scheduler_decay_steps, so the cosine decay finishes
BATCH=32
SAVE_FREQ=10000
WORKERS=16       # data loading only; 8 -> 16 cut 0.56 to 0.36 s/step (2026-12-14 speed runs, GPU was waiting on data)

case $STEP in
  test)    python -B -m unittest test_offset test_analyze -v ;;
  render)  python -B render.py --data-root /data/libero --out /derived/render --summary-copy /out/summary.json "$@" ;;
  plan)    MUJOCO_GL=osmesa PYOPENGL_PLATFORM=osmesa python -B render.py --data-root /data/libero --out /derived/render \
             --summary-copy /out/summary.json --plan-shifts "$@" ;;
  convert) python -B convert.py "$@" ;;
  train)
    DATA=$1; SEED=$2; shift 2
    lerobot-train \
      --policy.type=smolvla --policy.load_vlm_weights=true --policy.push_to_hub=false --policy.device=cuda \
      --dataset.repo_id="t05/$DATA" --dataset.root="/derived/lerobot/$DATA" \
      --output_dir="/derived/train/$NAME" --job_name="$NAME" --seed="$SEED" \
      --steps=$STEPS --batch_size=$BATCH --save_freq=$SAVE_FREQ --log_freq=100 --num_workers=$WORKERS \
      --eval_freq=0 --wandb.enable=false "$@"
    cp "/derived/train/$NAME/checkpoints/last/pretrained_model/config.json" /out/policy_config.json
    cp "/derived/train/$NAME/checkpoints/last/pretrained_model/train_config.json" /out/train_config.json
    sha256sum "/derived/train/$NAME/checkpoints/last/pretrained_model/model.safetensors" > /out/model_sha256.txt
    ;;
  eval)    python -B eval.py --out /out "$@" ;;
  analyze) python -B analyze.py --out /out "$@" ;;
  layout)  MUJOCO_GL=osmesa PYOPENGL_PLATFORM=osmesa python -B layout_spread.py ;;
  *) echo "unknown step $STEP" >&2; exit 2 ;;
esac
