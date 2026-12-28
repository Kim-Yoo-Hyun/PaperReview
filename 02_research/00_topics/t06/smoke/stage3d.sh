#!/usr/bin/env bash
# t06 stage 3, after the main runs: can the first image be made identical between runs? At most one hour. Plan: ../README.md#3단계
#   setsid -f bash stage3d.sh        waits for the end of chain_stage3, then runs each variant in newly started simulators without a policy
# Scenes of the evaluation set (level 2): 0, 3, 9 and 0 again; the runs with -3 take another order.
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1; SM=$PWD; O=results/stage3; L=$O/same_log.txt; T=G1WholebodyLocomotionPickBetweenTablesTeleop-v0
until grep -q "chain done\|chain stopped" results/chain_stage3.txt 2>/dev/null; do sleep 20; done; sleep 10
START=$(date +%s); echo "$(date -Iseconds) start" >> $L; RUNS=()
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock); vol() { echo --mount "type=volume,src=$1,dst=$2${3:+,$3}"; }; V=/workspace/simple/.venv
one() {   # <variant>-<k> <settings> <wait|no-wait> <scenes>
  [ $(($(date +%s) - START)) -gt 3000 ] && { echo "$(date -Iseconds) no time left for $1" >> $L; return; }
  local r; r="$(date +%Y%m%d)-same-$1"; echo "$(date -Iseconds) start $r $2 $3 $4" >> $L
  "${D[@]}" run --rm --name "t06-sim-same-$1" --gpus all --network none --shm-size 16g --memory 40g --workdir /workspace/simple \
    $(vol t06-official /official readonly) $(vol t06-src /workspace/simple/src readonly,volume-subpath=SIMPLE/src) $(vol t06-src /workspace/simple/scripts readonly,volume-subpath=SIMPLE/scripts) \
    $(vol t06-simple-data /workspace/simple/data) $(vol t06-kit $V/lib/python3.12/site-packages/omni/cache) $(vol t06-ov /root/.cache/ov) $(vol t06-nv /root/.nv/ComputeCache) $(vol t06-warp /root/.cache/warp) $(vol t06-runs /runs) \
    --mount "type=bind,src=$SM,dst=/smoke,readonly" -e PYTHONDONTWRITEBYTECODE=1 -e OMNI_KIT_ACCEPT_EULA=Y -e MUJOCO_GL=egl -e NVIDIA_DRIVER_CAPABILITIES=compute,utility,graphics --entrypoint uv simple:20261027 \
    run --no-sync python /smoke/render_same.py run "$2" "$3" -- --clock sim --settle-only --subframes gap --scenes "$4" --traj "/runs/_traj/$r" -- simple/$T psi0_decoupled_wbc dr-level-2 --host=127.0.0.1 --port=22085 \
    --sim-mode=mujoco_isaac --headless --data-format=lerobot --data-dir=/official/SIMPLE-eval/$T/dr-level-2 --eval-dir="/runs/$r/out" --video-dir="/runs/$r/videos" --isaac-render=on-query --episode-start=0 --num-episodes=$(tr , "\n" <<< "$4" | wc -l) > "$O/tmp/$r.txt" 2>&1
  echo "$(date -Iseconds) exit $? $r" >> $L; grep "render_same" "$O/tmp/$r.txt" | sort | uniq -c >> $L; RUNS+=("$r")
}
compare() { "${D[@]}" run --rm --network none $(vol t06-runs /runs readonly) --mount "type=bind,src=$SM,dst=/smoke,readonly" --entrypoint /workspace/.venv-psi/bin/python psi:sm120 -I /smoke/render_same.py compare /runs/_traj "${RUNS[@]}" > $O/same_image.txt 2>&1; }
mkdir -p $O/tmp; C='"/rtx/rtpt/cached/enabled": false, "/rtx/rtpt/lightcache/cached/enabled": false'
for k in 1 2; do one base-$k '{}' no-wait 0,3,9,0; done
for k in 1 2; do one nocache-$k "{$C}" no-wait 0,3,9,0; done; one nocache-3 "{$C}" no-wait 9,0,3,0; compare
if ! grep -q "'nocache': True" $O/same_image.txt; then
  for k in 1 2; do one nocachewait-$k "{$C}" wait 0,3,9,0; done; one nocachewait-3 "{$C}" wait 9,0,3,0; compare
fi
if ! grep -q "'nocache': True\|'nocachewait': True" $O/same_image.txt; then
  for k in 1 2; do one nocachefxaa-$k "{$C, \"/rtx/post/aa/op\": 1}" wait 0,3,9,0; done; compare
fi
# 2026-12-28: /rtx/post/aa/op did not hold in the two nocachefxaa runs (read back as 3), so they repeat nocachewait. render_same.py now sets it again right before
# drawing; these two runs were added by hand at 14:55, with 9 minutes left. It reads 1 before and 3 after drawing, so this variant stays untested.
for k in 1 2; do one nocacheaa-$k "{$C, \"/rtx/post/aa/op\": 1}" wait 3,9; done; compare
echo "$(date -Iseconds) done" >> $L; notify-send "t06 same image" "$(grep IDENTICAL $O/same_image.txt)" 2>/dev/null || true
