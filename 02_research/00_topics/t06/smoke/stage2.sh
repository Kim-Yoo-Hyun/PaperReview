#!/usr/bin/env bash
# t06 stage 2, main runs: 30 scenes x 3 repeats for each task and model. Plan: ../README.md   setsid -f bash stage2.sh
# Psi0 on the two tables is not run again: 20261226-psi0-L{0,1,2}now{1,2,3} are used. pi0.5 on OpenTrashCan has third-party weights.
TC=G1WholebodyOpenTrashCanTeleop-v0; S='sim on-query gap -'; R=()
for k in 1 2 3; do for l in 0 1 2; do
  R+=("pi05 table-L$l-$k dr-level-$l 0 10 $S n$((41 + k))" "psi0:$TC trash-L$l-$k dr-level-$l 0 10 $S n$((41 + k))" "pi05:$TC trash-L$l-$k dr-level-$l 0 10 $S n$((41 + k))")
done; done
cd "$(dirname "${BASH_SOURCE[0]}")" && exec bash chain.sh stage2 "${R[@]}"
