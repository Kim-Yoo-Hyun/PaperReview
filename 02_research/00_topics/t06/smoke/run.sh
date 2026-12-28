#!/usr/bin/env bash
# t06 stage 0 host-side runner: one policy server (or none for replay) and one SIMPLE simulator on the
# same RTX 5090, with memory samples, then run_meta.json. Nothing is installed on the host.
#
#   run.sh psi0|pi05|act <name> <dr-level-0|1|2|hard> <first episode> <number of episodes>
#   run.sh replay        <name> <demo archive, e.g. 2026-11-12> <first episode> <number of episodes>
#   run.sh scenes        <name> <demo archive> 0 <number>      new L2 scenes with the authors' generator
#   run.sh psi0|pi05|act <name> <level> <first> <n> sim|wall [on-query|always]     stage 1, through sim_eval.py
#   run.sh demo          <name> <demo archive> <first> <n> sim [on-query|always]   stage 1, demonstration as the policy
#   run.sh settle        <name> dr-level-2@new <first> <n> sim on-query gap        stage 3, no policy, stops at its first image
#   8th argument: render subframes after a gap (a number, or gap); 9th: <demo>:<n,n,..> replay one demo with several values, or -
#   10th: seed of the Psi0 server (the authors' script always starts with 42), or n<seed>: the policy's noise restarts at every
#         episode from 1000 x seed + 100 x level + scene (Psi0 and pi0.5, stage 2)
#   <first episode> may be a list of scenes a,b,.. (then <number> is its length)
#   <kind>:<task> another task: demo, and G1WholebodyOpenTrashCanTeleop-v0 for psi0 (official) and pi05 (third-party weights); <level>@april robot start from the April demos (starts_april.json); <archive>@oldspawn; dr-level-2@new scenes of results/stage3/scenes.json
#
# Volumes: t06-official (weights, demos, eval scenes; read-only), t06-src (SIMPLE cb29f05, Psi0 e449f77;
# read-only), t06-simple-data (simulator assets), t06-cache (processor files, pi0.5 constants),
# t06-kit / t06-ov / t06-nv / t06-warp (Isaac Sim caches), t06-runs (outputs, copied to results/).
set -uo pipefail
SM=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)
KIND=${1:?kind}; NAME=${2:?name}; SET=${3:?level or archive}; FIRST=${4:?first}; N=${5:?number}; CLOCK=${6:-}; RENDER=${7:-on-query}; SUB=${8:-}; SAME=${9:-}; SEED=${10:-}
T=G1WholebodyLocomotionPickBetweenTablesTeleop-v0; [ "${KIND#*:}" != "$KIND" ] && T=${KIND#*:}; KIND=${KIND%%:*}; low=${T,,}
VAR=; [ "${SET#*@}" != "$SET" ] && VAR=${SET#*@}; LEVEL=${SET%%@*}; [ "$SAME" = - ] && SAME=
SCENES=; case $FIRST in *,*) SCENES=$FIRST; FIRST=0 ;; esac
NOISE=; [ "${SEED#n}" != "$SEED" ] && { NOISE=$((1000 * ${SEED#n} + 100 * ${LEVEL##*-})); SEED=; }
SIM_IMG=simple:20261027; RUN="$(date +%Y%m%d)-$KIND-$NAME"; OUT="$SM/results/$RUN"
SRV="t06-srv-$KIND-$NAME"; SIM="t06-sim-$KIND-$NAME"
[ -e "$OUT" ] && { echo "exists: $OUT" >&2; exit 2; }
if "${D[@]}" ps --format '{{.Names}}' | grep -q '^t06-\(srv\|sim\)-'; then echo "another t06 run is active" >&2; exit 2; fi
mkdir -p "$OUT"
vol() { echo --mount "type=volume,src=$1,dst=$2${3:+,$3}"; }
mark() { echo "$(date +%s.%N | cut -c1-14) $*" >> "$OUT/phases.txt"; }

# samples every 1 s: whole GPU, and every compute process; host RAM (kills only this run above 55 GiB)
sampler() {
  echo "time,gpu_mib,gpu_util,host_ram_gib,processes" > "$OUT/mem.csv"
  while [ ! -e "$OUT/.stop" ]; do
    used=$(awk '/^MemTotal:/{t=$2} /^MemAvailable:/{a=$2} END{printf "%.2f",(t-a)/1048576}' /proc/meminfo)
    echo "$(date +%s),$(nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader,nounits | tr -d ' '),$used,$(nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader,nounits | tr -d ' ' | tr ',' ':' | paste -sd';')" >> "$OUT/mem.csv"
    if awk -v u="$used" 'BEGIN{exit !(u>55)}'; then echo "host RAM $used GiB: stopping this run" >> "$OUT/phases.txt"; "${D[@]}" kill "$SIM" "$SRV" >/dev/null 2>&1; fi
    sleep 1
  done
}
sampler & SAMPLER=$!
mark start; START=$(date +%s); ISO=$(date -Iseconds)

NET=(); PORT=22085; SRV_IMG=none; SRV_CMD=()
PY=/workspace/.venv-psi/bin/python; P0=/pinned/Psi0
W0=b64.gpus4.2604081126; W5=/official/weights/openpi-05/$T/40000
[ $T = G1WholebodyOpenTrashCanTeleop-v0 ] && { W0=b128.gpus8.2605291607; W5=/official/thirdparty/ErvinZzz/pi05/OTC/model; }
case $KIND in
  psi0) SRV_IMG=psi:sm120
    SRV_CMD=($PY $P0/src/psi/deploy/serve_psi0_simple.py --host 0.0.0.0 --port $PORT --policy=psi0
      --run-dir=/official/weights/psi0/simple-checkpoints/$low.simple.flow1000.cosine.lr1.0e-04.$W0 --ckpt-step=40000 --action-exec-horizon=24 --rtc) ;;
  act) SRV_IMG=psi:sm120
    SRV_CMD=($PY $P0/src/act/deploy/act_g1_serve_simple.py --host=0.0.0.0 --port=$PORT --policy=act
      --run-dir=/official/weights/act/act-g1-simple/$low.g1.cosine.lr1.0e-04.b128.gpus4.2604150549 --ckpt-step=40000) ;;
  pi05) SRV_IMG=t06-openpi:0.1; PORT=9000; PY=/workspace/.venv-openpi/bin/python
    SRV_CMD=($PY $P0/src/openpi/deploy/serve_policy.py --port=$PORT policy:checkpoint --policy.config=$T --policy.dir=$W5)
    [ -n "$NOISE" ] && SRV_CMD=($PY /smoke/serve_pi05.py "${SRV_CMD[@]:1}") ;;
  replay|scenes|demo|settle) ;;
  *) echo "unknown kind" >&2; exit 2 ;;
