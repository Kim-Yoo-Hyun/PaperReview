#!/usr/bin/env bash
# (c) section 3 launcher (host side): copy of ../run_eval.sh with conditions N|U|S|P (../README.md
# section 3, shim/). Nothing is installed on the host.
#   run_eval.sh check N|U|S|P   CPU (OSMesa, no GPU, 4 CPUs, 12 GB): shim check, results/<date>-check-<cond>/
#   run_eval.sh eval  S|P       GPU: Evo-1 SFT on the 350 Robot tasks, results/<date>-eval-<cond>/
# S = stale controller targets only while settling, P = only while the policy acts; N and U as in
# section 2 (checks only, their evaluations are ../results/20261222-eval-N|U). Same image, mounts
# and memory sampling as ../run.sh, which is not changed. Ends with a desktop notice.
# Start detached: setsid nohup ./run_eval.sh eval S > /dev/null 2>&1 < /dev/null &
set -uo pipefail

NS=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
LP=$(cd "$NS/../.." && pwd)
SMOKE=$(cd "$LP/../smoke" && pwd)
IMG=t03-lp:0.1.5
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)

MODE=${1:?mode: check|eval}; COND=${2:?condition: N|U|S|P}; shift 2
case $MODE in check|eval) ;; *) echo "unknown mode $MODE" >&2; exit 2 ;; esac
case $COND in N|S) NSV=0 ;; U|P) NSV=1 ;; *) echo "unknown condition $COND" >&2; exit 2 ;; esac
NAME="$MODE-$COND"
OUT="$NS/results/$(date +%Y%m%d)-$NAME"
C="t03-ns-phase-$NAME"
if [ -e "$OUT/launch.json" ]; then echo "exists: $OUT" >&2; exit 2; fi
mkdir -p "$OUT"

python3 - "$OUT/launch.json" "$(git -C "$NS" rev-parse HEAD)" \
  "$(git -C "$NS" status --porcelain -- .. ../../initshim ../../../smoke/pyshim | grep -v '^?? .*results/' || true)" "$IMG" \
  "$("${D[@]}" image inspect --format '{{.Id}}' "$IMG")" "$MODE" "$COND" "$NSV" "$C" "$@" <<'EOF'
import json, sys
(path, commit, dirty, img, image_id, mode, cond, nsv, cname, *ov) = sys.argv[1:]
json.dump({
    "commit": commit, "dirty": [l for l in dirty.splitlines() if l.strip()],
    "image": img, "image_id": image_id, "mode": mode, "condition": cond, "lp_nullspace": int(nsv),
    "lp_initstate": 1, "max_steps": 350, "tasks": "350 Robot Initial States tasks, trial 0",
    "overrides": ov, "seed": "config default env.eval.seed (see config_resolved.yaml)",
    "resolved_config": "config_resolved.yaml (written by inside.sh)", "container": cname,
}, open(path, "w"), indent=2)
EOF

if [ "$MODE" = eval ]; then
  DEV=(--gpus all --shm-size 32g -e MUJOCO_GL=egl -e PYOPENGL_PLATFORM=egl -e NVIDIA_DRIVER_CAPABILITIES=all)
else
  DEV=(--cpus 4 --memory 12g --shm-size 8g -e MUJOCO_GL=osmesa -e PYOPENGL_PLATFORM=osmesa)
fi
"${D[@]}" run -d --pull never "${DEV[@]}" --network none --name "$C" \
  -e HF_HUB_OFFLINE=1 -e TRANSFORMERS_OFFLINE=1 -e HOST_UID="$(id -u)" -e HOST_GID="$(id -g)" \
  -e LP_INITSTATE=1 -e LP_NULLSPACE="$NSV" -e LP_PHASE="$COND" \
  --mount type=volume,src=t03-smoke-data,dst=/data \
  --mount type=volume,src=t03-liberoplus-assets,dst=/lp_vol,readonly \
  --mount type=bind,src="$SMOKE",dst=/smoke,readonly \
  --mount type=bind,src="$LP",dst=/lp,readonly \
  --mount type=bind,src="$OUT",dst=/out \
  --entrypoint /bin/bash "$IMG" /lp/nullspace/phase/inside.sh "$MODE" "$NAME" "$@" > /dev/null || exit 1
echo "started $C -> $OUT"

# Host RAM and env-worker RSS every 2 s while the container runs (as ../run.sh).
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
python3 - "$OUT" "$MODE" <<'EOF'
import datetime as dt, json, os, re, sys
out, mode = sys.argv[1], sys.argv[2]
meta = json.load(open(f"{out}/launch.json"))
state = json.load(open(f"{out}/docker_inspect.json"))[0]["State"]
def t(s):  # Docker RFC3339 with nanoseconds, UTC
    s = re.sub(r"(\.\d{6})\d*", r"\1", s).replace("Z", "+00:00")
    return dt.datetime.fromisoformat(s).astimezone()
start, end = t(state["StartedAt"]), t(state["FinishedAt"])
meta.pop("container", None)
hours = round((end - start).total_seconds() / 3600, 3)
meta.update({
    "start": start.isoformat(timespec="seconds"), "end": end.isoformat(timespec="seconds"),
    "exit_code": state["ExitCode"], "oom_killed_by_docker": state["OOMKilled"],
    "stopped_by_watchdog": os.path.exists(f"{out}/watchdog_stop.txt"),
    "gpu": "1x RTX 5090" if mode == "eval" else "none (CPU)",
    "gpu_hours": hours if mode == "eval" else 0, "wall_hours": hours,
})
json.dump(meta, open(f"{out}/run_meta.json", "w"), indent=2)
print(f"run_meta: {out}/run_meta.json (exit {state['ExitCode']})")
EOF
"${D[@]}" rm "$C" > /dev/null
notify-send "t03 (c) phase $NAME 끝" "exit $EXIT — $OUT" 2> /dev/null || true
exit "$EXIT"
