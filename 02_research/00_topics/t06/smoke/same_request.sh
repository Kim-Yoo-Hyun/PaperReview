#!/usr/bin/env bash
# t06 stage 2, added check 3: one stored first request of L1-5 goes to Psi0 five times, each time to a newly started server
# (twice per start), then five times to one running server, which also gets the other run's request and the two mixtures.
#   bash same_request.sh        after stage2c.sh; outputs in the volume t06-runs, /runs/_same; table by same_request.py show
set -u
SM=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd); D=(env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock)
T=g1wholebodylocomotionpickbetweentablesteleop-v0; P0=/pinned/Psi0; PY=/workspace/.venv-psi/bin/python; N=t06-srv-same; OUT=/runs/_same
A=${A:?run a}; B=${B:?run b}; EP=${EP:-001}
for k in 1 2 3 4 5 6; do
  "${D[@]}" run -d --name $N --gpus all --shm-size 8g --memory 24g --workdir /cache --mount type=volume,src=t06-official,dst=/official,readonly \
    --mount type=volume,src=t06-src,dst=/pinned,readonly --mount type=volume,src=t06-cache,dst=/cache --mount type=volume,src=t06-runs,dst=/runs \
    --mount "type=bind,src=$SM,dst=/smoke,readonly" -e HF_HOME=/cache/hf -e HF_HUB_OFFLINE=1 -e PSI_HOME=/cache/psi_home \
    -e PYTHONPATH=$P0/src:$P0/src/openpi/openpi-client/src -e PYTHONDONTWRITEBYTECODE=1 -e TOKENIZERS_PARALLELISM=false -e NO_ALBUMENTATIONS_UPDATE=1 \
    -e OMP_NUM_THREADS=8 -e WANDB_MODE=disabled --entrypoint $PY psi:sm120 /smoke/serve_seed.py 42 $P0/src/psi/deploy/serve_psi0_simple.py \
    --host 0.0.0.0 --port 22085 --policy=psi0 --run-dir=/official/weights/psi0/simple-checkpoints/$T.simple.flow1000.cosine.lr1.0e-04.b64.gpus4.2604081126 \
    --ckpt-step=40000 --action-exec-horizon=24 --rtc > /dev/null || exit 1
  for i in $(seq 300); do
    "${D[@]}" exec $N $PY -c "import urllib.request as u;u.urlopen('http://127.0.0.1:22085/health',timeout=2)" > /dev/null 2>&1 && break
    [ "$("${D[@]}" inspect -f '{{.State.Running}}' $N)" = true ] || { echo "server died"; "${D[@]}" logs --tail 20 $N; exit 1; }; sleep 1
  done
  [ $k -le 5 ] && W="A A" || W="A A A A A B Ab Ba"
  "${D[@]}" exec $N $PY /smoke/same_request.py ask /runs/_traj/$A/request_ep$EP.json /runs/_traj/$B/request_ep$EP.json $OUT/server$k.npz $W
  "${D[@]}" stop -t 10 $N > /dev/null; "${D[@]}" rm $N > /dev/null
done
