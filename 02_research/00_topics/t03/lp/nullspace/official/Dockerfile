# README.md section 4: the simulator environment of Evo-1's official LIBERO-Plus evaluation
# (MINT-SJTU/Evo-1 2e245dc8, libero-plus-eval/README.md steps 2 and 4), next to the two policy
# environments that already exist in the base image:
#   /opt/venv/lpo   official client + LIBERO-Plus (Python 3.10, requirements-eval.txt)   <- added here
#   /opt/venv/evo1  Evo-1 server (Evo_1/ model code identical to 2e245dc8, compared by git blob hash)
#   /opt/venv/t05   LeRobot 0.4.4, SmolVLA
# Build (network, no GPU): docker build -t t03-lpo:0.1 02_research/00_topics/t03/lp/nullspace/official
# Differences from the README: uv instead of conda, CPU torch (it only loads the init-state files),
# assets linked to the volume t03-liberoplus-assets (same 448,799 files as the official archive, names,
# sizes and CRC32 compared 2026-12-23).
FROM t05:0.1
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ENV VIRTUAL_ENV=/opt/venv/lpo UV_PYTHON_INSTALL_DIR=/opt/venv/.python
RUN mkdir -p /opt/lpo && cd /opt/lpo \
 && for r in "Evo-1 https://github.com/MINT-SJTU/Evo-1.git 2e245dc80eec6a6a2d6a7a3ad7d1540c9aaef937" \
             "LIBERO-plus https://github.com/LinqingZhong/LIBERO-plus.git 5234ffb416164b21edfa42748259193dc063bb3c"; do \
      set -- $r; git init -q $1; git -C $1 fetch -q --depth 1 $2 $3; git -C $1 checkout -q FETCH_HEAD; done \
 && cd LIBERO-plus && git apply --check ../Evo-1/libero-plus-eval/libero-plus-eval.patch \
 && git apply ../Evo-1/libero-plus-eval/libero-plus-eval.patch \
 && ln -s /lp_vol/assets libero/libero/assets
RUN echo "torch==2.9.1+cpu" > /opt/lpo/override.txt \
 && uv venv /opt/venv/lpo --python 3.10 --seed \
 && CMAKE_POLICY_VERSION_MINIMUM=3.5 uv pip install --no-cache --index-strategy unsafe-best-match \
      --extra-index-url https://download.pytorch.org/whl/cpu --override /opt/lpo/override.txt \
      -r /opt/lpo/Evo-1/libero-plus-eval/requirements-eval.txt \
 && uv pip install --no-cache --no-deps -e /opt/lpo/LIBERO-plus \
 && uv pip freeze > /opt/lpo/freeze.txt
RUN mkdir -p /opt/lpo/cfg \
 && sed 's#/absolute/path/to#/opt/lpo#' /opt/lpo/Evo-1/libero-plus-eval/config.yaml.example > /opt/lpo/cfg/config.yaml \
 && cat /opt/lpo/cfg/config.yaml
