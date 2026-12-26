#!/usr/bin/env bash
# t06 stage 1 checks (criteria in ../README.md). Exit 0 only if the criterion holds, so chain.sh stops otherwise.
#   checks.sh replay <out name> <fast run,run..> <slow run,run..>   criterion 1: >= 16 of 20 twice, at most 2 split
#   checks.sh pi05                                                  criterion 2: the April values fit best
set -euo pipefail
SM=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd); O="$SM/results/stage1"; mkdir -p "$O"
ME=(--rm --network none --user "$(id -u):$(id -g)" --mount "type=bind,src=$SM,dst=/smoke,readonly" --mount "type=bind,src=$O,dst=/out")
case $1 in
  replay) docker run "${ME[@]}" --mount type=volume,src=t06-runs,dst=/runs,readonly --entrypoint /workspace/.venv-psi/bin/python psi:sm120 \
      -I /smoke/compare_replays.py /runs "/out/$2.json" "F=$3" "S=$4"
    python3 -I -c 'import json,sys; o=json.load(open(sys.argv[1])); s,n=o["success"],o["n"]; ok=n=={"F":20,"S":20} and min(s.values())>=16 and len(o["split"])<=2; print("criterion 1:", s, "split", o["split"], "PASS" if ok else "FAIL"); sys.exit(not ok)' "$O/$2.json" ;;
  pi05) docker run --name t06-pi05-stats "${ME[@]}" --user 0:0 --gpus all --shm-size 8g --memory 40g --mount type=volume,src=t06-official,dst=/official,readonly \
      --mount type=volume,src=t06-src,dst=/pinned,readonly --mount type=volume,src=t06-cache,dst=/cache,readonly --tmpfs /tmp:rw,exec -e HOME=/tmp -e USER=t06 -e PSI_HOME=/cache/psi_home -e HF_HOME=/cache/hf -e HF_HUB_OFFLINE=1 \
      -e PYTHONPATH=/pinned/Psi0/src:/pinned/Psi0/src/openpi/openpi-client/src -e PYTHONDONTWRITEBYTECODE=1 --workdir /tmp \
      --entrypoint /workspace/.venv-openpi/bin/python t06-openpi:0.1 /smoke/pi05_stats_check.py /official /out/pi05_fit.json "$(id -u):$(id -g)"   # root like the policy server; the output goes to the caller
    python3 -I -c 'import json,sys; r={k:v["error"] for k,v in json.load(open(sys.argv[1]))["result"].items()}; ok=r["april"]<r["current"] and r["april_run"]>=0.95*r["april"]; print("criterion 2:", r, "PASS" if ok else "FAIL"); sys.exit(not ok)' "$O/pi05_fit.json" ;;
  *) echo "unknown check" >&2; exit 2 ;;
esac