esac

[ -n "$NOISE" ] && [ $KIND = psi0 ] && SEED=42
[ -n "$SEED" ] && { [ $KIND = psi0 ] || { echo "seed: Psi0 only" >&2; exit 2; }; SRV_CMD=($PY /smoke/serve_seed.py $SEED "${SRV_CMD[@]:1}"); }

EXIT=0
SERVED=0; case $KIND in psi0|pi05|act) SERVED=1 ;; esac
if [ $SERVED = 1 ]; then
  "${D[@]}" run -d --name "$SRV" --gpus all --shm-size 8g --memory 24g --workdir /cache $(vol t06-official /official readonly) \
    $(vol t06-src /pinned readonly) $(vol t06-cache /cache) --mount "type=bind,src=$SM,dst=/smoke,readonly" -e HF_HOME=/cache/hf -e HF_HUB_OFFLINE=1 -e PSI_HOME=/cache/psi_home \
    -e PYTHONPATH=$P0/src:$P0/src/openpi/openpi-client/src -e PYTHONDONTWRITEBYTECODE=1 -e TOKENIZERS_PARALLELISM=false \
    -e NO_ALBUMENTATIONS_UPDATE=1 -e OMP_NUM_THREADS=8 -e WANDB_MODE=disabled \
    --entrypoint "${SRV_CMD[0]}" $SRV_IMG "${SRV_CMD[@]:1}" > /dev/null || EXIT=90
  H=health; [ $KIND = pi05 ] && H=healthz
  for i in $(seq 600); do
    [ $EXIT != 0 ] && break
    "${D[@]}" exec "$SRV" $PY -c "import urllib.request as u;u.urlopen('http://127.0.0.1:$PORT/$H',timeout=2)" >/dev/null 2>&1 && { mark server_ready; break; }
    [ "$("${D[@]}" inspect -f '{{.State.Running}}' "$SRV")" = true ] || { EXIT=91; mark server_died; break; }
    sleep 1
  done
  NET=(--network "container:$SRV"); sleep 5
