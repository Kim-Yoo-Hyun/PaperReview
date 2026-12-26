#!/usr/bin/env bash
# t06 stage 2, short checks before the main runs. Plan: ../README.md   setsid -f bash stage2b.sh
# 1. OpenTrashCan, 5 scenes with each model (noise seed 41, not used in the main runs)
# 2. five of the 17 two-table scenes whose three Psi0 repeats disagreed (random.Random(0).sample: L2-2 L2-3 L0-2 L1-0 L1-5),
#    twice with the same noise, in separate processes
TC=G1WholebodyOpenTrashCanTeleop-v0; S='sim on-query gap -'
cd "$(dirname "${BASH_SOURCE[0]}")" && exec bash chain.sh stage2b \
  "psi0:$TC trash-try dr-level-2 0 5 $S n41" \
  "pi05:$TC trash-try dr-level-2 0 5 $S n41" \
  "psi0 same-L0a dr-level-0 2 1 $S n42" "psi0 same-L1a dr-level-1 0,5 2 $S n42" "psi0 same-L2a dr-level-2 2,3 2 $S n42" \
  "psi0 same-L0b dr-level-0 2 1 $S n42" "psi0 same-L1b dr-level-1 0,5 2 $S n42" "psi0 same-L2b dr-level-2 2,3 2 $S n42"
