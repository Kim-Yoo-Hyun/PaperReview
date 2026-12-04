FROM rlinf/rlinf@sha256:e3952705e6d38d9b5cb6235aaf2661d5e4112ede95fdf61a69c46beb7d14cf3c AS legacy
LABEL org.paperreview.topic="bimanual_compression"
# The base ships protobuf 6, but its TensorFlow 2.15 requires protobuf <5.
RUN uv pip install --python /opt/venv/openvla-oft/bin/python protobuf==4.25.8
ENV PATH="/opt/venv/openvla-oft/bin:${PATH}" \
    HF_HOME="/data/hf" \
    HF_HUB_DISABLE_TELEMETRY="1" \
    HF_HUB_DISABLE_XET="1" \
    TOKENIZERS_PARALLELISM="false" \
    ROBOT_PLATFORM="ALOHA" \
    PYTHONPATH="/data/sources/RLinf:/data/sources/RoboTwin" \
    ASSETS_PATH="/data/sources/RoboTwin" \
    TF_CPP_MIN_LOG_LEVEL="3" \
    OMP_NUM_THREADS="4" \
    PYTHONDONTWRITEBYTECODE="1" \
    PYTHONUNBUFFERED="1"
WORKDIR /data
ENTRYPOINT []
CMD ["python", "--version"]

FROM legacy AS runtime
# OIDN 2.3.3 adds Blackwell support. Preserve the upstream RT/OIDN renderer
# settings, replacing only SAPIEN's bundled unsupported 2.0.1 libraries.
RUN python - <<'PY'
import hashlib
import io
import tarfile
import urllib.request
from pathlib import Path
url = "https://github.com/RenderKit/oidn/releases/download/v2.3.3/oidn-2.3.3.x86_64.linux.tar.gz"
data = urllib.request.urlopen(url, timeout=120).read()
assert hashlib.sha256(data).hexdigest() == "3c385230d9e6f63527ba72f2229594dbac5051674219d72e0044b5d0b841796f"
sapien = Path("/opt/venv/openvla-oft/lib/python3.11/site-packages/sapien")
with tarfile.open(fileobj=io.BytesIO(data)) as archive:
    for stem in ("libOpenImageDenoise", "libOpenImageDenoise_core", "libOpenImageDenoise_device_cuda"):
        name = stem + ".so.2.3.3"
        member = archive.getmember("oidn-2.3.3.x86_64.linux/lib/" + name)
        (sapien / "oidn_library" / name).write_bytes(archive.extractfile(member).read())
loader = sapien / "_oidn_tricks.py"
assert loader.read_text().count("2.0.1") == 2
loader.write_text(loader.read_text().replace("2.0.1", "2.3.3"))
for old in (sapien / "oidn_library").glob("*.so.2.0.1"):
    old.unlink()
PY