fi

case $KIND in
  replay) CMD=(replay-decoupled-wbc simple/$T --data-dir=/official/demos/$SET/$T --sim-mode=mujoco_isaac --headless --render-hz=50
      --save-dir=/runs/$RUN/out --replay-dir=/runs/$RUN/videos --no-record --success-criteria=0.4 --episode-start=$FIRST --num-episodes=$N) ;;
  scenes) CMD=(python -m simple.cli.dr_decoupled_wbc simple/$T --data-dir=/official/demos/$SET/$T --dr-level=2 --num-episodes=$N --headless --save-dir=/runs/$RUN/out) ;;
  *) R=always; [ $KIND = psi0 ] && R=on-query   # the authors' launcher uses on-query for Psi0; the other two agents do not support it
    [ -n "$CLOCK" ] && R=$RENDER
    DATA=/official/SIMPLE-eval/$T/$LEVEL; AG=$KIND; EX=()
    [ $KIND = settle ] && { AG=psi0; EX=(--settle-only); }
    [ $KIND = demo ] && { DATA=/official/demos/$LEVEL/$T; AG=psi0; EX=(--demo --images /runs/_images/$RUN); }
    [ -n "$SUB" ] && EX+=(--subframes $SUB); [ -n "$SAME" ] && EX+=(--same-demo ${SAME/:/ })
    [ -n "$NOISE" ] && EX+=(--noise-seed $NOISE); [ -n "$SCENES" ] && EX+=(--scenes $SCENES)
    case $VAR in '') ;; april) EX+=(--start /smoke/starts_april.json:$LEVEL) ;; oldspawn) EX+=(--old-spawn) ;; new) EX+=(--configs /smoke/results/stage3/scenes.json) ;; *) echo "unknown variant $VAR" >&2; exit 2 ;; esac
    ARGS=(simple/$T ${AG}_decoupled_wbc $LEVEL --host=127.0.0.1 --port=$PORT --sim-mode=mujoco_isaac --headless
      --data-format=lerobot --data-dir=$DATA --eval-dir=/runs/$RUN/out --video-dir=/runs/$RUN/videos
      --isaac-render=$R --episode-start=$FIRST --num-episodes=$N)
    if [ -n "$CLOCK" ]; then CMD=(python /smoke/sim_eval.py --clock $CLOCK "${EX[@]}" --traj /runs/_traj/$RUN -- "${ARGS[@]}")
    else CMD=(eval-decoupled-wbc "${ARGS[@]}"); fi ;;
esac
if [ $EXIT = 0 ]; then
  mark sim_start
  VENV=/workspace/simple/.venv
  "${D[@]}" run --name "$SIM" --gpus all "${NET[@]}" --shm-size 16g --memory 40g --workdir /workspace/simple \
    $(vol t06-official /official readonly) $(vol t06-src /workspace/simple/src readonly,volume-subpath=SIMPLE/src) \
    $(vol t06-src /workspace/simple/scripts readonly,volume-subpath=SIMPLE/scripts) $(vol t06-simple-data /workspace/simple/data) \
    $(vol t06-kit $VENV/lib/python3.12/site-packages/omni/cache) $(vol t06-ov /root/.cache/ov) $(vol t06-nv /root/.nv/ComputeCache) \
    $(vol t06-warp /root/.cache/warp) $(vol t06-runs /runs) --mount "type=bind,src=$SM,dst=/smoke,readonly" -e PYTHONDONTWRITEBYTECODE=1 -e OMNI_KIT_ACCEPT_EULA=Y -e MUJOCO_GL=egl \
    -e NVIDIA_DRIVER_CAPABILITIES=compute,utility,graphics --entrypoint uv $SIM_IMG run --no-sync "${CMD[@]}" > "$OUT/sim.txt" 2>&1
  EXIT=$?; mark "sim_exit $EXIT"
