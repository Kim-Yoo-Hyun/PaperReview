#!/usr/bin/env bash
# t05 host-side runner: one step of the stage-A pipeline in the t05 image, then run_meta.json.
# Nothing is installed on the host. Not run yet (2026-12-11): GPU steps run after t04 and the
# t03 LIBERO-Plus retest.
#
#   run.sh <step> <name> [args...]       steps and their args: inside.sh
#
# The container is detached and this script waits for it; if the shell dies, rerun with
# `run.sh finalize <date>-<step>-<name>` to write run_meta.json from `docker inspect`.
# Volumes: t05-libero (original demos, read-only), t05-hf (VLM weights, read-only),
# t05-derived (rendered HDF5, LeRobot datasets, checkpoints; out of git).
# In git: results/<date>-<step>-<name>/ (run.log, launch.json, docker_inspect.json, run_meta.json
# and the step's small outputs).
set -uo pipefail
SM=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
IMG=t05:0.1
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)

finalize() {  # $1 = result folder, $2 = container name
  local OUT=$1 C=$2
  "${D[@]}" inspect "$C" > "$OUT/docker_inspect.json" || return 1
  python3 - "$OUT" <<'EOF' || return 1
import datetime as dt, json, re, sys
out = sys.argv[1]
launch = json.load(open(f"{out}/launch.json"))
state = json.load(open(f"{out}/docker_inspect.json"))[0]["State"]
def t(s):  # Docker RFC3339 with nanoseconds, UTC
    s = re.sub(r"(\.\d{6})\d*", r"\1", s).replace("Z", "+00:00")
    return dt.datetime.fromisoformat(s).astimezone()
start, end = t(state["StartedAt"]), t(state["FinishedAt"])
args = launch["args"]
seed = args[1] if launch["step"] == "train" else (args[args.index("--seed") + 1] if "--seed" in args else None)
hours = round((end - start).total_seconds() / 3600, 3)
json.dump({
    "commit": launch["commit"], "dirty_files_in_smoke": launch["dirty_files_in_smoke"],
    "image": launch["image"], "image_id": launch["image_id"],
    "config": {"step": launch["step"], "name": launch["name"], "args": args},
    "seed": seed,
    "start": start.isoformat(timespec="seconds"), "end": end.isoformat(timespec="seconds"),
    "exit_code": state["ExitCode"], "oom_killed_by_docker": state["OOMKilled"],
    "gpu_hours": hours if launch["gpu"] else 0.0,
    "gpu_hours_note": "wall time on one GPU" if launch["gpu"] else "CPU only",
}, open(f"{out}/run_meta.json", "w"), indent=2)
EOF
  "${D[@]}" logs "$C" > "$OUT/run.log" 2>&1
  "${D[@]}" rm "$C" > /dev/null
  echo "exit $(python3 -c "import json;print(json.load(open('$OUT/run_meta.json'))['exit_code'])") -> $OUT"
}

if [ "${1:-}" = finalize ]; then
  OUT="$SM/results/${2:?result folder name}"
  finalize "$OUT" "$(python3 -c "import json;print(json.load(open('$OUT/launch.json'))['container'])")"
  exit $?
fi

STEP=${1:?step}; NAME=${2:?name}; shift 2
LIMITS=()
case $STEP in
  render|train|eval) GPU=(--gpus all) ;;
  test|convert|analyze|layout) GPU=() ;;
  # stage-R plan (CPU) runs beside the t03 retest, which holds most of the host RAM (2026-12-17
  # user decision): 6 GiB without swap, 4 CPUs, and the kernel OOM killer takes this container first
  plan) GPU=(); LIMITS=(--memory 6g --memory-swap 6g --cpus 4 --oom-score-adj 1000) ;;
  *) echo "unknown step $STEP" >&2; exit 2 ;;
esac
OUT="$SM/results/$(date +%Y%m%d)-$STEP-$NAME"
C="t05-$STEP-$NAME"
if [ -e "$OUT/launch.json" ]; then echo "exists: $OUT" >&2; exit 2; fi
mkdir -p "$OUT"
IMAGE_ID=$("${D[@]}" image inspect --format '{{.Id}}' "$IMG") || exit 1
python3 - "$OUT" "$STEP" "$NAME" "$C" "$IMG" "$IMAGE_ID" "$(git -C "$SM" rev-parse HEAD)" \
  "$(git -C "$SM" status --porcelain -- . | wc -l)" "${#GPU[@]}" "$@" <<'EOF'
import datetime as dt, json, sys
out, step, name, c, img, image_id, commit, dirty, gpu, *args = sys.argv[1:]
json.dump({"step": step, "name": name, "container": c, "image": img, "image_id": image_id, "commit": commit,
           "dirty_files_in_smoke": int(dirty), "gpu": int(gpu) > 0, "args": args,
           "launched": dt.datetime.now().astimezone().isoformat(timespec="seconds")},
          open(f"{out}/launch.json", "w"), indent=2)
EOF

"${D[@]}" run -d --pull never "${GPU[@]}" "${LIMITS[@]}" --network none --shm-size 16g --name "$C" \
  -e HOST_UID="$(id -u)" -e HOST_GID="$(id -g)" \
  -e HF_DATASETS_CACHE=/tmp/hf_datasets -e HF_MODULES_CACHE=/tmp/hf_modules \
  --mount type=volume,src=t05-libero,dst=/data/libero,readonly \
  --mount type=volume,src=t05-hf,dst=/hf,readonly \
  --mount type=volume,src=t05-derived,dst=/derived \
  --mount type=bind,src="$SM",dst=/smoke,readonly \
  --mount type=bind,src="$OUT",dst=/out \
  --entrypoint /bin/bash "$IMG" /smoke/inside.sh "$STEP" "$NAME" "$@" > /dev/null || exit 1
echo "started $C -> $OUT"
"${D[@]}" wait "$C" > /dev/null
finalize "$OUT" "$C"
