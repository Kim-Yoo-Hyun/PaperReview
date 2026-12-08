#!/usr/bin/env bash
# t03 O6 launcher (host side). Same pattern as ../smoke/run.sh, which is not
# changed while the t03 queue reads it: one detached container per job, then
# run_meta.json next to the results. Nothing is installed on the host.
#
#   run.sh sde-eval <name> [overrides...]  gate: 500-episode eval with the training
#                                          (SDE) sampler; names sde-sft, sde-s<s>-u60
#   run.sh kl       kl-sft                 (e): SFT rollouts with KL to every saved
#                                          checkpoint; no training
#   run.sh grad     grad-n10 | grad-s<s>-n<N>
#                                          (b)(c): per-group gradients over the
#                                          window [N-20, N) before collapse onset N
#   run.sh test     test                   2-update check of every O6 patch
#   run.sh moved    moved                  (f): changed elements between consecutive
#                                          checkpoints (CPU only)
#   run.sh finalize <YYYYMMDD-name>              write run_meta.json for a run whose
#                                                launcher shell was interrupted
#
# Results: results/<YYYYMMDD>-<name>/. Training-side scratch: volume
# t03-smoke-data:/runs/o6-<name>/ (logs only; O6 runs save no checkpoint).
set -uo pipefail

O6=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
SMOKE=$(cd "$O6/../smoke" && pwd)
IMG=rlinf/rlinf@sha256:b5563d95f681478555c4af63ca988b19d1a113306dbdee15a79fff47d320b5cb
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)

# Copied from ../smoke/run.sh (finalize); the "gpu" field comes from launch.json.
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
    "gpu_hours": round((end - start).total_seconds() / 3600, 3) if meta["gpu"] != "none" else 0.0,
})
json.dump(meta, open(f"{out}/run_meta.json", "w"), indent=2)
print(f"run_meta: {out}/run_meta.json (exit {state['ExitCode']})")
EOF
  "${D[@]}" rm "$C" > /dev/null
}

MODE=${1:?mode: sde-eval|kl|grad|test|moved|finalize}
if [ "$MODE" = finalize ]; then
  finalize "$O6/results/${2:?result dir name, e.g. 20261211-c0}" || exit 1
  exit "$EXIT"
fi
case "$MODE" in sde-eval|kl|grad|test|moved) ;; *) echo "unknown mode $MODE" >&2; exit 2 ;; esac
NAME=${2:?run name}; shift 2
OUT="$O6/results/$(date +%Y%m%d)-$NAME"
CNAME="t03-o6-$NAME"

if [ -e "$OUT/launch.json" ]; then echo "exists: $OUT" >&2; exit 2; fi
mkdir -p "$OUT"
if [ "$MODE" = moved ]; then GPU_ARGS=(); GPU=none; else GPU_ARGS=(--gpus all); GPU="1x RTX 5090"; fi

python3 - "$OUT/launch.json" "$(git -C "$O6" rev-parse HEAD)" \
  "$(git -C "$O6" status --porcelain -- "$O6" "$SMOKE/pyshim" "$SMOKE/parse_eval.py" | wc -l)" "$IMG" \
  "$("${D[@]}" image inspect --format '{{.Id}}' "$IMG")" "$MODE" "$NAME" "$CNAME" "$GPU" "$@" <<'EOF'
import json, sys
(path, commit, dirty, img, image_id, mode, name, cname, gpu, *ov) = sys.argv[1:]
seeds = [o for o in ov if o.split("=", 1)[0] in ("actor.seed", "env.train.seed", "env.eval.seed")]
json.dump({
    "commit": commit, "dirty_files_in_o6_and_reused_smoke_files": int(dirty),
    "image": img, "image_id": image_id,
    "mode": mode, "name": name, "overrides": ov,
    "seed": " ".join(seeds) or "inside.sh defaults or config (see config_resolved.yaml)",
    "resolved_config": "config_resolved.yaml (written by inside.sh; none for moved)",
    "container": cname, "gpu": gpu,
}, open(path, "w"), indent=2)
EOF

"${D[@]}" run -d --pull never "${GPU_ARGS[@]}" --network none --shm-size 32g \
  --name "$CNAME" \
  -e MUJOCO_GL=egl -e PYOPENGL_PLATFORM=egl -e NVIDIA_DRIVER_CAPABILITIES=all \
  -e HF_HUB_OFFLINE=1 -e TRANSFORMERS_OFFLINE=1 -e HOST_UID="$(id -u)" -e HOST_GID="$(id -g)" \
  --mount type=volume,src=t03-smoke-data,dst=/data \
  --mount type=bind,src="$SMOKE",dst=/smoke,readonly \
  --mount type=bind,src="$O6",dst=/o6,readonly \
  --mount type=bind,src="$OUT",dst=/out \
  --entrypoint /bin/bash "$IMG" /o6/inside.sh "$MODE" "$NAME" "$@" > /dev/null || exit 1
echo "started $CNAME -> $OUT"

"${D[@]}" wait "$CNAME" > /dev/null
finalize "$OUT" || exit 1
exit "$EXIT"
