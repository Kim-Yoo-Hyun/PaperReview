#!/usr/bin/env bash
# Runs inside t03-lp:0.1.5 (called by run.sh; eval goes to ../lp/inside.sh instead).
# train:    the stage 1' training command (../smoke/inside.sh train; its overrides are
#           copied below unchanged) on the LIBERO-Plus path with the saved initial state
#           restored, the scene setup of the sp350-init evaluation (../lp/inside.sh).
# cpucheck: resolve the same training config, then ../lp/check1.py on its env.train
#           section (one group of 8 envs, two training resets) and check the group shares
#           one task, one BDDL, one prompt and one object layout in both resets.
set -euo pipefail
MODE=$1; NAME=$2; shift 2

ln -sfn /lp_vol/assets /lp_assets   # target of the liberoplus assets symlink in the image
source /opt/venv/evo1/bin/activate
export EMBODIED_PATH=/data/RLinf/examples/embodiment
# initshim/ loads /smoke/pyshim itself (every stage 1' patch), then restores the saved
# initial state of the (task, trial) in the plus path.
export PYTHONPATH=/lp/initshim:/smoke/pyshim:/data/RLinf:${PYTHONPATH:-}
export ROBOT_PLATFORM=LIBERO LIBERO_TYPE=plus HYDRA_FULL_ERROR=1 TOKENIZERS_PARALLELISM=false
unset LIBERO_SUFFIX LIBERO_PERTURBATION   # default mode: each task's own perturbed BDDL

trap 'chown -R "${HOST_UID:-0}:${HOST_GID:-0}" /out' EXIT
RUN=/data/runs/rt-$NAME
MODEL=/data/models/Evo1_LIBERO
VLM=/data/models/InternVL3-1B

SRC=$EMBODIED_PATH/train_embodied_agent.py
CFG=(--config-path "$EMBODIED_PATH/config/" --config-name libero_spatial_grpo_evo1)
OV=(
  # ../smoke/inside.sh train, unchanged (reasons there and in ../smoke/README.md).
  "runner.logger.log_path=$RUN"
  "actor.model.model_path=$MODEL" "rollout.model.model_path=$MODEL"
  "+actor.model.evo1.vlm_name=$VLM"
  "env.train.total_num_envs=8" "env.train.rollout_epoch=16"
  "actor.global_batch_size=320"
  "rollout.enable_offload=True"
  "env.train.video_cfg.save_video=False"
  "runner.val_check_interval=-1"
)

cd /data/RLinf
python "$SRC" "${CFG[@]}" "${OV[@]}" "$@" --cfg job --resolve > /out/config_resolved.yaml 2> /out/config_resolve.err

if [ "$MODE" = cpucheck ]; then
  set +e
  python /lp/check1.py /out/config_resolved.yaml /out/check1.json none > /out/check1.log 2>&1
  STATUS=$?
  set -e
  [ "$STATUS" = 0 ] || exit "$STATUS"
  # Pass: in both resets the 8 envs got one task, one BDDL file and one prompt, every
  # object position agrees to 0.1 mm (check1.py rounds to 0.1 mm), the two resets drew
  # different reset state ids, and the initshim restore line is in the log.
  python - /out/check1.json /out/check1.log > /out/cpucheck.txt <<'EOF'
import json, sys
d = json.load(open(sys.argv[1]))
log = open(sys.argv[2], errors="replace").read()
ok = d["group_size"] == 8 and len(d["rounds"]) == 2
for s in d["summary"]:
    worst = max(s["object_spread_m"].values(), default=None)
    good = (s["distinct_tasks"] == s["distinct_bddl"] == s["distinct_prompts"] == 1
            and worst is not None and worst == 0.0)
    print(f"round {s['round']}: tasks {s['distinct_tasks']} bddl {s['distinct_bddl']} "
          f"prompts {s['distinct_prompts']} max object spread {worst} m -> {'ok' if good else 'FAIL'}")
    ok &= good
ids = [r["reset_state_ids"][0] for r in d["rounds"]]
print(f"reset state ids per round: {ids} (task {[r['task_names'][0] for r in d['rounds']]})")
ok &= ids[0] != ids[1]
restored = "[t03 lp initshim] plus: saved initial state restored after reset" in log
print(f"initshim restore line in log: {restored}")
ok &= restored
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
EOF
  exit $?
fi

mkdir -p "$RUN"
python "$SRC" "${CFG[@]}" "${OV[@]}" "$@" > /out/train.log 2>&1 &
PY=$!

# Same watchdog as ../smoke/inside.sh.
FATAL='OutOfMemoryError|ActorDiedError|RayActorError|RuntimeError: \[t03 pyshim\]'
(
  while sleep 30; do
    if grep -qaE "$FATAL" /out/train.log; then
      grep -aE "$FATAL" /out/train.log | head -3 > /out/watchdog_stop.txt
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
# The restore must have run in the training env workers too.
if ! grep -qa "\[t03 lp initshim\] plus: saved initial state restored after reset" /out/train.log; then
  echo "initshim restore line missing from train.log" > /out/initshim_missing.txt
  [ "$STATUS" != 0 ] || STATUS=3
fi
exit "$STATUS"
