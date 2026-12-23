#!/usr/bin/env bash
# Build t03-lpo:0.1 (Dockerfile here). Network, no GPU. Log and exit code: results/<date>-build<suffix>/build.log
# Launch: setsid nohup ./build.sh [suffix] > /dev/null 2>&1 < /dev/null &
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1
O=results/$(date +%Y%m%d)-build${1:-}; mkdir -p "$O"
echo "start $(date +%FT%T)" > "$O/build.log"
docker build --progress plain -t t03-lpo:0.1 . >> "$O/build.log" 2>&1; rc=$?
echo "exit $rc $(date +%FT%T)" >> "$O/build.log"
docker image inspect --format '{{.Id}} {{.Size}}' t03-lpo:0.1 >> "$O/build.log" 2>&1
exit $rc
