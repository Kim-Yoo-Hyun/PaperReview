# t05 image, built by build.sh (needs network, no GPU).
#
# Base: the rlinf image t03 uses (CUDA 12.8, working EGL on the RTX 5090, uv, CPython 3.11.14).
# Adds /opt/venv/t05 with LeRobot 0.4.4 for SmolVLA and the same LIBERO, robosuite and MuJoCo
# versions as the base's evo1 venv, so rendering, training and evaluation use one renderer.
# - LeRobot 0.4.4: the last series that supports Python 3.11 (0.5+ needs 3.12).
# - torch 2.10: the newest LeRobot 0.4.4 allows (<2.11); cu128 wheels include sm_120.
# - numpy 2.2.6 with an override of rlinf-libero's numpy<2: LeRobot 0.4.4 and its stack (pandas,
#   pyarrow, rerun-sdk) need numpy>=2, some without saying so in their metadata. The LIBERO and
#   robosuite sources use no name numpy 2 removed (2026-12-14 search: only np.row_stack, deprecated,
#   in robosuite's texture modder, which this pipeline does not use); a GPU smoke run checks it.
#   Builds try1-try3 (2026-12-14) kept numpy 1.26 and failed on import; see results/*-build-try*.
FROM rlinf/rlinf@sha256:b5563d95f681478555c4af63ca988b19d1a113306dbdee15a79fff47d320b5cb

ENV VIRTUAL_ENV=/opt/venv/t05
RUN printf '%s\n' "numpy==2.2.6" > /tmp/t05-overrides.txt \
 && uv venv /opt/venv/t05 --python /opt/venv/.python/cpython-3.11.14-linux-x86_64-gnu/bin/python3.11 \
 && uv pip install --no-cache --index-strategy unsafe-best-match --override /tmp/t05-overrides.txt \
      --extra-index-url https://download.pytorch.org/whl/cu128 \
      "torch==2.10.0+cu128" "torchvision==0.25.0+cu128" \
      "lerobot[smolvla]==0.4.4" "rlinf-libero==0.1.3" "robosuite==1.4.1" "mujoco==3.3.7" \
      "numpy==2.2.6" "h5py==3.16.0" \
 && uv pip freeze > /opt/venv/t05/freeze.txt
# LIBERO assets: rlinf-libero's wheel has none. The base keeps RLinf/LIBERO-assets in its HF cache and
# links it into the evo1 venv; link the same snapshot (try4 had no link, render QA failed 2026-12-14).
RUN ln -s /opt/.cache/huggingface/hub/datasets--RLinf--LIBERO-assets/snapshots/3ba78404b48e8c70fa4ac9782d5aac8e5b46d55f \
      /opt/venv/t05/lib/python3.11/site-packages/libero/libero/assets \
 && test -f /opt/venv/t05/lib/python3.11/site-packages/libero/libero/assets/scenes/libero_floor_base_style.xml
ENV PATH=/opt/venv/t05/bin:$PATH \
    LIBERO_CONFIG_PATH=/tmp/libero_cfg \
    HF_HOME=/hf \
    HF_HUB_OFFLINE=1 \
    MUJOCO_GL=egl \
    PYOPENGL_PLATFORM=egl
