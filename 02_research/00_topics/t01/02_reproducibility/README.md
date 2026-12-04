# 종료한 서랍 실험의 검산과 복원

**현재 설계의 추가 실험·학습은 중단했다.** 이 문서는 보존한 결과를 검산하고 정리 전 실행 환경을 복원하는 경로다. 질문·결과·투자 판단은 [연구 결과](../01_contents/README.md)에 둔다.

## 보존 범위

| 결과 묶음 | 보존 이유 | 파일 해시 |
|---|---|---|
| [최종 명령 교차 재생](./results/2026-12-02-drawer-command-cross/) | 닫힘·개방 256개 명령열, 원래 장면 대조와 보관본 반복 | [SHA256](./results/2026-12-02-drawer-command-cross/SHA256SUMS) |
| [기본 능력 대조](./results/2026-12-02-drawer-basic-control/) | 닫힘 출처 명령·수신 기록·준비 상태와 기본 수행 능력 | [SHA256](./results/2026-12-02-drawer-basic-control/SHA256SUMS) |
| [새 배치 일정 검증](./results/2026-12-01-drawer-heldout-timing/) | 개방 출처 명령·수신 기록·준비 상태와 영상 일정 대조 | [SHA256](./results/2026-12-01-drawer-heldout-timing/SHA256SUMS) |
| [이전 카메라 대조](./results/2026-11-26-drawer-camera-window/) | 두 부모 실험의 독립 기하 검산이 해시로 참조하는 보관본 | [SHA256](./results/2026-11-26-drawer-camera-window/SHA256SUMS) |

