#!/usr/bin/env bash
# t05 stage A data (host side): render one condition of BS-003 §7 in the rlinf image, then
# write run_meta.json. Nothing is installed on the host. Not run yet (2026-12-11): it runs
# after t04 and the t03 LIBERO-Plus retest, when the GPU is free (EGL rendering).
#
#   [SUFFIX=name] run.sh <condition i|ii|iii|iv> <delta_mm> [render.py args...]
#
# Volumes: t05-libero (LIBERO datasets, read-only at /data/libero), t05-derived (rendered
# HDF5 at /derived, tens of GB, kept out of git). In git: results/<date>-<cond>-d<mm>/
# (summary.json, render.log, docker_inspect.json, run_meta.json).
set -uo pipefail

SM=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
IMG=rlinf/rlinf@sha256:b5563d95f681478555c4af63ca988b19d1a113306dbdee15a79fff47d320b5cb
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)

COND=${1:?condition}; DELTA=${2:?delta mm}; shift 2
TAG="$COND-d$DELTA${SUFFIX:+-$SUFFIX}"   # SUFFIX=qa for the short QA runs
RUN_DIR=$([ "$COND" = i ] && echo i_d0 || python3 -c "print(f'${COND}_d{float(\"$DELTA\"):g}')")  # as render.py names it
OUT="$SM/results/$(date +%Y%m%d)-$TAG"
C="t05-render-$TAG"
if [ -e "$OUT/run_meta.json" ]; then echo "exists: $OUT" >&2; exit 2; fi
mkdir -p "$OUT"
COMMIT=$(git -C "$SM" rev-parse HEAD)
DIRTY=$(git -C "$SM" status --porcelain -- . | wc -l)
IMAGE_ID=$("${D[@]}" image inspect --format '{{.Id}}' "$IMG") || exit 1

"${D[@]}" run -d --pull never --gpus all --network none --name "$C" \
  -e MUJOCO_GL=egl -e PYOPENGL_PLATFORM=egl -e NVIDIA_DRIVER_CAPABILITIES=all \
  -e LIBERO_CONFIG_PATH=/tmp/libero_cfg -e HOST_UID="$(id -u)" -e HOST_GID="$(id -g)" \
  --mount type=volume,src=t05-libero,dst=/data/libero,readonly \
  --mount type=volume,src=t05-derived,dst=/derived \
  --mount type=bind,src="$SM",dst=/smoke,readonly \
  --mount type=bind,src="$OUT",dst=/out \
  --entrypoint /bin/bash "$IMG" -c '
    set -euo pipefail
    trap "chown -R \"$HOST_UID:$HOST_GID\" /out" EXIT
    source /opt/venv/evo1/bin/activate
    cd /smoke
    python -B -m unittest test_offset -v > /out/render.log 2>&1
    python -B render.py --data-root /data/libero --out /derived "$@" >> /out/render.log 2>&1
    cp /derived/'"$RUN_DIR"'/summary.json /out/summary.json
  ' _ --condition "$COND" --delta-mm "$DELTA" "$@" > /dev/null || exit 1
echo "started $C -> $OUT"

"${D[@]}" wait "$C" > /dev/null
"${D[@]}" inspect "$C" > "$OUT/docker_inspect.json" || exit 1
python3 - "$OUT" "$COMMIT" "$DIRTY" "$IMG" "$IMAGE_ID" "$COND" "$DELTA" "$@" <<'EOF'
import datetime as dt, json, re, sys
out, commit, dirty, img, image_id, cond, delta, *extra = sys.argv[1:]
state = json.load(open(f"{out}/docker_inspect.json"))[0]["State"]
def t(s):  # Docker RFC3339 with nanoseconds, UTC
    s = re.sub(r"(\.\d{6})\d*", r"\1", s).replace("Z", "+00:00")
    return dt.datetime.fromisoformat(s).astimezone()
start, end = t(state["StartedAt"]), t(state["FinishedAt"])
json.dump({
    "commit": commit, "dirty_files_in_smoke": int(dirty), "image": img, "image_id": image_id,
    "config": {"condition": cond, "delta_mm": float(delta), "extra_args": extra},
    "seed": "none (deterministic: recorded states, env.seed(0))",
    "start": start.isoformat(timespec="seconds"), "end": end.isoformat(timespec="seconds"),
    "exit_code": state["ExitCode"], "oom_killed_by_docker": state["OOMKilled"],
    "gpu_hours": round((end - start).total_seconds() / 3600, 3),
    "gpu_hours_note": "wall time on one GPU (EGL rendering only, no training)",
}, open(f"{out}/run_meta.json", "w"), indent=2)
EOF
"${D[@]}" rm "$C" > /dev/null
echo "exit $(python3 -c "import json;print(json.load(open('$OUT/run_meta.json'))['exit_code'])") -> $OUT"
