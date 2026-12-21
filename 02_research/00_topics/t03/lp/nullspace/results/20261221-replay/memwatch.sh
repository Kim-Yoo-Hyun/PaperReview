#!/usr/bin/env bash
# 2 s memory samples of the replay container (cgroup memory.current, oom_kill); notice on an OOM kill.
CG=/sys/fs/cgroup/system.slice/docker-cdeb1d962feb582bdae3464dd35e0b16dde3925b7641c01e8cdcd61ce450e0c5.scope; OUT=/home/hlab/hlab/01_self/02_research/00_topics/t03/lp/nullspace/results/20261221-replay/mem.csv; told=0
echo "time,mem_gib,oom_kill" > $OUT
while [ -e $CG/memory.current ]; do
  m=$(awk '{printf "%.3f", $1/2^30}' $CG/memory.current 2>/dev/null) || break
  k=$(awk '/^oom_kill /{print $2}' $CG/memory.events 2>/dev/null)
  echo "$(date +%H:%M:%S),$m,$k" >> $OUT
  if [ "${k:-0}" -gt 0 ] && [ $told = 0 ]; then notify-send "t03 (c) CPU 재생" "OOM kill in replay container ($m GiB)"; told=1; fi
  sleep 2
done
