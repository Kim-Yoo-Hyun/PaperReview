#!/usr/bin/env bash
# README.md section 4 launcher (host side; nothing is installed on the host).
#   run.sh check|smoke|eval  evo1|smolvla  N|U|I   -> results/<date>-<mode>-<policy>-<cond>/
# check: CPU only (4 CPUs, 8 GB). smoke, eval: GPU. Container t03-lpo-<mode>-<policy>-<cond>, no network.
set -uo pipefail
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd); NS=$(dirname "$HERE"); LP=$(dirname "$NS"); T=$(cd "$LP/../.." && pwd)
IMG=t03-lpo:0.1
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)
MODE=${1:?mode}; POL=${2:?policy}; COND=${3:?condition}
[[ $MODE =~ ^(check|smoke|eval)$ && $POL =~ ^(evo1|smolvla)$ && $COND =~ ^(N|U|I)$ ]] || { echo "bad arguments" >&2; exit 2; }
NAME=$MODE-$POL-$COND; OUT=$HERE/results/$(date +%Y%m%d)-$NAME; C=t03-lpo-$NAME
[ -e "$OUT/launch.json" ] && { echo "exists: $OUT" >&2; exit 2; }
mkdir -p "$OUT"
python3 - "$OUT/launch.json" "$(git -C "$HERE" rev-parse HEAD)" "$MODE" "$POL" "$COND" "$IMG" \
  "$("${D[@]}" image inspect --format '{{.Id}}' "$IMG")" \
  "$(git -C "$HERE" status --porcelain -- "$HERE" "$NS/null_target.py" "$T/t04/smoke/common.py" "$T/t03/smoke/pyshim" | grep -v 'results/' || true)" \
  "$HERE" "$NS/null_target.py" "$T/t04/smoke/common.py" "$T/t03/smoke/pyshim/sitecustomize.py" <<'EOF'
import hashlib, json, pathlib, sys
path, commit, mode, pol, cond, img, img_id, dirty, here, *more = sys.argv[1:]
files = [p for p in sorted(pathlib.Path(here).rglob("*")) if p.is_file() and "results" not in p.parts] + [pathlib.Path(m) for m in more]
json.dump({"commit": commit, "dirty": [l for l in dirty.splitlines() if l.strip()], "image": img, "image_id": img_id,
           "mode": mode, "policy": pol, "condition": cond, "seed": 0 if pol == "evo1" else 1000,
           "config": "inside.sh; official defaults of each client", "sha256": {("pyshim/" if p.parent.name == "pyshim" else "") + p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files}},
          open(path, "w"), indent=1)
EOF
if [ "$MODE" = check ]; then DEV=(--cpus 4 --memory 8g -e MUJOCO_GL=osmesa -e PYOPENGL_PLATFORM=osmesa)
else DEV=(--gpus all --shm-size 8g -e MUJOCO_GL=egl -e PYOPENGL_PLATFORM=egl -e NVIDIA_DRIVER_CAPABILITIES=all); fi
"${D[@]}" run -d --pull never "${DEV[@]}" --network none --name "$C" -e LPO_COND="$COND" -e HF_HOME=/hf -e HF_HUB_OFFLINE=1 \
  -e TRANSFORMERS_OFFLINE=1 -e HOST_UID="$(id -u)" -e HOST_GID="$(id -g)" \
  -v t03-smoke-data:/data:ro -v t03-hf:/hf:ro -v t03-liberoplus-assets:/lp_vol:ro \
  -v "$LP":/lp:ro -v "$T/t04/smoke":/t04:ro -v "$T/t03/smoke/pyshim":/pyshim:ro -v "$OUT":/out --entrypoint /bin/bash "$IMG" \
  -c 'ln -s /lp/nullspace /ns; exec bash /ns/official/inside.sh "$@"' _ "$MODE" "$POL" > /dev/null || exit 1
echo "started $C -> $OUT"
( echo "time,host_used_gib,gpu_mib" > "$OUT/mem.csv"
  while [ "$("${D[@]}" inspect --format '{{.State.Running}}' "$C" 2> /dev/null)" = true ]; do
    echo "$(date +%FT%T),$(awk '/MemTotal/{t=$2} /MemAvailable/{a=$2} END{printf "%.2f", (t-a)/1048576}' /proc/meminfo),$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits 2> /dev/null)" >> "$OUT/mem.csv"
    sleep 2
  done ) &
"${D[@]}" wait "$C" > /dev/null; wait
"${D[@]}" logs "$C" > "$OUT/container.log" 2>&1
"${D[@]}" inspect "$C" > "$OUT/docker_inspect.json" || exit 1
python3 - "$OUT" "$MODE" <<'EOF'
import datetime as dt, json, re, sys
out, mode = sys.argv[1:]
meta = json.load(open(f"{out}/launch.json")); s = json.load(open(f"{out}/docker_inspect.json"))[0]["State"]
t = lambda x: dt.datetime.fromisoformat(re.sub(r"(\.\d{6})\d*", r"\1", x).replace("Z", "+00:00")).astimezone()
a, b = t(s["StartedAt"]), t(s["FinishedAt"]); h = round((b - a).total_seconds() / 3600, 3)
meta.update(start=a.isoformat(timespec="seconds"), end=b.isoformat(timespec="seconds"), exit_code=s["ExitCode"],
            oom_killed_by_docker=s["OOMKilled"], gpu="none (CPU)" if mode == "check" else "1x RTX 5090",
            gpu_hours=0 if mode == "check" else h, wall_hours=h)
json.dump(meta, open(f"{out}/run_meta.json", "w"), indent=1); print("exit", s["ExitCode"], "hours", h)
sys.exit(s["ExitCode"] != 0)
EOF
rc=$?
"${D[@]}" rm "$C" > /dev/null
exit $rc
