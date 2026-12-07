#!/usr/bin/env bash
# t03 smoke launcher (host side). Runs one RLinf job inside the pinned image as a
# detached container, waits for it, and writes run_meta.json next to the results.
# Nothing is installed on the host.
#
#   run.sh train <name> [hydra overrides...]   GRPO training (Evo-1, LIBERO-Spatial)
#   run.sh eval  <name> [hydra overrides...]   standalone eval (per-episode log)
#   run.sh finalize <YYYYMMDD-name>            write run_meta.json for a run whose
#                                              launcher shell was interrupted
#
# The container is detached (docker run -d) so a multi-day run does not depend on
# the shell that started it. The fatal-error watchdog runs inside the container
# (inside.sh). After the container exits, its `docker inspect` is saved and the
# container is removed.
#
# Results:     results/<YYYYMMDD>-<name>/  (log, launch.json, docker_inspect.json, run_meta.json)
# Checkpoints: Docker volume t03-smoke-data:/runs/<name>/
set -uo pipefail

SMOKE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
IMG=rlinf/rlinf@sha256:b5563d95f681478555c4af63ca988b19d1a113306dbdee15a79fff47d320b5cb
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)

finalize() {
  local OUT=$1 C
  C=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["container"])' "$OUT/launch.json") || return 1
  if [ "$("${D[@]}" inspect --format '{{.State.Running}}' "$C")" != false ]; then
    echo "still running (or missing): $C" >&2; return 1
  fi
  "${D[@]}" inspect "$C" > "$OUT/docker_inspect.json" || return 1
  EXIT=$("${D[@]}" inspect --format '{{.State.ExitCode}}' "$C")
  python3 - "$OUT" <<'EOF'
import datetime as dt, json, os, re, sys
out = sys.argv[1]
meta = json.load(open(f"{out}/launch.json"))
state = json.load(open(f"{out}/docker_inspect.json"))[0]["State"]
def t(s):  # Docker RFC3339 with nanoseconds, UTC
    s = re.sub(r"(\.\d{6})\d*", r"\1", s).replace("Z", "+00:00")
    return dt.datetime.fromisoformat(s).astimezone()
start, end = t(state["StartedAt"]), t(state["FinishedAt"])
meta.pop("container", None)
meta.update({
    "start": start.isoformat(timespec="seconds"), "end": end.isoformat(timespec="seconds"),
    "exit_code": state["ExitCode"], "oom_killed_by_docker": state["OOMKilled"],
    "stopped_by_watchdog": os.path.exists(f"{out}/watchdog_stop.txt"),
    "gpu": "1x RTX 5090", "gpu_hours": round((end - start).total_seconds() / 3600, 3),
})
json.dump(meta, open(f"{out}/run_meta.json", "w"), indent=2)
print(f"run_meta: {out}/run_meta.json (exit {state['ExitCode']})")
EOF
  "${D[@]}" rm "$C" > /dev/null
}

MODE=${1:?mode: train|eval|finalize}
if [ "$MODE" = finalize ]; then
  finalize "$SMOKE/results/${2:?result dir name, e.g. 20261207-timing-train7}" || exit 1
  exit "$EXIT"
fi
NAME=${2:?run name}; shift 2
OUT="$SMOKE/results/$(date +%Y%m%d)-$NAME"
CNAME="t03-$NAME"

if [ -e "$OUT/launch.json" ]; then echo "exists: $OUT" >&2; exit 2; fi
mkdir -p "$OUT"

python3 - "$OUT/launch.json" "$(git -C "$SMOKE" rev-parse HEAD)" \
  "$(git -C "$SMOKE" status --porcelain -- . | wc -l)" "$IMG" \
  "$("${D[@]}" image inspect --format '{{.Id}}' "$IMG")" "$MODE" "$NAME" "$CNAME" "$@" <<'EOF'
import json, sys
(path, commit, dirty, img, image_id, mode, name, cname, *ov) = sys.argv[1:]
seeds = [o for o in ov if o.split("=", 1)[0] in ("actor.seed", "env.train.seed", "env.eval.seed")]
json.dump({
    "commit": commit, "dirty_files_in_smoke": int(dirty),
    "image": img, "image_id": image_id,
    "mode": mode, "name": name, "overrides": ov,
    "seed": " ".join(seeds) or "config default (see config_resolved.yaml)",
    "resolved_config": "config_resolved.yaml (written by inside.sh)",
    "container": cname,
}, open(path, "w"), indent=2)
EOF

"${D[@]}" run -d --pull never --gpus all --network none --shm-size 32g \
  --name "$CNAME" \
  -e MUJOCO_GL=egl -e PYOPENGL_PLATFORM=egl -e NVIDIA_DRIVER_CAPABILITIES=all \
  -e HF_HUB_OFFLINE=1 -e TRANSFORMERS_OFFLINE=1 -e HOST_UID="$(id -u)" -e HOST_GID="$(id -g)" \
  -e T03_MEMDEBUG="${T03_MEMDEBUG:-}" \
  --mount type=volume,src=t03-smoke-data,dst=/data \
  --mount type=bind,src="$SMOKE",dst=/smoke,readonly \
  --mount type=bind,src="$OUT",dst=/out \
  --entrypoint /bin/bash "$IMG" /smoke/inside.sh "$MODE" "$NAME" "$@" > /dev/null || exit 1
echo "started $CNAME -> $OUT"

"${D[@]}" wait "$CNAME" > /dev/null
finalize "$OUT" || exit 1
exit "$EXIT"
