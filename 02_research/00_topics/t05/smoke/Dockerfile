# t05 image, built by build.sh (needs network, no GPU). Not built yet (2026-12-11).
#
# Base: the rlinf image t03 uses (CUDA 12.8, working EGL on the RTX 5090, uv, CPython 3.11.14).
# Adds /opt/venv/t05 with LeRobot 0.4.4 for SmolVLA and the same LIBERO, robosuite and MuJoCo
# versions as the base's evo1 venv, so rendering, training and evaluation use one renderer.
# - LeRobot 0.4.4: the last series that supports Python 3.11 (0.5+ needs 3.12).
# - torch 2.10: the newest LeRobot 0.4.4 allows (<2.11); cu128 wheels include sm_120.
# - numpy 1.26.4: rlinf-libero needs numpy<2.
FROM rlinf/rlinf@sha256:b5563d95f681478555c4af63ca988b19d1a113306dbdee15a79fff47d320b5cb

ENV VIRTUAL_ENV=/opt/venv/t05
RUN uv venv /opt/venv/t05 --python /opt/venv/.python/cpython-3.11.14-linux-x86_64-gnu/bin/python3.11 \
 && uv pip install --no-cache --index-strategy unsafe-best-match \
      --extra-index-url https://download.pytorch.org/whl/cu128 \
      "torch==2.10.0+cu128" "torchvision==0.25.0+cu128" \
      "lerobot[smolvla]==0.4.4" "rlinf-libero==0.1.3" "robosuite==1.4.1" "mujoco==3.3.7" \
      "numpy==1.26.4" "h5py==3.16.0" \
 && uv pip freeze > /opt/venv/t05/freeze.txt
ENV PATH=/opt/venv/t05/bin:$PATH \
    LIBERO_CONFIG_PATH=/tmp/libero_cfg \
    HF_HOME=/hf \
    HF_HUB_OFFLINE=1 \
    MUJOCO_GL=egl \
    PYOPENGL_PLATFORM=egl
