#!/usr/bin/env bash
# t06 stage 2, added check 3: why does the first command differ with the same noise? Plan: ../README.md   setsid -f bash stage2c.sh
# The same two scenes as psi0-same-L1a and -L1b (the outcome of L1-5 differed), twice more; sim_eval.py keeps the first request.
# Then same_request.sh sends one stored request to newly started servers.
S='sim on-query gap -'
cd "$(dirname "${BASH_SOURCE[0]}")" && exec bash chain.sh stage2c \
  "psi0 first-L1a dr-level-1 0,5 2 $S n42" "psi0 first-L1b dr-level-1 0,5 2 $S n42"
