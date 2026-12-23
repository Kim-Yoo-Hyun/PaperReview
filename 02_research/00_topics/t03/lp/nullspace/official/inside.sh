#!/usr/bin/env bash
# Runs in t03-lpo:0.1 (called by run.sh): policy servers on localhost, then the simulator clients in
# shards, then parse.py. LPO_COND=N|U|I is read by shim/ (clients only).
#   inside.sh check evo1|smolvla   CPU: Evo-1 4 Robot tasks, 30 steps, stub server; SmolVLA 2 tasks, 11 steps, model on CPU
#   inside.sh smoke evo1|smolvla   GPU: first 12 Light Conditions tasks, full length (no Robot task)
#   inside.sh eval  evo1|smolvla   GPU: the 350 Robot tasks
set -uo pipefail
MODE=$1; POL=$2
H=/ns/official OUT=/out
trap 'chown -R "${HOST_UID:-0}:${HOST_GID:-0}" /out' EXIT
case $MODE in
  check) CAT=robot LIMIT=4  SHARDS=2 SERVERS=1 STEPS=30 ;;
  smoke) CAT=light LIMIT=12 SHARDS=6 SERVERS=2 STEPS= ;;
  eval)  CAT=robot LIMIT=0  SHARDS=6 SERVERS=2 STEPS= ;;
  *) echo "bad mode $MODE" >&2; exit 2 ;;
esac
case $POL in
  evo1)    SRV=(/opt/venv/evo1/bin/python $H/evo1_server.py); FLAG=--stub ;;
  smolvla) SRV=(/opt/venv/t05/bin/python $H/smolvla_server.py); FLAG=--cpu ;;
  *) echo "bad policy $POL" >&2; exit 2 ;;
esac
[ "$MODE" = check ] || FLAG=
# CPU check with the real SmolVLA: 2 tasks, 11 steps (two action chunks), 4 threads (the container has 4 CPUs).
[ "$MODE:$POL" = check:smolvla ] && { LIMIT=2 STEPS=11; export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4; }

unset VIRTUAL_ENV PYTHONPATH
pids=()
# transformers copies InternVL3's model code into HF_MODULES_CACHE (default HF_HOME/modules, read-only here).
# Evo-1 server only: /pyshim is t03/smoke/pyshim, as in sections 1-3 (the image's flash-attn has no RTX 5090
# kernels, so standard attention with flash-attn's masking; its RLinf patches never load here).
[ "$POL" = evo1 ] && SHIM=/pyshim || SHIM=
for ((s = 0; s < SERVERS; s++)); do
  PYTHONPATH=$SHIM HF_MODULES_CACHE=/tmp/hf_modules$s "${SRV[@]}" $((9003 + s)) $FLAG > $OUT/server$s.log 2>&1 &
  pids+=($!)
done
for ((s = 0; s < SERVERS; s++)); do
  for ((i = 0; i < 300; i++)); do
    grep -q 'server ready' $OUT/server$s.log && break
    kill -0 "${pids[$s]}" 2> /dev/null || { echo "server $s died" >&2; exit 3; }
    sleep 2
  done
  grep -q 'server ready' $OUT/server$s.log || { echo "server $s not ready" >&2; exit 3; }
done

export LIBERO_CONFIG_PATH=/opt/lpo/cfg PYTHONPATH=$H/shim LPO_LOG=$OUT/shim.jsonl LPO_SETTLE=10 OMP_NUM_THREADS=2
cl=()
for ((k = 0; k < SHARDS; k++)); do
  port=$((9003 + k % SERVERS))
  if [ "$POL" = evo1 ]; then
    timeout 4h /opt/venv/lpo/bin/python $H/evo1_client.py $CAT $k $SHARDS $LIMIT --suite libero_spatial \
      --server-url ws://127.0.0.1:$port --output-dir $OUT/client$k ${STEPS:+--max-steps $STEPS} > $OUT/client$k.log 2>&1 &
  else
    timeout 4h /opt/venv/lpo/bin/python $H/smolvla_client.py $CAT $k $SHARDS $LIMIT $port $OUT/client$k.txt $STEPS \
      > $OUT/client$k.log 2>&1 &
  fi
  cl+=($!)
done
rc=0
for p in "${cl[@]}"; do wait "$p" || rc=1; done
kill "${pids[@]}" 2> /dev/null
unset PYTHONPATH
/opt/venv/lpo/bin/python -I $H/parse.py $OUT "$POL" $CAT $LIMIT /ns/../spatial_categories.csv 2>&1 | tee $OUT/parse.log
[ "${PIPESTATUS[0]}" = 0 ] || rc=1
exit $rc
