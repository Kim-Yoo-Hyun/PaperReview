#!/usr/bin/env bash
# t03 retest launcher (host side): one job in t03-lp:0.1.5, detached, then run_meta.json.
# Nothing is installed on the host. ../smoke/ and ../lp/ scripts are used unchanged.
#
#   run.sh train    <name> [hydra overrides...]  GRPO training, LIBERO-Plus Spatial (GPU)
#   run.sh eval     <name> [hydra overrides...]  one evaluation of all 2,402 tasks (trial 0,
#                                                350 steps) by ../lp/inside.sh, the path of
#                                                sp350-init (GPU)
#   run.sh cpucheck <name> [hydra overrides...]  ../lp/check1.py on this training config:
#                                                one group of 8 train-mode envs, two resets
#                                                (CPU, OSMesa, no GPU, no policy)
#
# The saved initial state is always restored (LP_INITSTATE=1, ../lp/initshim/).
# Results:     results/<YYYYMMDD>-<name>/ (log, config_resolved.yaml, mem.csv, launch.json,
#              docker_inspect.json, run_meta.json; eval adds episodes.csv, per_category.csv,
#              summary.json from ../lp/parse.py)
# Checkpoints: Docker volume t03-smoke-data, /runs/rt-<name>/ (train)
set -uo pipefail

RT=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
LP=$(cd "$RT/../lp" && pwd)
SMOKE=$(cd "$RT/../smoke" && pwd)
IMG=t03-lp:0.1.5
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)
STEPS=350

MODE=${1:?mode: train|eval|cpucheck}; NAME=${2:?run name}; shift 2
case $MODE in train|eval|cpucheck) ;; *) echo "unknown mode $MODE" >&2; exit 2 ;; esac
OUT="$RT/results/$(date +%Y%m%d)-$NAME"
C="t03-rt-$NAME"
if [ -e "$OUT/launch.json" ]; then echo "exists: $OUT" >&2; exit 2; fi

# An eval of a trained checkpoint must not fall back to the SFT weights: check the file first.
CKPT=$(printf '%s\n' "$@" | sed -n 's/^runner\.ckpt_path=//p' | tail -1)
if [ "$MODE" = eval ] && [ -n "$CKPT" ]; then
  "${D[@]}" run --rm --pull never --network none \
    --mount type=volume,src=t03-smoke-data,dst=/data,readonly \
    --entrypoint /usr/bin/test "$IMG" -s "$CKPT" || { echo "checkpoint missing: $CKPT" >&2; exit 2; }
fi
mkdir -p "$OUT"

# Scripts this job runs; their sha256 and uncommitted state go into launch.json.
FILES=(retest/run.sh retest/inside.sh lp/inside.sh lp/parse.py lp/check1.py
       lp/initshim/sitecustomize.py lp/spatial_categories.csv smoke/pyshim/sitecustomize.py)
python3 - "$OUT/launch.json" "$RT/.." "$(git -C "$RT" rev-parse HEAD)" "$IMG" \
  "$("${D[@]}" image inspect --format '{{.Id}}' "$IMG")" "$MODE" "$NAME" "$C" "$STEPS" "$CKPT" \
  "$(cd "$RT/.." && git status --porcelain -- "${FILES[@]}")" "${#FILES[@]}" "${FILES[@]}" "$@" <<'EOF'
import hashlib, json, sys
(path, t03, commit, img, image_id, mode, name, cname, steps, ckpt, dirty, nfiles, *rest) = sys.argv[1:]
files, ov = rest[:int(nfiles)], rest[int(nfiles):]
seeds = [o for o in ov if o.split("=", 1)[0] in ("actor.seed", "env.train.seed", "env.eval.seed")]
json.dump({
    "commit": commit, "dirty": [l for l in dirty.splitlines() if l],
    "sha256": {f: hashlib.sha256(open(f"{t03}/{f}", "rb").read()).hexdigest() for f in files},
    "image": img, "image_id": image_id,
    "base_image": "rlinf/rlinf@sha256:b5563d95f681478555c4af63ca988b19d1a113306dbdee15a79fff47d320b5cb",
    "mode": mode, "name": name, "overrides": ov, "lp_initstate": 1,
    "max_steps": int(steps), "ckpt_path": ckpt or None,
    "seed": " ".join(seeds) or "config default (see config_resolved.yaml)",
    "resolved_config": "config_resolved.yaml (written in the container)", "container": cname,
}, open(path, "w"), indent=2)
EOF

