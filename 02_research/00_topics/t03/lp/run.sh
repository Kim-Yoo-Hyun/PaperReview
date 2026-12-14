#!/usr/bin/env bash
# t03 check 2 launcher (host side): one LIBERO-Plus Spatial evaluation of the Evo-1 SFT
# starting point in t03-lp:0.1.5, detached, then run_meta.json. Nothing is installed on
# the host. Same pattern as ../smoke/run.sh; that script is not changed.
#
#   run.sh <name> <max steps 658|350> [hydra overrides...]
#
# Results: results/<YYYYMMDD>-<name>/ (eval.log, episodes.csv, per_category.csv,
#          summary.json, mem.csv, launch.json, docker_inspect.json, run_meta.json)
# Assets:  Docker volume t03-liberoplus-assets (assets/ from RLinf/LIBERO-plus-assets
#          b7cad147, assets.zip sha256 c827de14...), mounted read-only.
set -uo pipefail

LP=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
SMOKE=$(cd "$LP/../smoke" && pwd)
IMG=t03-lp:0.1.5
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)

NAME=${1:?run name}; STEPS=${2:?max steps}; shift 2
INITSTATE=${LP_INITSTATE:-0}   # 1: restore saved initial states (inside.sh, initshim/)
OUT="$LP/results/$(date +%Y%m%d)-$NAME"
C="t03-lp-$NAME"
if [ -e "$OUT/launch.json" ]; then echo "exists: $OUT" >&2; exit 2; fi
mkdir -p "$OUT"

python3 - "$OUT/launch.json" "$(git -C "$LP" rev-parse HEAD)" \
  "$(git -C "$LP" status --porcelain -- . ../smoke/pyshim | wc -l)" "$IMG" \
  "$("${D[@]}" image inspect --format '{{.Id}}' "$IMG")" "$NAME" "$STEPS" "$C" "$INITSTATE" "$@" <<'EOF'
import json, sys
(path, commit, dirty, img, image_id, name, steps, cname, initstate, *ov) = sys.argv[1:]
json.dump({
    "commit": commit, "dirty_files_in_lp_and_pyshim": int(dirty),
    "image": img, "image_id": image_id, "base_image": "rlinf/rlinf@sha256:b5563d95f681478555c4af63ca988b19d1a113306dbdee15a79fff47d320b5cb",
    "mode": "eval", "name": name, "max_steps": int(steps), "overrides": ov,
    "lp_initstate": int(initstate),
    "seed": "config default env.eval.seed (see config_resolved.yaml)",
    "resolved_config": "config_resolved.yaml (written by inside.sh)", "container": cname,
}, open(path, "w"), indent=2)
EOF

"${D[@]}" run -d --pull never --gpus all --network none --shm-size 32g --name "$C" \
  -e MUJOCO_GL=egl -e PYOPENGL_PLATFORM=egl -e NVIDIA_DRIVER_CAPABILITIES=all \
  -e HF_HUB_OFFLINE=1 -e TRANSFORMERS_OFFLINE=1 -e HOST_UID="$(id -u)" -e HOST_GID="$(id -g)" -e LP_INITSTATE="$INITSTATE" \
  --mount type=volume,src=t03-smoke-data,dst=/data \
  --mount type=volume,src=t03-liberoplus-assets,dst=/lp_vol,readonly \
  --mount type=bind,src="$SMOKE",dst=/smoke,readonly \
  --mount type=bind,src="$LP",dst=/lp,readonly \
  --mount type=bind,src="$OUT",dst=/out \
  --entrypoint /bin/bash "$IMG" /lp/inside.sh "$NAME" "$STEPS" "$@" > /dev/null || exit 1
echo "started $C -> $OUT"

# Host RAM and env-worker RSS every 2 s while the container runs (env workers are the
# child processes of the Ray env actor, whose command line contains "ray::EnvWorker").
(
  echo "time,host_used_gib,env_procs,env_rss_max_mib,env_rss_sum_gib" > "$OUT/mem.csv"
  while [ "$("${D[@]}" inspect --format '{{.State.Running}}' "$C" 2> /dev/null)" = true ]; do
    used=$(awk '/MemTotal/{t=$2} /MemAvailable/{a=$2} END{printf "%.2f", (t-a)/1048576}' /proc/meminfo)
    env=$("${D[@]}" top "$C" -eo pid,ppid,rss,args 2> /dev/null | awk 'NR>1{pp[$1]=$2; r[$1]=$3; if($0~/ray::EnvWorker/)a[$1]=1}
      END{for(p in pp) if(pp[p] in a){n++; s+=r[p]; if(r[p]>m)m=r[p]}; printf "%d,%.0f,%.2f", n, m/1024, s/1048576}')
    echo "$(date +%FT%T),$used,$env" >> "$OUT/mem.csv"
    sleep 2
  done
) &
MEM=$!

"${D[@]}" wait "$C" > /dev/null
kill "$MEM" 2> /dev/null
"${D[@]}" inspect "$C" > "$OUT/docker_inspect.json" || exit 1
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
exit "$EXIT"
