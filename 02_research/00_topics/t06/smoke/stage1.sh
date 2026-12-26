#!/usr/bin/env bash
# t06 stage 1, everything after the render setting was fixed (../README.md). Stops by itself if a criterion fails.
#   setsid -f bash stage1.sh
cd "$(dirname "${BASH_SOURCE[0]}")" && exec bash chain.sh stage1 \
  '! bash checks.sh pi05' \
  'pi05 try dr-level-0 0 1 sim on-query gap' \
  'act try dr-level-0 0 1 sim on-query gap' \
  'demo fast00 2026-11-12 0 20 sim on-query gap' \
  'demo slow00 2026-11-12 0 5 sim always' \
  'demo slow05 2026-11-12 5 5 sim always' \
  'demo slow10 2026-11-12 10 5 sim always' \
  'demo slow15 2026-11-12 15 5 sim always' \
  '! D=$(ls -d results/*-demo-fast00 | tail -1 | xargs basename); S=$(ls -d results/*-demo-slow* | xargs -n1 basename | paste -sd,); bash checks.sh replay replay20 $D $S' \
  'psi0 L0 dr-level-0 0 10 sim on-query gap' \
  'psi0 L1 dr-level-1 0 10 sim on-query gap' \
  'psi0 L2 dr-level-2 0 10 sim on-query gap' \
  'act L0 dr-level-0 0 10 sim on-query gap' \
  'act L1 dr-level-1 0 10 sim on-query gap' \
  'act L2 dr-level-2 0 10 sim on-query gap' \
  'pi05 L0 dr-level-0 0 10 sim on-query gap' \
  'pi05 L1 dr-level-1 0 10 sim on-query gap' \
  'pi05 L2 dr-level-2 0 10 sim on-query gap' \
  'psi0 L0wall dr-level-0 0 10 wall on-query' \
  'psi0 L1wall dr-level-1 0 10 wall on-query' \
  'psi0 L2wall dr-level-2 0 10 wall on-query' \
  'psi0 L0clock dr-level-0 0 10 sim on-query 1' \
  'psi0 L1clock dr-level-1 0 10 sim on-query 1' \
  'psi0 L2clock dr-level-2 0 10 sim on-query 1'
