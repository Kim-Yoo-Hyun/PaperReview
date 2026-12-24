#!/usr/bin/env bash
# CPU checks behind draft.md (no GPU, no network, no policy), in the official install (image t03-lpo:0.1):
#   repro.py as posted, then with fix.py in place of ControlEnv.set_init_state; two Robot tasks per suite as is,
#   with fix.py and under condition I of ../shim (states compared); every saved state of the 1,550 Robot tasks.
# Output: checks.txt
set -uo pipefail
H=$(cd "$(dirname "$0")" && pwd)
docker run --rm --name t03-lpo-issue --pull never --network none --cpus 8 --memory 20g -e MUJOCO_GL=osmesa -e PYOPENGL_PLATFORM=osmesa \
  -e LIBERO_CONFIG_PATH=/opt/lpo/cfg -e OMP_NUM_THREADS=1 -e PYTHONDONTWRITEBYTECODE=1 -v t03-liberoplus-assets:/lp_vol:ro \
  -v "$H/../..":/ns:ro -v "$H":/i:ro --entrypoint /bin/bash t03-lpo:0.1 -c '
  P=/opt/venv/lpo/bin/python; cd /tmp
  $P /i/repro.py > a 2>&1 &
  $P -c "import runpy, libero.libero.envs.env_wrapper as w; ns={}; exec(open(\"/i/fix.py\").read(), ns); w.ControlEnv.set_init_state=ns[\"set_init_state\"]; runpy.run_path(\"/i/repro.py\", run_name=\"__main__\")" > b 2>&1 &
  $P /i/check_suites.py orig orig.npz > c 2>&1 & $P /i/check_suites.py fix fix.npz > d 2>&1 &
  LPO_COND=I LPO_LOG=/tmp/I.jsonl PYTHONPATH=/ns/official/shim $P /i/check_suites.py I I.npz > e 2>&1 & $P /i/check_states.py > f 2>&1 &
  wait
  echo "== repro.py"; grep -E "^(Mounted|after)" a; echo "== repro.py with fix.py"; grep -E "^(Mounted|after)" b
  echo "== two Robot tasks per suite"; grep -h "^R " c d e
  $P -c "
import numpy as np
f, i = np.load(\"fix.npz\"), np.load(\"I.npz\")
print(\"fix.py against condition I (positions, velocities, controller targets): tasks\", len(f.files), \"max difference\", max(np.abs(f[k]-i[k]).max() for k in f.files))"
  echo "== saved states of all Robot tasks"; grep "^A " f; echo "tracebacks: $(cat a b c d e f | grep -c Traceback)"
  echo "== robosuite 1.4.0 osc.py"; grep -nE "goal_ori =|initial_joint|def update_initial_joints|isclose" $($P -c "import robosuite,os;print(os.path.dirname(robosuite.__file__))" 2>/dev/null | tail -1)/controllers/osc.py' | tee "$H/checks.txt"
