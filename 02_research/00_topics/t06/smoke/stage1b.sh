#!/usr/bin/env bash
# t06, before stage 2: start position (18 runs, Psi0) and the replays of the candidate tasks (3 runs). Criteria: ../README.md
#   setsid -f bash stage1b.sh
# The order alternates the two start positions; repeat 1, 2, 3 uses server seed 42, 43, 44 for both.
cd "$(dirname "${BASH_SOURCE[0]}")" && exec bash chain.sh stage1b \
  'psi0 trystart dr-level-0@april 0 1 sim on-query gap - 43' \
  '! D=$(ls -d results/*-psi0-trystart | tail -1); grep -q "^seed 43" $D/server.txt && grep -q "\"exit_code\": 0" $D/run_meta.json && wc -l < $D/episodes.jsonl | grep -qx 1' \
  'psi0 L0now1 dr-level-0 0 10 sim on-query gap - 42' \
  'psi0 L0apr1 dr-level-0@april 0 10 sim on-query gap - 42' \
  'psi0 L1apr1 dr-level-1@april 0 10 sim on-query gap - 42' \
  'psi0 L1now1 dr-level-1 0 10 sim on-query gap - 42' \
  'psi0 L2now1 dr-level-2 0 10 sim on-query gap - 42' \
  'psi0 L2apr1 dr-level-2@april 0 10 sim on-query gap - 42' \
  'psi0 L0apr2 dr-level-0@april 0 10 sim on-query gap - 43' \
  'psi0 L0now2 dr-level-0 0 10 sim on-query gap - 43' \
  'psi0 L1now2 dr-level-1 0 10 sim on-query gap - 43' \
  'psi0 L1apr2 dr-level-1@april 0 10 sim on-query gap - 43' \
  'psi0 L2apr2 dr-level-2@april 0 10 sim on-query gap - 43' \
  'psi0 L2now2 dr-level-2 0 10 sim on-query gap - 43' \
  'psi0 L0now3 dr-level-0 0 10 sim on-query gap - 44' \
  'psi0 L0apr3 dr-level-0@april 0 10 sim on-query gap - 44' \
  'psi0 L1apr3 dr-level-1@april 0 10 sim on-query gap - 44' \
  'psi0 L1now3 dr-level-1 0 10 sim on-query gap - 44' \
  'psi0 L2now3 dr-level-2 0 10 sim on-query gap - 44' \
  'psi0 L2apr3 dr-level-2@april 0 10 sim on-query gap - 44' \
  'demo:G1WholebodyOpenFaucetTeleop-v0 faucet 2026-11-12 0 20 sim on-query gap' \
  'demo:G1WholebodyPickAndPlaceAndHugContainerTeleop-v0 hug 2026-11-12 0 20 sim on-query gap' \
  'demo:G1WholebodyOpenTrashCanTeleop-v0 trash 2026-11-12 0 20 sim on-query gap'