COMMON=(--pull never --network none --name "$C"
  -e HF_HUB_OFFLINE=1 -e TRANSFORMERS_OFFLINE=1 -e HOST_UID="$(id -u)" -e HOST_GID="$(id -g)" -e LP_INITSTATE=1
  --mount type=volume,src=t03-liberoplus-assets,dst=/lp_vol,readonly
  --mount type=bind,src="$SMOKE",dst=/smoke,readonly
  --mount type=bind,src="$LP",dst=/lp,readonly
  --mount type=bind,src="$OUT",dst=/out)
GPU=(--gpus all --shm-size 32g -e MUJOCO_GL=egl -e PYOPENGL_PLATFORM=egl -e NVIDIA_DRIVER_CAPABILITIES=all
  --mount type=volume,src=t03-smoke-data,dst=/data)
case $MODE in
  # Same container as ../lp/run.sh with LP_INITSTATE=1 (the sp350-init command).
  eval) RUN=("${COMMON[@]}" "${GPU[@]}" --entrypoint /bin/bash "$IMG" /lp/inside.sh "rt-$NAME" "$STEPS" "$@") ;;
  train) RUN=("${COMMON[@]}" "${GPU[@]}" --mount type=bind,src="$RT",dst=/retest,readonly
              --entrypoint /bin/bash "$IMG" /retest/inside.sh train "$NAME" "$@") ;;
  # As the 2026-12-14 CPU check (../lp/results/20261214-initstate): no GPU, /data read-only.
  cpucheck) RUN=("${COMMON[@]}" --shm-size 8g -e MUJOCO_GL=osmesa -e PYOPENGL_PLATFORM=osmesa
                 --mount type=volume,src=t03-smoke-data,dst=/data,readonly
                 --mount type=bind,src="$RT",dst=/retest,readonly
                 --entrypoint /bin/bash "$IMG" /retest/inside.sh cpucheck "$NAME" "$@") ;;
esac
"${D[@]}" run -d "${RUN[@]}" > /dev/null || exit 1
echo "started $C -> $OUT"

# Host RAM and env-worker RSS every 2 s while the container runs (as ../lp/run.sh). In
# cpucheck the env workers are children of the check1.py process, so env_procs stays 0
# there and host_used_gib is the number to read.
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
out, mode = sys.argv[1:]
meta = json.load(open(f"{out}/launch.json"))
state = json.load(open(f"{out}/docker_inspect.json"))[0]["State"]
def t(s):  # Docker RFC3339 with nanoseconds, UTC
    s = re.sub(r"(\.\d{6})\d*", r"\1", s).replace("Z", "+00:00")
    return dt.datetime.fromisoformat(s).astimezone()
start, end = t(state["StartedAt"]), t(state["FinishedAt"])
hours = round((end - start).total_seconds() / 3600, 3)
meta.pop("container", None)
meta.update({
    "start": start.isoformat(timespec="seconds"), "end": end.isoformat(timespec="seconds"),
    "exit_code": state["ExitCode"], "oom_killed_by_docker": state["OOMKilled"],
    "stopped_by_watchdog": os.path.exists(f"{out}/watchdog_stop.txt"),
    "gpu": "none (CPU, OSMesa)" if mode == "cpucheck" else "1x RTX 5090",
    "gpu_hours": 0 if mode == "cpucheck" else hours, "wall_hours": hours,
})
json.dump(meta, open(f"{out}/run_meta.json", "w"), indent=2)
print(f"run_meta: {out}/run_meta.json (exit {state['ExitCode']})")
EOF
"${D[@]}" rm "$C" > /dev/null
exit "$EXIT"
