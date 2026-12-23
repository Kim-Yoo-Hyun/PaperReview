#!/usr/bin/env bash
# README.md section 5, CPU check of all 350 Robot tasks without a policy: poses.py under U and I.
#   poses.sh   -> results/<date>-poses/{U,I}.jsonl, {U,I}-shim.jsonl, run_meta.json (no network, no GPU)
set -uo pipefail
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd); LP=$(dirname "$(dirname "$HERE")")
IMG=t03-lpo:0.1 C=t03-lpo-poses OUT=$HERE/results/$(date +%Y%m%d)-poses SHARDS=${SHARDS:-50}  # 7 tasks a process: memory grows with every environment
[ -e "$OUT" ] && { echo "exists: $OUT" >&2; exit 2; }
mkdir -p "$OUT"
D=(docker --host unix:///var/run/docker.sock)
START=$(date -Iseconds) COMMIT=$(git -C "$HERE" rev-parse HEAD)
DIRTY=$(git -C "$HERE" status --porcelain -- "$HERE" "$HERE/../null_target.py" | grep -v results/)
"${D[@]}" run --name "$C" --pull never --network none --cpus 20 --memory 24g -e HOST="$(id -u):$(id -g)" -e SHARDS="$SHARDS" \
  -e MUJOCO_GL=osmesa -e PYOPENGL_PLATFORM=osmesa -e LIBERO_CONFIG_PATH=/opt/lpo/cfg -e OMP_NUM_THREADS=1 \
  -v t03-liberoplus-assets:/lp_vol:ro -v "$LP":/lp:ro -v "$OUT":/out --entrypoint /bin/bash "$IMG" -c '
  ln -s /lp/nullspace /ns; trap "chown -R $HOST /out" EXIT
  one() { LPO_COND=$1 LPO_LOG=/out/$1-shim.jsonl PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/ns/official/shim \
    /opt/venv/lpo/bin/python /ns/official/poses.py $2 $SHARDS /out/$1.jsonl > /tmp/$1-$2.log 2>&1 || { tail -5 /tmp/$1-$2.log; return 1; }; }
  export -f one
  for c in U I; do for ((k = 0; k < SHARDS; k++)); do echo $c $k; done; done | xargs -P 16 -L 1 bash -c "one \$0 \$1"' \
  > "$OUT/container.txt" 2>&1
RC=$?
"${D[@]}" inspect "$C" > "$OUT/docker_inspect.json" && "${D[@]}" rm "$C" > /dev/null
python3 - "$OUT" "$START" "$COMMIT" "$DIRTY" "$RC" "$IMG" "$HERE" <<'PY'
import datetime, hashlib, json, pathlib, sys
out, start, commit, dirty, rc, img, here = sys.argv[1:]
s = json.load(open(f"{out}/docker_inspect.json"))[0]
h = lambda p: hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
json.dump({"commit": commit, "dirty": [x for x in dirty.splitlines() if x.strip()], "image": img, "image_id": s["Image"],
           "config": "poses.py under U and I", "seed": 0, "start": start, "end": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
           "exit_code": int(rc), "oom_killed_by_docker": s["State"]["OOMKilled"], "gpu_hours": 0,
           "sha256": {n: h(f"{here}/{n}") for n in ("poses.py", "poses.sh", "shim/sitecustomize.py", "../null_target.py")}},
          open(f"{out}/run_meta.json", "w"), indent=1)
PY
exit $RC
