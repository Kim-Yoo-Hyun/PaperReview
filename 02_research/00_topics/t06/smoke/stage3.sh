#!/usr/bin/env bash
# t06 stage 3, main runs: Psi0 on 60 new L2 scenes x 3 repeats, then the table. Plan: ../README.md   setsid -f bash stage3.sh
# Before it (in this order): make_new_scenes.py -> run.sh settle -> check_new_scenes.py -> one spare scene through run.sh and stage3_after.sh
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1
mapfile -t S < <(python3 -I -c "import json; u = json.load(open('results/stage3/selected.json'))['use']; [print(','.join(map(str, u[i:i + 10]))) for i in range(0, 60, 10)]")
[ ${#S[@]} = 6 ] || exit 1
R=(); for k in 1 2 3; do for b in 0 1 2 3 4 5; do R+=("psi0 new-$b-$k dr-level-2@new ${S[$b]} 10 sim on-query gap - n$((41 + k))"); done; done
exec bash chain.sh stage3 "${R[@]}" "! bash stage3_after.sh main 'psi0-new-[0-5]-[123]'"