fi
if [ -n "$CLOCK" ] && [ $EXIT = 0 ]; then   # the simulator also exits 0 after a crash: count the finished episodes
  DONE=$("${D[@]}" run --rm --network none $(vol t06-runs /runs readonly) --entrypoint /bin/sh psi:sm120 -c "cat /runs/_traj/$RUN/episodes.jsonl 2>/dev/null | wc -l")
  [ "$DONE" = "$N" ] || { mark "episodes $DONE of $N"; echo "only $DONE of $N episodes finished" >&2; EXIT=92; }
fi
END=$(date +%s); touch "$OUT/.stop"; wait $SAMPLER; rm -f "$OUT/.stop"

[ $SERVED = 1 ] && { "${D[@]}" logs "$SRV" > "$OUT/server.txt" 2>&1; "${D[@]}" stop -t 10 "$SRV" >/dev/null 2>&1; }
"${D[@]}" inspect "$SIM" $([ $SERVED = 1 ] && echo "$SRV") > "$OUT/docker_inspect.json" 2>/dev/null
"${D[@]}" run --rm --network none $(vol t06-runs /runs readonly) --entrypoint /bin/sh psi:sm120 -c "cp /runs/_traj/$RUN/episodes.jsonl /tmp/ 2>/dev/null; [ -d /runs/$RUN ] && tar -C /runs/$RUN -cf - . \$([ -f /tmp/episodes.jsonl ] && echo '-C /tmp episodes.jsonl') || tar -cf - -T /dev/null" | tar -xf - -C "$OUT" --no-same-owner
python3 -I - "$OUT" "$ISO" "$((END-START))" "$EXIT" "$(git -C "$SM" rev-parse HEAD)" "$(git -C "$SM" status --porcelain -- . | wc -l)" \
  "$("${D[@]}" image inspect --format '{{.Id}}' $SIM_IMG)" "$([ $SRV_IMG = none ] || "${D[@]}" image inspect --format '{{.Id}}' $SRV_IMG)" \
  "$KIND" "$SET" "$FIRST" "$N" "${SRV_CMD[*]:-}" "${CMD[*]}" "$(sha256sum "$SM/../README.md" | cut -c1-16)" "$T" "$SEED" "$NOISE" "$SCENES" <<'EOF'
import csv, datetime as dt, json, sys
o, iso, sec, code, commit, dirty, sim_id, srv_id, kind, st, first, n, srv_cmd, sim_cmd, card, task, seed, noise, scenes = sys.argv[1:]
rows = list(csv.DictReader(open(f"{o}/mem.csv")))
g = [int(r["gpu_mib"]) for r in rows]
phases = [l.split(maxsplit=1) for l in open(f"{o}/phases.txt")]
s = next((float(t) for t, p in phases if p.startswith("sim_start")), None)
before = [int(r["gpu_mib"]) for r in rows if s and float(r["time"]) < s]
json.dump({"commit": commit, "dirty_files_in_smoke": int(dirty), "simulator_image": sim_id, "server_image": srv_id or None,
           "simple_source": "cb29f0574cc9e494e0ed577ff4a56cabf79f4d6c", "psi0_source": "e449f77b7b3105e111aeca96447f1c018747a0f4",
           "card_sha256": card, "config": {"kind": kind, "task": task, "set": st, "server_seed": int(seed) if seed else (42 if kind == "psi0" else None), "noise_seed_per_episode": f"{noise} + scene" if noise else None, "scenes": scenes or None, "first": int(first), "episodes": int(n), "server_cmd": srv_cmd, "sim_cmd": sim_cmd},
           "seed": "none set by the evaluation script; scenes are fixed files", "start": iso,
           "end": dt.datetime.now().astimezone().isoformat(timespec="seconds"), "exit_code": int(code), "gpu_hours": round(int(sec) / 3600, 3),
           "gpu_mib_idle_before": g[0] if g else None, "gpu_mib_peak": max(g, default=None),
           "gpu_mib_peak_before_simulator": max(before, default=None), "host_ram_gib_peak": max((float(r["host_ram_gib"]) for r in rows), default=None)},
          open(f"{o}/run_meta.json", "w"), indent=2)
print(open(f"{o}/run_meta.json").read())
EOF
if [ $EXIT = 0 ]; then "${D[@]}" rm "$SIM" $([ $SERVED = 1 ] && echo "$SRV") > /dev/null; fi
exit $EXIT
