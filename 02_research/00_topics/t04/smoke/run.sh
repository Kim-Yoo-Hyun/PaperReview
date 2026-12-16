#!/usr/bin/env bash
# t04 host-side runner: one stage-0 step in its container, then run_meta.json. Nothing is installed on
# the host. Same pattern as ../../t05/smoke/run.sh (that script is not changed).
#
#   run.sh fetch <name>                      weights into volumes t04-hf, t04-openpi (network on)
#   run.sh smolvla <name> <script.py> [args] SmolVLA steps in t05:0.1 (LeRobot 0.4.4), GPU, no network
#   run.sh pi05 <name> <script.py> [args]    π0.5 steps in t04-openpi:0.1 (openpi 215abfb2), GPU, no network
#   run.sh pi05cpu <name> <script.py> [args] same image without GPU (verify_gcs.py)
#   run.sh finalize <result folder> <container>   write run_meta.json again from `docker inspect`
#
# Results: results/<YYYYMMDD>-<kind>-<name>/ (run.log, launch.json, mem.csv, docker_inspect.json,
# run_meta.json and the script's outputs). The container is detached; if this shell dies, use finalize.
set -uo pipefail
SM=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)

finalize() {  # $1 = result folder, $2 = container name
  local OUT=$1 C=$2
  "${D[@]}" inspect "$C" > "$OUT/docker_inspect.json" || return 1
  python3 - "$OUT" <<'EOF' || return 1
import datetime as dt, json, re, sys
out = sys.argv[1]
meta = json.load(open(f"{out}/launch.json"))
state = json.load(open(f"{out}/docker_inspect.json"))[0]["State"]
def t(s):  # Docker RFC3339 with nanoseconds, UTC
    s = re.sub(r"(\.\d{6})\d*", r"\1", s).replace("Z", "+00:00")
    return dt.datetime.fromisoformat(s).astimezone()
start, end = t(state["StartedAt"]), t(state["FinishedAt"])
meta.pop("container", None)
meta.update({"start": start.isoformat(timespec="seconds"), "end": end.isoformat(timespec="seconds"),
             "exit_code": state["ExitCode"], "oom_killed_by_docker": state["OOMKilled"],
             "gpu": "1x RTX 5090" if meta["gpu"] else "none",
             "gpu_hours": round((end - start).total_seconds() / 3600, 3) if meta["gpu"] else 0})
json.dump(meta, open(f"{out}/run_meta.json", "w"), indent=2)
print(f"run_meta: {out}/run_meta.json (exit {state['ExitCode']})")
EOF
}

KIND=${1:?kind}; shift
if [ "$KIND" = finalize ]; then finalize "$1" "$2"; exit $?; fi
NAME=${1:?name}; shift
case $KIND in
  fetch)   IMG=t05:0.1; GPU=0; NET=bridge; SCRIPT=fetch_models.py ;;
  smolvla) IMG=t05:0.1; GPU=1; NET=none; SCRIPT=${1:?script}; shift ;;
  pi05)    IMG=t04-openpi:0.1; GPU=1; NET=none; SCRIPT=${1:?script}; shift ;;
  pi05cpu) IMG=t04-openpi:0.1; GPU=0; NET=none; SCRIPT=${1:?script}; shift ;;
  *) echo "unknown kind $KIND" >&2; exit 2 ;;
esac
# T04_DAY (set by stage0.sh) keeps one chain's folders under its start date when it runs past midnight.
OUT="$SM/results/${T04_DAY:-$(date +%Y%m%d)}-$KIND-$NAME"
C="t04-$KIND-$NAME"
if [ -e "$OUT/launch.json" ]; then echo "exists: $OUT" >&2; exit 2; fi
mkdir -p "$OUT"

python3 - "$OUT/launch.json" "$(git -C "$SM" rev-parse HEAD)" "$(git -C "$SM" status --porcelain -- . ':!results' | wc -l)" \
  "$IMG" "$("${D[@]}" image inspect --format '{{.Id}}' "$IMG")" "$KIND" "$NAME" "$SCRIPT" "$GPU" "$C" "$@" <<'EOF'
import hashlib, json, pathlib, sys
(path, commit, dirty, img, image_id, kind, name, script, gpu, cname, *args) = sys.argv[1:]
smoke = pathlib.Path(path).parents[2]
sha = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(smoke.glob("*.py")) + [smoke / "run.sh"]}
json.dump({"commit": commit, "dirty_files_in_smoke": int(dirty), "sha256_of_smoke_scripts": sha,
           "image": img, "image_id": image_id,
           "kind": kind, "name": name, "script": script, "args": args, "gpu": int(gpu),
           "seed": "see args (--seed) and the script's summary.json", "container": cname},
          open(path, "w"), indent=2)
EOF

RUN=(run -d --pull never --network "$NET" --shm-size 16g --name "$C"
     -e HOST_UID="$(id -u)" -e HOST_GID="$(id -g)" -e PYTHONUNBUFFERED=1
     --mount type=bind,src="$SM",dst=/smoke,readonly --mount type=bind,src="$OUT",dst=/out)
[ "$GPU" = 1 ] && RUN+=(--gpus all -e NVIDIA_DRIVER_CAPABILITIES=all -e MUJOCO_GL=egl -e PYOPENGL_PLATFORM=egl)
case $KIND in
  fetch)   RUN+=(--memory 4g -e HF_HOME=/hf -e HF_HUB_OFFLINE=0 -e OPENPI_DATA_HOME=/openpi_data
                 --mount type=volume,src=t04-hf,dst=/hf --mount type=volume,src=t04-openpi,dst=/openpi_data) ;;
  smolvla) RUN+=(-e HF_HOME=/hf -e HF_HUB_OFFLINE=1 -e HF_DATASETS_CACHE=/tmp/hf_datasets
                 -e HF_MODULES_CACHE=/tmp/hf_modules --mount type=volume,src=t04-hf,dst=/hf,readonly) ;;
  pi05|pi05cpu) RUN+=(-e OPENPI_DATA_HOME=/openpi_data -e XLA_PYTHON_CLIENT_PREALLOCATE=false
                 --mount type=volume,src=t04-openpi,dst=/openpi_data) ;;
esac
"${D[@]}" "${RUN[@]}" --entrypoint /bin/bash "$IMG" -c \
  'python /smoke/'"$SCRIPT"' --out /out "$@" > /out/run.log 2>&1; rc=$?; chown -R "$HOST_UID:$HOST_GID" /out; exit $rc' \
  _ "$@" > /dev/null || exit 1
echo "started $C -> $OUT"

# Host RAM (MemTotal - MemAvailable) and GPU memory every 2 s while the container runs.
(
  echo "time,host_used_gib,gpu_used_mib" > "$OUT/mem.csv"
  while [ "$("${D[@]}" inspect --format '{{.State.Running}}' "$C" 2> /dev/null)" = true ]; do
    used=$(awk '/^MemTotal:/{t=$2} /^MemAvailable:/{a=$2} END{printf "%.2f", (t-a)/1048576}' /proc/meminfo)
    gpu=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits 2> /dev/null | head -1)
    echo "$(date +%FT%T),$used,$gpu" >> "$OUT/mem.csv"
    sleep 2
  done
) &
MEM=$!
"${D[@]}" wait "$C" > /dev/null
kill "$MEM" 2> /dev/null
finalize "$OUT" "$C" || exit 1
EXIT=$("${D[@]}" inspect --format '{{.State.ExitCode}}' "$C")
"${D[@]}" rm "$C" > /dev/null
exit "$EXIT"