실행·판정·그림 코드와 중간 실험 15묶음은 [고정 커밋 `bc24120fb77d9cfe0be88da6b318ebc76a14938d`](https://github.com/Kim-Yoo-Hyun/PaperReview/tree/bc24120fb77d9cfe0be88da6b318ebc76a14938d/work/research_topics/instruction_revision/재현%20방법)에서 복원한다. 현재 보관본의 내용과 해시는 바꾸지 않았다. 종료된 코드를 수정해 과거 측정을 다시 정의하지 않는다.

<a id="drawer-command-cross"></a>
<a id="drawer-basic-control"></a>
<a id="drawer-heldout-timing"></a>

## 보관본만 검산하기

작업 공간 루트(`01_self/`)의 Bash에서 실행한다. 소스만 임시 폴더에 복원하고 현재의 네 결과 묶음을 읽기 전용으로 연결한다. 새 정책 추론·물리 시뮬레이션·GPU·모델 가중치는 필요 없다. **2026-12-02 정리로 Docker 이미지와 전용 모델 캐시는 삭제했다.** 아래 명령은 이미지가 준비된 경우에 사용하며, 없으면 뒤의 복원 절차가 먼저 필요하다. 이미지 ID·소스 revision·lock 해시와 로컬 daemon을 확인하고 종료 시 자신이 만든 임시 소스를 삭제한다.

```bash
(
  set -euo pipefail
  recipe='work/research_topics/instruction_revision/재현 방법'  # 고정 커밋 안의 경로
  packet=$(cd '02_research/00_topics/t01/02_reproducibility' && pwd)
  revision=bc24120fb77d9cfe0be88da6b318ebc76a14938d
  git cat-file -e "$revision^{commit}"
  snapshot=$(mktemp -d)
  trap 'rm -rf -- "$snapshot"' EXIT
  git archive "$revision" -- "$recipe" | tar -x -C "$snapshot" --exclude='*/results'
  source_packet="$snapshot/$recipe"
  mkdir -p "$source_packet/results"
  for folder in "$packet"/results/*; do
    (cd "$folder" && sha256sum -c SHA256SUMS)
  done
  local_docker() {
    env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock "$@"
  }
  local_docker info --format '{{.Name}} {{.OSType}} {{.Architecture}} CPUs={{.NCPU}} Memory={{.MemTotal}}'
  local_docker image inspect --format '{{.Id}}' paper-revision-p0:7329c159
  local_docker run --rm --pull never --network none --entrypoint /bin/sh \
    paper-revision-p0:7329c159 -ec '
      test "$(git -C /opt/resteer rev-parse HEAD)" = 7329c159319a346b7245a69c128e5d4940c0763b
      test "$(git -C /opt/resteer/third_party/openpi rev-parse HEAD)" = 215abfb217dbac7d5f1273282331b9b1866c0479
      printf "%s\n" \
        "6aabb7b2d4b51de3d8a4af3d08ad9f792e9d8874e00f244430bc3e1bf37b9ec8  /opt/resteer/uv.lock" \
        "793488b5a55bb87200db90a61fd0af51922b686d94e1da4f4c587ab119b37d74  /opt/resteer/third_party/openpi/uv.lock" | sha256sum -c -'
  verify() {
    local_docker run --rm --pull never --network none -e PYTHONDONTWRITEBYTECODE=1 \
      -v "$source_packet:/packet:ro" -v "$packet/results:/packet/results:ro" \
      --entrypoint /opt/resteer/.venv/bin/python paper-revision-p0:7329c159 "$@"
  }
  verify /packet/drawer_heldout_timing_report.py /packet/results/2026-12-01-drawer-heldout-timing verify
  verify /packet/drawer_basic_control_report.py /packet/results/2026-12-02-drawer-basic-control verify
  verify /packet/drawer_command_cross_report.py /packet/results/2026-12-02-drawer-command-cross verify
)
```

얕은 clone에 고정 커밋이 없다면 먼저 `git fetch origin bc24120fb77d9cfe0be88da6b318ebc76a14938d`로 가져온다. 위 `git archive`는 Git 이력에서 소스를 복원하며 현재 작업 브랜치를 바꾸지 않는다. `tar`는 이전 결과 폴더를 임시 사본에 풀지 않는다.

## 실제로 검사한 범위

2026-12-02 네 결과 묶음만 둔 환경에서 검산했고 이미지 삭제 전 소스·lock 확인을 포함한 위 명령을 다시 검사했다. 당시 이미지 ID는 `sha256:9ca0e14cfe436930629c15681c49e8a044b73d327ee097ee8eaf780f5d7be7a7`이었다. 마지막 교차 재생의 256경로·원래 장면 256대조·27,648건 과거 수신 기록, 기본 능력 160경로와 새 배치 일정 640경로의 원시 판정·준비·보관 증거가 통과했다. 현재 문서는 이 보관본 검산을 설명하며 새로운 물리 실험 결과를 추가하지 않는다.

원래 수집은 로컬 Docker endpoint `unix:///var/run/docker.sock`, daemon `hlab`, linux/amd64, 24 CPU·67,038,052,352바이트 메모리, RTX 5090·드라이버 580.178.04에서 수행했다. 시뮬레이션은 Python 3.10.18·MuJoCo 3.2.3·robosuite 1.4.1, 정책 환경은 Python 3.11.13·JAX 0.5.3·CUDA runtime 12.6.77이었다. 세부 자산·체크포인트 17개 해시와 소스는 각 보관본에 있다.

최종 수집은 11.27분, 압축 해제 후 역순 재생은 11.34분이었다. 각 회차에서 원래 장면·교차 경로 합계 512회를 실행하고, 별도 준비 16상태를 검사했다. 모든 측정 행·질의 시점 물리 상태·최종 상태가 일치했다. 복원 직후 RGB도 모두 같았으나 명령 실행 중 중간 프레임은 재수집하지 않았다. [원래 장면 대조·보관본 반복·시각·준비 증거](./results/2026-12-02-drawer-command-cross/physical_replay.json)

## 삭제한 이미지 복원

검산이 다시 필요할 때만 고정 Dockerfile로 이미지를 빌드한다. 아래 빌드는 네트워크와 의존성 설치가 필요하며, 이번 정리 후 새로 실행하지 않았다. base digest·소스·lock은 고정되어 있지만 apt 저장소와 빌드 시각 때문에 과거와 같은 이미지 ID를 보장하지 않는다. 새 이미지 ID와 설치 목록을 별도로 기록한다.

```bash
(
  set -euo pipefail
  recipe='work/research_topics/instruction_revision/재현 방법'
  snapshot=$(mktemp -d)
  trap 'rm -rf -- "$snapshot"' EXIT
  git archive bc24120fb77d9cfe0be88da6b318ebc76a14938d -- "$recipe" |
    tar -x -C "$snapshot" --exclude='*/results'
  env -u DOCKER_CONTEXT -u DOCKER_HOST docker --host unix:///var/run/docker.sock \
    build -t paper-revision-p0:7329c159 "$snapshot/$recipe"
)
```

## GPU 재실행 또는 이전 실험 전체 복원

새 실험을 재개할 근거와 [환경 규칙](../../../../CLAUDE.md#실행-환경)을 먼저 확인한다. 정리 전 커밋을 별도 checkout으로 복원하면 Dockerfile·실행기·모든 부모 보관본·기존 명령이 함께 돌아온다. GPU·CUDA·EGL과 모델·자산 버전을 확인한 뒤 [당시 재현 문서](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/bc24120fb77d9cfe0be88da6b318ebc76a14938d/work/research_topics/instruction_revision/재현%20방법/README.md)의 해당 절을 따른다. 이미지나 가중치를 새로 설치하거나 물리 재생을 수행한 것으로 현재의 보관본 검산을 보고하지 않는다.
