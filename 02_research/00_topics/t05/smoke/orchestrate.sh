#!/usr/bin/env bash
# Stage-R plan beside the t03 retest (user decision 2026-12-17, option 1):
#  each start waits until host RAM <= 50 GiB for 60 s; guard.sh kills only our container above 55 GiB,
#  then we wait again. Phase 1: few-demo RAM measurement (10 tasks x 3 demos, output discarded).
#  Phase 2 (only if phase 1 finished and its cgroup peak < 6 GiB): run.sh plan r50[-aN].
#  The plan is seeded and deterministic, so a killed attempt is simply rerun.
set -u
H=/tmp/claude-1001/s/333993543735/scratchpad/plan
SM=/home/hlab/hlab/01_self/02_research/00_topics/t05/smoke
D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)
X=/smoke/results/20261214-render-iii-d30/summary.json
DEADLINE=$(( $(date +%s) + 10 * 3600 )); MAXTRY=12
echo $$ > "$H/orchestrate.pid"
log() { echo "$(date '+%F %T') $*"; }

# phase 1
peak=""
for n in $(seq $MAXTRY); do
  bash "$H/hold.sh" 50 60 "$DEADLINE" || { log "phase 1: deadline before attempt $n"; exit 3; }
  C=t05-plancheck-mem-$n
  "${D[@]}" run -d --pull never --network none --name "$C" \
    --memory 6g --memory-swap 6g --cpus 4 --oom-score-adj 1000 \
    -u "$(id -u):$(id -g)" -e MUJOCO_GL=osmesa -e PYOPENGL_PLATFORM=osmesa -e NUMBA_CACHE_DIR=/tmp/numba -e HOME=/tmp \
    --mount type=volume,src=t05-libero,dst=/data/libero,readonly \
    --mount type=bind,src="$SM",dst=/smoke,readonly -w /smoke --entrypoint python t05:0.1 \
    -B render.py --data-root /data/libero --out /tmp/plancheck --condition ivr --delta-mm 30 --radius-mm 50 \
    --plan-shifts --base-exclude "$X" --max-demos 3 > /dev/null || { log "phase 1: docker run failed"; exit 4; }
  log "phase 1 attempt $n: started $C"
  bash "$H/guard.sh" "$C" "$H/measure_mem_$n.csv" 55
  code=$("${D[@]}" wait "$C"); oom=$("${D[@]}" inspect -f '{{.State.OOMKilled}}' "$C")
  "${D[@]}" logs "$C" > "$H/measure_$n.log" 2>&1; "${D[@]}" rm "$C" > /dev/null
  p=$(awk -F, 'NR>1 && $2!="KILLED"{p=$5} END{print p}' "$H/measure_mem_$n.csv")
  h=$(awk -F, 'NR>1 && $2!="KILLED"{if($2>h)h=$2} END{print h}' "$H/measure_mem_$n.csv")
  log "phase 1 attempt $n: exit $code, OOMKilled $oom, cgroup peak ${p} GiB, host max ${h} GiB, $(grep -c 'after .* draws' "$H/measure_$n.log") demos planned"
  if grep -q KILLED "$H/measure_mem_$n.csv"; then log "phase 1 attempt $n: killed by guard (host > 55 GiB), waiting again"; continue; fi
  if [ "$oom" = true ]; then log "phase 1: OOM at 6 GiB, the plan does not fit; stop"; exit 5; fi
  if [ "$code" != 0 ] || ! grep -q '^done:' "$H/measure_$n.log"; then log "phase 1: failed (exit $code), see measure_$n.log; stop"; exit 6; fi
  peak=$p; break
done
[ -n "$peak" ] || { log "phase 1: no finished attempt in $MAXTRY tries"; exit 7; }
awk -v p="$peak" 'BEGIN{exit !(p<6)}' || { log "phase 1: peak $peak GiB >= 6; stop"; exit 8; }
G2=$(awk -v p="$peak" 'BEGIN{g=55-p-1; if(g>50)g=50; printf "%.2f", g}')
log "phase 1 done: peak $peak GiB < 6; phase 2 gate $G2 GiB"

# phase 2
cd "$SM" || exit 9
for n in $(seq $MAXTRY); do
  bash "$H/hold.sh" "$G2" 60 "$DEADLINE" || { log "phase 2: deadline before attempt $n"; exit 10; }
  NAME=r50; [ "$n" -gt 1 ] && NAME=r50-a$n
  ./run.sh plan "$NAME" --condition ivr --delta-mm 30 --radius-mm 50 --base-exclude "$X" > "$H/run_$n.txt" 2>&1 &
  RP=$!
  log "phase 2 attempt $n: run.sh plan $NAME (pid $RP)"
  bash "$H/guard.sh" "t05-plan-$NAME" "$H/plan_mem_$n.csv" 55
  wait $RP; log "phase 2 attempt $n: $(tail -1 "$H/run_$n.txt")"
  if grep -q KILLED "$H/plan_mem_$n.csv"; then log "phase 2 attempt $n: killed by guard (host > 55 GiB), waiting again"; continue; fi
  log "phase 2 finished: $(awk -F, 'NR>1{if($2>h)h=$2; p=$5} END{printf "host max %.2f GiB, cgroup peak %s GiB", h, p}' "$H/plan_mem_$n.csv")"
  exit 0
done
log "phase 2: no finished attempt in $MAXTRY tries"; exit 11
