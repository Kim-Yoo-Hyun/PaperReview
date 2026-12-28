#!/usr/bin/env bash
# t06 stage 3: from recorded runs to the table, without a session.   stage3_after.sh <label> <pattern of run names after the date>
# Writes results/stage3/<label>_*.txt|json and /runs/_feat/<run>; sheets of the first images go to results/stage3/tmp/<label>_first/ (not in Git).
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"; SM=$PWD; O=results/stage3; L=$1; mkdir -p "$O/tmp/$1_first"
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock run --rm --network none -e PYTHONDONTWRITEBYTECODE=1 --mount "type=bind,src=$SM,dst=/smoke,readonly")
mapfile -t R < <(cd results && ls -d 2026*-$2 | sort); echo "runs: ${#R[@]}"
P=("${D[@]}" --user "$(id -u):$(id -g)" --mount type=volume,src=t06-runs,dst=/runs,readonly --mount type=volume,src=t06-official,dst=/official,readonly --mount "type=bind,src=$SM/$O,dst=/o" --entrypoint /workspace/.venv-psi/bin/python psi:sm120 -I)
"${D[@]}" --workdir /workspace/simple --mount type=volume,src=t06-runs,dst=/runs --entrypoint uv simple:20261027 run --no-sync python /smoke/features.py /runs/_feat G1WholebodyLocomotionPickBetweenTablesTeleop-v0/dr-level-2-new "${R[@]}" 2>&1 | grep -v "^Hack" | tee "$O/$1_features.txt"
"${P[@]}" /smoke/stage3_table.py /runs/_feat /o/selected.json "/o/$1_stages.json" "${R[@]}" | tee "$O/$1_table.txt"
"${P[@]}" /smoke/object_start.py /runs "/o/$1_object_start.json" "${R[@]}" > "$O/$1_object_start.txt"
"${P[@]}" /smoke/first_images.py /runs /official "/o/tmp/$1_first" "${R[@]}" > "$O/$1_first_images.txt"; mv "$O/tmp/$1_first/first_images.json" "$O/$1_first_images.json"
notify-send "t06 stage 3 ($1)" "$(grep -E "^VERDICT|^place" "$O/$1_table.txt")" 2>/dev/null || true
