# t03 확인 2(LIBERO-Plus 출발점 평가)용 파생 이미지. 바탕은 단계 1′과 같은 고정 이미지다.
# 빌드: docker build -t t03-lp:0.1.5 02_research/00_topics/t03/lp
# 자산은 Docker 볼륨 t03-liberoplus-assets의 assets/를 /lp_assets에 read-only로 붙인다.
FROM rlinf/rlinf@sha256:b5563d95f681478555c4af63ca988b19d1a113306dbdee15a79fff47d320b5cb
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
COPY patch_fog.py /opt/lp/
# 기존 패키지 판본은 바꾸지 않는다(-c pip-before.txt). libmagickwand-dev는 바탕 이미지에 이미 있다.
RUN source /opt/venv/evo1/bin/activate \
 && pip list --format=freeze > /opt/lp/pip-before.txt \
 && pip download --no-deps --no-cache-dir -d /tmp/whl rlinf-liberoplus==0.1.5 \
 && echo "12b1ef939f97ee1b2864c9ecd51731254ac3046dc7874d99f179cd59ce381dca  /tmp/whl/rlinf_liberoplus-0.1.5-py3-none-any.whl" | sha256sum -c - \
 && pip install --no-deps --no-cache-dir /tmp/whl/rlinf_liberoplus-0.1.5-py3-none-any.whl \
 && pip install --no-cache-dir -c /opt/lp/pip-before.txt Wand==0.6.13 scikit-image==0.25.2 \
 && pip list --format=freeze > /opt/lp/pip-after.txt \
 && python -I /opt/lp/patch_fog.py \
 && ln -s /lp_assets "$(python -c 'import sysconfig; print(sysconfig.get_paths()["purelib"])')/liberoplus/liberoplus/assets" \
 && rm -rf /tmp/whl
