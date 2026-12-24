#!/usr/bin/env bash
# The scripts of draft.md on the original repository, sylvestf/LIBERO-plus at $COMMIT, unmodified (CPU, no policy).
#   upstream.sh <folder with the extracted GitHub archive of $COMMIT>   -> checks-upstream.txt
# Two environments, both inside one throwaway container (network only to install the second one):
#   A  /opt/venv/lpo of the image, as in the evaluations: Python 3.10, robosuite 1.4.0, MuJoCo 3.4.0
#   B  new: Python 3.8 and the repository's own requirements.txt + extra_requirements.txt, torch 1.11 as in LIBERO's README
# The fix is applied to a copy of the repository by replacing the method in env_wrapper.py, as the draft says.
set -uo pipefail
H=$(cd "$(dirname "$0")" && pwd); SRC=$(realpath "$1"); COMMIT=4976dc30028e805ff8094b55501d532c48fec182
[[ $SRC == *"$COMMIT" ]] || { echo "not the archive of $COMMIT: $SRC" >&2; exit 2; }
docker run --rm --name t03-lpo-upstream --pull never --cpus 12 --memory 24g -e MUJOCO_GL=osmesa -e PYOPENGL_PLATFORM=osmesa \
  -e OMP_NUM_THREADS=1 -e PYTHONDONTWRITEBYTECODE=1 -e COMMIT=$COMMIT -v t03-liberoplus-assets:/lp_vol:ro -v "$SRC":/src:ro -v "$H":/i:ro \
  --entrypoint /bin/bash t03-lpo:0.1 /i/upstream_inside.sh | tee "$H/checks-upstream.txt"
