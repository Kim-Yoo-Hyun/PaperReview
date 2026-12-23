# CPU-only copy of HuRo's stage-8 solver environment (pins from its setup/setup.sh; jax without CUDA).
FROM python:3.11
RUN pip install --no-cache-dir "jax==0.6.2" "jaxlib==0.6.2" "jax-dataclasses>=1.6.2" "jaxlie>=1.0.0" jaxtyping termcolor \
    "typing-extensions>=4.5" tyro robot_descriptions yourdfpy trimesh pyliblzfse "numpy==1.26.0" scipy h5py "pyarrow==19.0.1" tqdm \
    pyyaml loguru "opencv-python-headless==4.7.0.72" \
 && pip install --no-cache-dir --no-deps \
    "jaxls @ git+https://github.com/brentyi/jaxls.git@50a58be88c5ef74532f09e3f55268b4f02c490e3" \
    "pyroki @ git+https://github.com/chungmin99/pyroki.git@388e43e1fc0d0ee382968d3dd72970fd62a0450c"
RUN git clone -q https://github.com/3587jjh/HuRo.git /huro && cd /huro \
 && git checkout -q 082fb40e4e2e4304ccf82d53fdaf36747bc32d75 \
 && git clone -q https://github.com/wirobotics-rih/allex_model.git submodules/allex_model \
 && cd submodules/allex_model && git checkout -q 5e120529b106902898382fbd3eb9cec3188deaa2 \
 && git apply ../../submodules_patches/allex_model.patch \
 && sed -i "s/os.environ\['JAX_PLATFORMS'\] = 'cuda'/os.environ['JAX_PLATFORMS'] = 'cpu'/" /huro/pipeline/stage8_robot_retarget.py \
 && grep -q "JAX_PLATFORMS'\] = 'cpu'" /huro/pipeline/stage8_robot_retarget.py
RUN pip install --no-cache-dir --no-deps "av==14.2.0" && pip install --no-cache-dir viser "numpy==1.26.0"
# sparse direct linear solver (cholmod) for the CPU; see README, change of 2026-12-23
RUN apt-get update -qq && apt-get install -y -qq --no-install-recommends libsuitesparse-dev >/dev/null && rm -rf /var/lib/apt/lists/* \
 && pip install --no-cache-dir "scikit-sparse==0.4.16" "numpy==1.26.0"
ENV JAX_PLATFORMS=cpu PYTHONPATH=/huro PYTHONDONTWRITEBYTECODE=1
WORKDIR /huro
