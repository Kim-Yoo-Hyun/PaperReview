#!/usr/bin/env bash
# (c) CPU replay launcher (README.md, section 1). CPU only: no GPU, no network, 4 CPUs, 8 GB.
# Start detached:  setsid nohup ./run_replay.sh > /dev/null 2>&1 < /dev/null &
# Writes results/<date>-replay/: launch.json, replay.log, replay.jsonl, curves.npz,
# docker_inspect.json, run_meta.json; ends with a desktop notice (notify-send).
set -uo pipefail
NS=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
LP=$(cd "$NS/.." && pwd)
IMG=t03-lp:0.1.5
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)
OUT="$NS/results/$(date +%Y%m%d)-replay"
C=t03-ns-replay
if [ -e "$OUT/launch.json" ]; then echo "exists: $OUT" >&2; exit 2; fi
mkdir -p "$OUT"

python3 - "$OUT/launch.json" "$(git -C "$NS" rev-parse HEAD)" "$(git -C "$NS" status --porcelain -- . | grep -v '^?? .*results/' || true)" \
  "$IMG" "$("${D[@]}" image inspect --format '{{.Id}}' "$IMG")" "$C" "$NS" "$LP" <<'EOF'
import datetime as dt, hashlib, json, sys
path, commit, dirty, img, image_id, cname, ns, lp = sys.argv[1:]
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
json.dump({
    "name": "replay", "purpose": "(c) CPU replay: N (null-space target as reset set it) vs U (synced to the restored pose)",
    "commit": commit, "dirty": [l for l in dirty.splitlines() if l.strip()],
    "sha256": {f: sha(f"{ns}/{f}") for f in ("replay.py", "null_target.py", "run_replay.sh")}
              | {"lp/spatial_categories.csv": sha(f"{lp}/spatial_categories.csv")},
    "image": img, "image_id": image_id, "container": cname,
    "device": "CPU (no GPU), --cpus 4 --memory 8g --network none", "seed": "env.seed(0), trial 0",
    "command": "python /lp/nullspace/replay.py /lp/spatial_categories.csv /out --workers 4",
    "start": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
}, open(path, "w"), indent=2)
EOF

"${D[@]}" run --pull never --name "$C" --network none --cpus 4 --memory 8g \
  -e MUJOCO_GL=osmesa -e PYOPENGL_PLATFORM=osmesa \
  --mount type=volume,src=t03-liberoplus-assets,dst=/lp_vol,readonly \
  --mount type=bind,src="$LP",dst=/lp,readonly \
  --mount type=bind,src="$OUT",dst=/out \
  --entrypoint bash "$IMG" -c "ln -sfn /lp_vol/assets /lp_assets; source /opt/venv/evo1/bin/activate; cd /tmp;
    python /lp/nullspace/replay.py /lp/spatial_categories.csv /out --workers 4 > /out/replay.log 2>&1; s=\$?;
    chown -R $(id -u):$(id -g) /out; exit \$s" > /dev/null 2>&1
EXIT=$?
"${D[@]}" inspect "$C" > "$OUT/docker_inspect.json" 2> /dev/null
"${D[@]}" rm "$C" > /dev/null 2>&1

python3 - "$OUT" "$EXIT" <<'EOF'
import datetime as dt, json, sys
out, code = sys.argv[1], int(sys.argv[2])
meta = json.load(open(f"{out}/launch.json"))
meta.update(end=dt.datetime.now().astimezone().isoformat(timespec="seconds"), exit_code=code, gpu_hours=0)
json.dump(meta, open(f"{out}/run_meta.json", "w"), indent=2)
EOF
notify-send "t03 (c) CPU 재생 끝" "exit $EXIT — $OUT" 2> /dev/null || true
exit "$EXIT"
