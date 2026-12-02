# LIBERO 서랍 실험 재현

<a id="drawer-command-cross"></a>

## 저장 명령을 닫힘·개방 장면 사이에 교차 재생

[기본 능력 대조](#drawer-basic-control)의 준비된 닫힘 128경로와 [새 배치 일정 검증](#drawer-heldout-timing)의 실제 폭 영상 128경로를 사용한다. 각 경로의 정책 명령 540개를 원래 장면에서 먼저 재현한 뒤 반대 장면에 그대로 실행한다. 총 256개 교차 경로와 256개 원래 장면 대조이며, 새 정책 추론은 0회다. 원래 물체·팔의 두 시작 상태는 포함하지 않는다. 성공·실패 모두 배정하고 배치·위치·시드·명령을 교체하지 않는다. [수집 전 설계와 부모 파일 해시](./drawer/drawer_command_cross.json) · [배정·복원·실행](./drawer_command_cross.py)

네 복귀 자세 × 두 그리퍼 위치에서 닫힘·개방 8쌍을 비교했다. 모든 쌍의 팔·물체·준비 명령·고유감각과 서랍을 바꾸기 전 물리 상태가 같았다. 바꾼 뒤의 전체 적분 상태에서는 아래 서랍 위치에 해당하는 40번 항목 하나만 달랐고, 개방 폭은 159.931–159.963 mm였다. 16개 출발 상태를 새 프로세스에서 복원해 테이블 지지·빈 서랍·로봇 및 서랍 간섭 없음·원래 제어기 복원·기존 20회 정지 궤적을 검사했다. 첫 영상 차이는 없었다. 원래 물체 위치에서 서랍을 열면 생기는 간섭을 피하기 위한 기존 보정은 양쪽에 똑같이 유지했다. 닫힘·개방은 초기 상태 설정이며 로봇의 실제 닫기 동작이나 비용을 측정하지 않는다.

20 Hz에서 서랍 열기 이력 160회와 팔 복귀 60회를 복원하고 저장 명령 540회를 실행한다. 15/30초 판정에는 복귀 3초가 포함되고 앞선 서랍 열기 8초는 제외된다. 상단 지지·해제는 마지막 그릇–위 서랍 접촉과 직전 20회 제어 동안 상단 점유·그리퍼 비접촉을 요구한다. 성공으로 조기 종료하지 않는다. 카메라는 각 복원 직후 한 번 진단용으로 렌더하며, 이후에는 저장 명령을 그대로 실행한다. 원래 장면 대조는 기존 108개 질의 시점의 물리 상태, 모든 제어 뒤 측정 행과 최종 상태 해시를 확인한다. 이 과정의 렌더는 새 정책 입력이나 질의가 아니다.

로컬 endpoint `unix:///var/run/docker.sock`, daemon `hlab`, linux/amd64, 24 CPU·67,038,052,352바이트 메모리와 RTX 5090·드라이버 580.178.04를 확인했다. 기존 revision 이미지에서 MuJoCo 3.2.3·robosuite 1.4.1, ReSteer·openpi 커밋과 체크포인트 파일 17개를 재검산했다. 설치된 정책 환경은 Python 3.11.13·JAX 0.5.3·CUDA runtime 12.6.77이며 이번에는 모델을 불러오지 않는다. 주요 실행·분석 소스 101개를 수집 전에 고정했고 기존 공용 분석 의존성 9개도 `dependency_sources.json`과 보관본의 `sources/`에 남겼다. 시뮬레이션·집계·그림 생성은 모두 Docker에서 실행한다.

원래 정책의 수신 기록 27,648건과 모든 저장 제어를 대조했다. 원시 좌표·영역·접촉 쌍에서 독립적으로 계산한 도착 칸, 15/30초 점유·지지·해제, 이후 이탈·재접촉이 기존 판정식과 모두 일치했다. 256개 원래 장면 대조와 256개 교차 경로의 수집은 11.27분, 압축을 풀고 순서를 뒤집은 같은 재생은 11.34분 걸렸다. 각 회차에서 앞선 열기 81,920개·팔 복귀 30,720개·저장 명령 276,480개 제어를 실행했다. 모든 원래 장면의 질의 시점 물리 상태·제어 뒤 측정·최종 상태가 과거 수집본과 같았고, 교차 경로도 원본·보관본 사이에 모든 측정 행·108개 시점 상태 해시·최종 상태가 일치했다. 총 1,024회 물리 실행은 256개 명령열의 재현 검사이며 독립 표본 수가 아니다. [판정과 경로별 대응](./results/2026-12-02-drawer-command-cross/verification.json)

원본·보관본의 각 회차에서 512회 경로 복원 직후의 진단 영상은 해당 준비 참조와 모두 같았다. 별도로 재검사한 준비 16상태도 두 회차 모두 물리 상태·기존 정지 궤적이 같았고 첫 영상 차이는 없었다. 명령 실행 중에는 카메라 영상을 다시 수집하지 않았으므로 중간 프레임의 픽셀 재현까지 검사한 결과는 아니다. [실행 순서·시간·원래 장면 대조·보관본 반복·준비 복원](./results/2026-12-02-drawer-command-cross/physical_replay.json) · [해시](./results/2026-12-02-drawer-command-cross/SHA256SUMS)

결과 폴더와 부모 결과 폴더를 저장소의 원래 상대 위치에 두고 검산한다. 보관본은 새 원시 기하·명령·소스·복원 증거를 담고, 원래 수신 기록과 명령은 해시로 고정한 부모 보관본을 다시 읽는다.

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
packet=$(cd "$recipe" && pwd)
archive="$packet/results/2026-12-02-drawer-command-cross"
(cd "$archive" && sha256sum -c SHA256SUMS)
docker run --rm --pull never --network none -e PYTHONDONTWRITEBYTECODE=1 \
  -v "$packet:/packet:ro" -v "$archive:/trial:ro" \
  --entrypoint /opt/resteer/.venv/bin/python paper-revision-p0:7329c159 \
  /packet/drawer_command_cross_report.py /trial verify
```

<details>
<summary>새 복원·교차 재생부터 보관·반복 검산까지</summary>

```sh
run_dir=$(mktemp -d)
sh "$packet/drawer_command_cross.sh" "$run_dir/study"
simcheck() {
  docker run --rm --pull never --network none --gpus device=0 --shm-size 2g \
    -e PYTHONDONTWRITEBYTECODE=1 -e PYTHONPATH=/packet -e MUJOCO_EGL_DEVICE_ID=0 \
    -e OPENBLAS_NUM_THREADS=1 -e OMP_NUM_THREADS=1 \
    -v "$packet:/packet:ro" -v "$run_dir:/runs" \
    --entrypoint /opt/resteer/.venv/bin/python paper-revision-p0:7329c159 "$@"
}
simcheck /packet/drawer_command_cross_report.py /runs/study score
simcheck /packet/drawer_command_cross_report.py /runs/study pack /runs/result
docker run --rm --pull never --network none \
  -v "$packet:/packet:ro" -v "$run_dir:/runs" \
  --entrypoint /bin/sh paper-feedback-p0:6013881b0df1d40e -ec '
  python3 /packet/plot_drawer_command_cross.py /runs/result/verification.json /runs/result/drawer_command_cross.png
  cd /runs/result
  sha256sum drawer_command_cross.png physical_replay.json study.tar.xz verification.json > SHA256SUMS'
simcheck /packet/drawer_command_cross_report.py /runs/result verify
```

`pack`은 압축을 푼 뒤 순서를 뒤집고 모든 원래 장면·교차 경로와 16개 준비 상태를 새 환경에서 재생한다. 공개 보관본만 다시 실행하려면 위 `simcheck` 환경에서 `drawer_command_cross_report.py <결과 폴더> replay <새 출력 JSON>`을 사용한다. 명령열 고정 비교는 해당 장면의 물리적 실행 가능성 검사이며, 새 정책의 성공률이나 실제 닫기 전략의 효과가 아니다.

</details>

<a id="drawer-basic-control"></a>

## 원래 상태와 준비된 닫힌 서랍 상태의 기본 수납 대조

중간 서랍 열기 과제의 공식 초기 상태 4·5를 기존 위 칸 수납 BDDL에 복원했다. 원래 물체 배치·팔 자세의 두 상태와, 직전 실험의 네 복귀 자세 × 두 그리퍼 위치를 유지한 여덟 상태를 비교한다. 후자는 그릇·접시 보정을 그대로 두고 중간·아래 서랍을 닫는다. 각 상태를 여덟 시드와 같은 체크포인트의 새 모델 프로세스 두 번에서 실행해 원래 상태 32경로·준비 상태 128경로, 총 160경로를 배정했다. 두 번째 순서는 첫 번째의 역순이고 컴파일 캐시는 각각 비운다. 이 두 상태의 결과를 공식 상단 수납 벤치마크 점수로 취급하지 않는다. [수집 전에 고정한 설계](./drawer/drawer_basic_control.json) · [실행 배정](./drawer_basic_control.py)

기본 능력의 탐색용 기준은 **각 배치·모델 실행의 원래 상태에서 30초 지지·해제 6/8 이상**, 준비 상태는 **각 배치·그리퍼 위치·모델 실행에서 12/16 이상이며 원래 상태보다 12.5%p 넘게 낮아지지 않는 것**이다. 준비 상태의 16경로는 두 복귀 자세에서 각각 여덟 시드를 실행한 수다. 원래 상태 8경로를 16개의 독립 관측으로 늘려 세지 않는다. 작은 반복 표본의 운영 기준이며 모집단 신뢰도나 통계적 동등성 검정은 아니다. [원시 기하·수신 기록 검산과 판정](./drawer_basic_control_score.py)

원래 상태는 표준 초기화 뒤 같은 팔 자세에서 기존 `wait` 준비를 60회 제어한다. 처음 8회는 위치 이동 없는 OSC 명령, 다음 52회는 시작 관절을 목표로 한 관절 제어다. 그리퍼에는 개방 명령을 준다. 준비 상태는 보관한 서랍 열기 160회와 정확히 같은 복귀 명령 60회를 재생하고, 기존 분기 함수의 아래 서랍 폭만 0으로 설정한다. 물체 보정·팔·고유감각을 유지하며, 직전 실제 개방 상태와 마지막 적분 상태는 아래 서랍 위치 하나만 다름을 확인했다. 이는 시작 상태를 바꾸는 진단이며 로봇의 실제 닫기 행동이나 그 비용을 측정하지 않는다. [준비·허용 오차·복원](./drawer_basic_control_sim.py)

모든 상태가 테이블 지지, 로봇·서랍·물체 비접촉, 빈 서랍, 원래 제어기 복원과 기존 20회 정지 검사를 통과했다. 원래 상태의 팔 목표 오차는 최대 0.1473 mm·0.0316°, 개방 목표의 손가락 간격 오차는 0.1706 mm로 기존 0.2 mm 한계 안이었다. 물체 위치 오차는 최대 0.000279 mm, 정지 검사 중 물체·서랍의 이동은 0이었다. 준비 상태 여덟 개는 직전 대응 상태와 팔·물체 좌표가 정확히 같았다. 열 개 상태를 별도 프로세스에서 다시 복원해 물리 상태와 정지 궤적이 모두 일치했고 첫 영상 차이는 없었다.

첫 준비 검사는 원래 상태 두 개의 손가락 간격을 준비 전의 부분 개방 값과 비교해 2.3712 mm 차이를 실패로 판정했다. 의도한 명령은 완전 개방이므로 모델의 두 손가락 관절 한계에서 얻은 80 mm 간격을 기준으로 교정했다. **0.2 mm 허용 오차, 물리 명령, 상태와 성능 기준은 유지했다.** 교정 전 정책 경로·수신 기록은 0건이며, 재실행한 열 개 준비의 명령·물리 상태·정지 궤적이 교정 전과 같음을 확인했다. 최초 설계·소스·실패 판정·준비 궤적과 교정 대조는 보관본의 `audit/preflight_failure/`와 `audit/preflight_correction.json`에 남겼다.

정책에는 매 질의의 실제 외부·손목 영상을 그대로 입력하며 영상 교환은 없다. 20 Hz에서 준비 60회와 정책 540회를 실행하고, 정책 응답마다 처음 다섯 명령을 사용한다. 15/30초에는 준비 3초가 포함되며 정책은 각각 12/27초다. 준비 상태의 앞선 서랍 열기 8초는 이 예산 밖이며, 원래 상태에는 해당 이력이 없다. 성공으로 조기 종료하지 않는다. 30초 지지·해제는 마지막 그릇–위 서랍 접촉과 직전 20회 제어 동안 위 칸 점유·그리퍼 비접촉을 요구한다. 앞선 실험의 실제 폭·뒤 손목·전체 두 시야 384경로·41,472건 수신 기록도 별도로 검산했으며, 서로 다른 모델 실행 사이의 기술적 성공률 비교로만 사용한다.

로컬 Docker endpoint `unix:///var/run/docker.sock`, daemon `hlab`, linux/amd64, 24 CPU·67,038,052,352바이트 메모리에서 실행했다. RTX 5090·드라이버 580.178.04, CUDA runtime 12.6.77, JAX 0.5.3, MuJoCo 3.2.3과 기존 체크포인트 파일 17개를 확인했다. 수집 소스 95개와 분석·보관·그림 소스 8개를 해시로 고정했다. 공식 원본 해시와 0–5행의 정확한 일치는 보조 Docker에서 다시 확인했다. 정책·시뮬레이션·분석은 Docker 안에서 실행한다. [공식 원본과 직전 준비의 출처](#drawer-heldout-timing)

두 모델 실행에서 각각 80경로를 수집하는 데 9.9분·9.8분이 걸렸다. 160경로·17,280건 수신 기록의 실제 두 영상·고유감각·난수·응답 명령과 실행 제어를 대조했다. 원시 좌표·영역·접촉 쌍에서 독립적으로 다시 계산한 15/30초 점유·지지·해제와 이후 이탈·재접촉 판정이 모두 일치했다. 첫 모델·시드 0의 열 개 시작 상태를 별도 복원한 첫 네 질의 40/40회의 영상도 같았다. 같은 시작점·시드의 모델 간 80쌍은 최초 입력·난수가 같았으나 첫 응답 해시는 모두 달랐고, 첫 제어 성분의 최대 절댓값 차이는 0.003174였다. 첫 과제 접촉은 80/80쌍, 30초 칸 점유는 79/80쌍에서 같았다. [전체 검산과 반복 비교](./results/2026-12-02-drawer-basic-control/verification.json)

원본과 압축 해제한 보관본에서 160경로씩 명령을 다시 재생했다. 매 재생에서 앞선 열기 20,480개·준비 9,600개·정책 86,400개 제어를 실행했고, 정책 제어 뒤 원시 접촉·점유 행과 마지막 물리 상태 해시가 모두 같았다. 재렌더 영상 해시 차이는 17,280질의 중 원본 10개·보관본 13개에서 기록됐고 첫 네 질의에서는 없었다. 물리 재현과 렌더 해시 일치를 구분한다. 열 개 준비 상태도 원본·보관본에서 각각 복원해 물리 상태·정지 궤적과 첫 영상이 모두 같음을 확인했다. [두 번의 경로 재생](./results/2026-12-02-drawer-basic-control/physical_replay.json) · [준비 복원](./results/2026-12-02-drawer-basic-control/preparation_replay.json) · [파일 해시](./results/2026-12-02-drawer-basic-control/SHA256SUMS)

결과 폴더의 두 모델 보관본을 함께 두고 다음을 실행한다.

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
packet=$(cd "$recipe" && pwd)
archive="$packet/results/2026-12-02-drawer-basic-control"
(cd "$archive" && sha256sum -c SHA256SUMS)
docker run --rm --pull never --network none -e PYTHONDONTWRITEBYTECODE=1 \
  -v "$packet:/packet:ro" -v "$archive:/trial:ro" \
  --entrypoint /opt/resteer/.venv/bin/python paper-revision-p0:7329c159 \
  /packet/drawer_basic_control_report.py /trial verify
```

<details>
<summary>새 정책 실행부터 검산·재생·보관까지</summary>

```sh
run_dir=$(mktemp -d)
sh "$packet/drawer_basic_control.sh" "$run_dir/study"
# 모든 준비 상태가 통과해야 정책 수집이 시작된다.
simcheck() {
  docker run --rm --pull never --network none --gpus device=0 --shm-size 2g \
    -e PYTHONDONTWRITEBYTECODE=1 -e MUJOCO_EGL_DEVICE_ID=0 \
    -e OPENBLAS_NUM_THREADS=1 -e OMP_NUM_THREADS=1 \
    -v "$packet:/packet:ro" -v "$run_dir:/runs" \
    --entrypoint /opt/resteer/.venv/bin/python paper-revision-p0:7329c159 "$@"
}
docker run --rm --pull never --network none -e PYTHONDONTWRITEBYTECODE=1 \
  -v "$packet:/packet:ro" -v "$run_dir:/runs" \
  --entrypoint /bin/sh paper-feedback-p0:6013881b0df1d40e -ec '
  python3 /packet/drawer_heldout_source.py /runs/study/parent \
    --source /runs/study/parent/donors/official-drawer.pruned_init
  cp /runs/study/parent/audit/official_rows.json /runs/study/audit/official_rows_current.json'
for stage in pixels score replay; do
  simcheck /packet/drawer_basic_control_report.py /runs/study "$stage"
done
simcheck /packet/drawer_basic_control_report.py /runs/study pack /runs/result
docker run --rm --pull never --network none \
  -v "$packet:/packet:ro" -v "$run_dir:/runs" \
  --entrypoint /bin/sh paper-feedback-p0:6013881b0df1d40e -ec '
  python3 /packet/plot_drawer_basic_control.py /runs/result/verification.json /runs/result/drawer_basic_control.png
  cd /runs/result
  sha256sum drawer_basic_control.png >> SHA256SUMS
  LC_ALL=C sort -k2,2 -o SHA256SUMS SHA256SUMS'
simcheck /packet/drawer_basic_control_report.py /runs/result verify
```

수집기는 고정된 부모 보관본에서 공식 원본의 해시를 먼저 검사한다. 보조 Docker의 출처 검사는 그 파일을 다시 해독해 기존·선택 행까지 대조한다. 보관본의 저장 명령만 다시 재생하려면 GPU를 연결한 같은 이미지에서 `drawer_basic_control_report.py <결과 폴더> replay <새 출력 JSON>`을 실행한다. `pack`은 원본 재생 증거를 확인한 뒤 압축 해제한 자료의 모든 경로와 출발 상태를 별도로 재생한다.

</details>

<a id="drawer-heldout-timing"></a>

## 선택에 쓰지 않은 공식 초기 배치 4·5에서 고정 일정을 검증

기존 연구에 사용한 공식 초기 상태 0–3을 제외하고 다음 두 행인 **4·5를 수납 정책 결과 전에 고정**했다. 이 표현은 이번 일정 선택에 쓰지 않았다는 뜻이며 모델 학습 자료에서 제외됐음을 뜻하지 않는다. LIBERO 커밋 `8f1084e3132a39270c3a13ebe37270a43ece2a01`의 [공식 초기 상태](https://raw.githubusercontent.com/Lifelong-Robot-Learning/LIBERO/8f1084e3132a39270c3a13ebe37270a43ece2a01/libero/libero/init_files/libero_goal/open_the_middle_drawer_of_the_cabinet.pruned_init)는 37,615바이트·50×79 값이며 SHA256은 `977efe1216bee72bb4e9fa9ec4be1bcfe37fb00ece815eac117feba019b34b9f`다. 원본의 0–3행이 기존 자산과, 4·5행이 [새 시작 상태](./drawer/heldout_4_5_starts.json)와 정확히 일치하고 여섯 행이 서로 다름을 Docker에서 확인했다. [출처](./drawer/heldout_4_5_source.json) · [원본 검산](./drawer_heldout_source.py)

새 모델의 시드 0·1로 배치마다 두 준비 경로를 정했다. 상단 수납 BDDL에 공식 서랍 초기 상태를 복원한 뒤 중간 서랍 열기 지시로 160회 제어하고, 기존 8회 이격·52회 관절 복귀를 적용했다. 중간 서랍 접촉·개방과 기존 복귀·정지 한계를 네 경로 모두 통과했다. 복귀 후 개방 폭은 159.931–159.963 mm였다. 준비 경로는 위 칸 수납 성능 표본에 포함하지 않는다. [준비와 조건부 수집 설계](./drawer/drawer_heldout_gate.json) · [수집](./drawer_heldout_gate.py) · [원시 기하·수신 기록 검산](./drawer_heldout_gate_verify.py)

실제 개방을 아래 서랍으로 옮기면 두 배치 모두 원래 그릇·접시와 충돌했다. 수납 결과를 쓰지 않는 5 mm·여덟 방향 격자에서 2 mm 뒤쪽 여유까지 검사했다. 공통 이동 후보 240개씩은 모두 실패했고, 각 물체의 독립 후보 241개씩을 검사한 뒤 첫 결합 후보가 통과했다. 배치 4는 그릇을 세계 x 방향 −45 mm, 접시를 y 방향 +95 mm 옮겼다. 배치 5는 그릇을 x 방향 −40 mm, 접시를 x·y 방향 각각 +98.995 mm(거리 140 mm) 옮겼다. 원래와 상대 배치의 그리퍼 좌표를 목표로 삼아 실제 팔을 이동했으며 위치 차이는 14.256–14.257 mm다. 기존 배치의 약 30 mm 이동과 같은 스트레스 크기로 간주하지 않는다. [준비·위치 선택·16개 상태 검증](./drawer_heldout_starts.py)

네 복귀 자세 × 두 그리퍼 위치의 실제 개방 상태 8개와 대응하는 76 mm 상태 8개가 그릇·접시의 테이블 지지, 로봇 및 서랍 비접촉, 20회 정지, 원래 제어기 복원을 모두 통과했다. 그리퍼 목표 위치 오차는 최대 0.00325 mm, 방향 오차는 0.00124°였다. 보정 후 예상 물체 위치와의 오차 및 정지 중 위치 변화는 0이었다. 112개 물체 자세 비교에서 측정 회전 차이는 0°였고, 회전 표현의 성분 차이는 최대 1.22×10⁻¹⁷이었다. 각 실제/76 mm 쌍에서 준비 명령·팔·물체·고유감각이 같고, 최종 적분 상태는 아래 서랍 위치 하나만 다름을 확인했다. 원본 및 압축 해제한 자료에서 후보 탐색 전체와 선택 결과를 다시 계산했다.

다섯 일정·76 mm 폭·0.00/0.25/0.50/0.75초 질의·접촉 후 중단을 [직전 손목 비교](./drawer/drawer_wrist_timing.json)에서 그대로 가져왔다. 두 카메라는 매번 입력한다. 같은 시작점·모델 실행의 다섯 경로가 한 묶음이며, 64개 상태/시드 조합을 새 모델 두 번에서 반복해 128묶음·640경로를 비교한다. 두 번째 배정은 역순이고 각 모델의 컴파일 캐시는 비어 있었다. 시뮬레이터 여섯 개로 모델별 320경로를 수집하는 데 50.5분·50.1분이 걸렸다. 160회 준비 뒤 팔 복귀 60회와 정책 540회를 20 Hz로 실행하며, 15/30초 시점에는 복귀 3초가 포함된다. 지지·해제는 종료 시점의 위 서랍 접촉과 직전 20회 제어 동안 위 칸 점유·그리퍼 비접촉을 함께 요구한다. [실행](./drawer_heldout_timing.py) · [집계와 독립 판정](./drawer_heldout_timing_score.py)

로컬 Docker endpoint `unix:///var/run/docker.sock`, daemon `hlab`, linux/amd64, 24 CPU·67,038,052,352바이트 메모리를 확인했다. RTX 5090·드라이버 580.178.04, CUDA runtime 12.6.77, JAX 0.5.3, MuJoCo 3.2.3과 기존 체크포인트 파일 17개를 사용했다. 수집 소스 91개와 분석·보관·그림 소스 10개를 해시로 고정했다. 정책·시뮬레이션·분석·그림 생성은 Docker 안에서 실행했다. 수집 전 다중 환경의 렌더 문맥이 섞여 영상 사전 검사가 중단된 한 시도는 정책 경로·수신 기록이 모두 0이었다. 시작 상태별 별도 프로세스로 분리한 뒤 8개 상태의 160개 영상 선택이 모두 통과했다. 실패 로그·당시 소스와 수정 소스 해시는 보관본에 남겼다. [영상 복원과 접촉 중단 검사](./drawer_heldout_timing_audit.py)

69,120건의 정책 수신 기록과 저장 제어를 원시 접촉·수납 기하에서 검산했다. 모든 경로가 예정된 교환을 마쳤고, 실제 교환은 2,048질의·3,072장이었다. 첫 네 질의의 실제 폭은 159.931–159.963 mm였고, 참조 영상 복원 시 기록된 차이는 한 카메라의 1픽셀 한 건이었다. 시드 0·첫 모델의 40경로를 따로 복원해 첫 네 질의 160/160회의 원래 영상·수신 영상·지정된 좁은 폭 영상이 같음을 확인했다. 이 경로들의 첫 실제 접촉 이후 교환 지정 384건도 모두 중단됐다. 접촉 뒤 검사는 출발 상태 참조에 묶인 질의 0을 제외한 질의 1–3에 해당한다. [전체 검산](./results/2026-12-01-drawer-heldout-timing/verification.json)

128묶음 모두 최초 물리 상태·고유감각·원래 영상·난수가 같았다. 앞 손목 없음·있음 양쪽의 뒤 손목 추가 비교는 앞 수신 기록·첫 열 제어·0.50초 직전 물리 상태·고유감각·원래 영상이 각각 128쌍 모두 같았다. 76 mm 영상까지 같았던 쌍은 각각 127개·128개다. 예외는 배치 4·원래 위치·`drawer-heldout-4-k1`·두 번째 모델·시드 7로, 손목 교환 없음과 뒤 손목만의 0.50초 좁은 폭 손목 영상 해시가 달랐다. 해당 묶음은 전체 두 시야에서만 30초 위 칸을 점유했으며 주 집계에서 제외하지 않았다.

같은 시작 조합의 두 모델 실행 320쌍은 최초 입력·난수가 같았지만 첫 응답 명령 해시는 모두 달랐다. 첫 제어의 최대 절댓값 차이는 0.00452였다. 첫 접촉은 245/320쌍, 15초·30초 칸 점유는 317/320쌍·277/320쌍에서 같았다. 정책 재실행의 변동과 저장 명령의 물리 재현을 구분한다.

원본과 압축 해제한 보관본의 640경로를 각각 재생했다. 매 재생에서 서랍 열기 준비 102,400개·팔 복귀 38,400개·정책 345,600개 제어를 실행했고, 모든 정책 제어 뒤 접촉·수납 판정과 마지막 물리 상태 해시가 수집본과 같았다. 재렌더 영상 해시 또는 변경 픽셀 수의 차이가 기록된 질의는 69,120개 중 원본 12개·보관본 19개였으며, 첫 네 질의에서는 각각 한 개였다. 영상 렌더 차이와 물리 재현을 구분한다. [두 재생의 경로별 기록](./results/2026-12-01-drawer-heldout-timing/physical_replay.json)

서랍 열기 4경로·팔 복귀 4경로·최종 준비 16상태의 총 24건도 원본과 보관본에서 각각 재생해 물리 상태가 일치했다. 각 재생의 서랍 열기 질의 한 건에서 영상 해시가 달랐고, 복귀·준비 상태의 첫 영상 차이는 없었다. [준비 재생 기록](./results/2026-12-01-drawer-heldout-timing/preparation_replay.json) · [보관 파일 해시](./results/2026-12-01-drawer-heldout-timing/SHA256SUMS)

공식 원본·준비 경로·후보 탐색·출발 상태·수집 및 분석 소스·감사 기록은 [첫 모델 보관본](./results/2026-12-01-drawer-heldout-timing/model-1.tar.xz)에 담았다. [두 번째 모델 보관본](./results/2026-12-01-drawer-heldout-timing/model-2.tar.xz)은 역순 실행의 경로·명령·수신 기록을 담는다. 중복 로그는 한 번씩 보관하고 원래 경로를 `audit/log-index.json`에 남겼다.

결과 폴더 전체를 검산하려면 다음을 실행한다. 두 `model-*.tar.xz`가 함께 있어야 한다.

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
packet=$(cd "$recipe" && pwd)
archive="$packet/results/2026-12-01-drawer-heldout-timing"
(cd "$archive" && sha256sum -c SHA256SUMS)
docker run --rm --pull never --network none \
  -e PYTHONDONTWRITEBYTECODE=1 -v "$packet:/packet:ro" -v "$archive:/trial:ro" \
  --entrypoint /opt/resteer/.venv/bin/python paper-revision-p0:7329c159 \
  /packet/drawer_heldout_timing_report.py /trial verify
```

<details>
<summary>새 정책 실행부터 준비·검산·보관까지</summary>

```sh
run_dir=$(mktemp -d)
sh "$packet/drawer_heldout_gate.sh" "$run_dir/donors"
simcheck() {
  docker run --rm --pull never --network none --gpus device=0 --shm-size 2g \
    -e PYTHONDONTWRITEBYTECODE=1 -e MUJOCO_EGL_DEVICE_ID=0 \
    -e OPENBLAS_NUM_THREADS=1 -e OMP_NUM_THREADS=1 \
    -v "$packet:/packet:ro" -v "$run_dir:/runs" \
    --entrypoint /opt/resteer/.venv/bin/python paper-revision-p0:7329c159 "$@"
}
simcheck /packet/drawer_heldout_gate_verify.py /runs/donors --install
simcheck /packet/drawer_heldout_starts.py /runs/prepared prepare /runs/donors
# prepared/qualification.json의 QUALIFIED 16/16일 때만 다음 수집이 시작된다.
sh "$packet/drawer_heldout_timing.sh" "$run_dir/study" "$run_dir/prepared"
docker run --rm --pull never --network bridge \
  -v "$packet:/packet:ro" -v "$run_dir:/runs" \
  --entrypoint /usr/bin/python3 paper-feedback-p0:6013881b0df1d40e \
  /packet/drawer_heldout_source.py /runs/study
for stage in pixels prepare-replay score replay; do
  simcheck /packet/drawer_heldout_timing_report.py /runs/study "$stage"
done
simcheck /packet/drawer_heldout_timing_report.py /runs/study pack /runs/result
```

공식 원본을 이미 보관했다면 마지막 출처 검사에 `--source <컨테이너 안의 원본 경로>`를 주고 네트워크를 끈다. 이번 실행은 [완료 경로별 재생](./drawer_heldout_timing_replay.py)을 세 프로세스로 수집과 병행했다. 경로·수신 기록·실험 배정·수집 소스 해시가 일치하는 캐시만 재사용한다. 위 명령의 순차 `replay`도 같은 명령 재생을 수행한다. 압축 보관본은 별도로 다시 재생한다.

그림은 보조 Docker 이미지에서 `plot_drawer_heldout_timing.py <verification.json> <출력 PNG>`로 만든다. 그림을 결과 폴더에 추가한 경우 `SHA256SUMS`도 다시 만든 뒤 `verify`한다. 기존 보관본의 정책 경로를 다시 실행하려면 GPU를 연결한 같은 이미지에서 `drawer_heldout_timing_report.py <결과 폴더> replay <새 출력 JSON>`을 실행한다.

</details>

<a id="drawer-wrist-timing"></a>

## 외부 시야를 고정한 손목 단서의 앞·뒤 구간 비교

실제 아래 서랍은 약 160 mm로 유지한다. 네 조건의 외부 시야는 정책 시작 후 0.00·0.25·0.50·0.75초에 모두 76 mm로 교환하고, 손목은 없음·앞 두 질의만·뒤 두 질의만·네 질의 모두로 나눈다. 전체 실제 폭 대조도 실행한다. 현재 장면에서 아래 서랍만 다시 그리며 두 카메라 입력을 항상 전달한다. 그리퍼가 그릇이나 서랍에 닿으면 다음 질의부터 교환을 중단한다. [설계](./drawer/drawer_wrist_timing.json) · [영상 선택과 실행](./drawer_wrist_timing.py)

두 배치의 복귀 자세 네 개 × 그리퍼 출발 위치 두 개 × 여덟 시드, 64개 조합을 두 새 모델 프로세스·별도 빈 컴파일 캐시에서 반복했다. 두 번째 배정은 역순이다. 모델마다 시뮬레이터 여섯 개로 320경로를 실행하는 데 50.3분·50.2분이 걸렸다. 경로별 준비 160개·팔 복귀 60개·정책 540개 제어를 20 Hz로 실행했다. 로컬 Docker(`unix:///var/run/docker.sock`, linux/amd64)의 RTX 5090, CUDA 12.6, EGL, JAX 0.5.3, MuJoCo 3.2.3과 기존 `pi05_libero` 체크포인트를 확인했다. 이미지 ID·체크포인트 파일 17개·수집 소스 81개의 해시를 대조하고 분석·보관·그림 소스 8개를 별도로 고정했다.

128묶음·640경로의 주 지표는 팔 복귀 3초를 포함한 30초 위 칸 점유와 지지·해제다. 후자는 종료 시점의 그릇–위 서랍 접촉과 직전 20개 제어 동안의 위 칸 점유·그리퍼 비접촉을 함께 요구한다. 성공으로 조기 종료하지 않는다. 전체 두 시야 대비 유지·상실·추가와 앞 손목 유무에 따른 뒤 손목 추가 효과를 계산한다. 같은 여섯 장을 교환한 앞만·뒤만도 직접 비교한다. 0.50초·0.75초의 그리퍼 위치·방향·손가락 상태, 원래·전달 영상과 제어를 보관한다. [원시 기하·수신 기록의 독립 검산](./drawer_wrist_timing_score.py)

수집 전 여덟 출발 상태의 160개 영상 선택을 확인했고, 첫 실제 접촉 이후 지정한 96건의 교환은 모두 중단됐다. 첫 질의의 참조 영상은 출발 상태에서만 검사하므로 접촉 뒤 검사는 질의 1–3의 교환 예정 조건에 해당한다. 시드 0·첫 모델의 40경로에서 첫 네 질의를 별도로 복원했다. 160/160회 원래 영상·서버 수신 영상이 같았고, 교환한 질의의 76 mm 영상도 수집본과 일치했다. [출발·접촉 중단·영상 복원](./drawer_wrist_timing_audit.py) · [검산·보관](./drawer_wrist_timing_report.py)

69,120건의 정책 수신 기록을 검산했다. 모든 경로가 예정된 교환을 마쳤으며 실제 교환은 2,048질의·3,072장이었다. 앞·뒤 구간은 각각 1,536장이다. 실제 아래 서랍 폭은 159.840–159.916 mm였다. 실제 폭 참조를 복원할 때 기록된 렌더 차이는 11건이며 한 카메라에서 최대 2픽셀이었다. [교환 횟수·픽셀·경로별 판정](./results/2026-12-01-drawer-wrist-timing/verification.json)

128묶음 모두 최초 물리 상태·고유감각·교환 전 영상·난수가 같았다. 앞 손목만과 전체 두 시야는 첫 두 수신 기록·첫 열 제어 및 0.50초 직전 물리 상태·고유감각·원래 영상·76 mm 영상이 128쌍 모두 같았다. 손목 교환 없음과 뒤 손목만은 앞 수신 기록·제어와 0.50초 상태가 127쌍에서 같았고, 76 mm 영상까지 같았던 쌍은 126개였다. 예외는 모두 첫 모델·배치 3·`drawer-1-3-k0`·시드 2다.

- 원래 그리퍼 위치에서는 0.25초의 물리 상태와 76 mm 영상은 같았지만 실제 폭 손목 영상 해시가 달랐다. 전달 영상과 다음 제어도 달라져 0.50초 상태가 어긋났다. 해당 묶음의 다섯 경로 모두 30초 위 칸 점유가 없었다.
- 옮긴 위치에서는 0.50초 물리 상태·고유감각·원래 영상은 같았지만 76 mm 외부 영상 해시가 달랐다. 해당 묶음은 뒤 손목만과 전체 두 시야에서 위 칸을 점유했다.

두 예외도 전체 128묶음의 주 결과에 포함했다. 뒤 손목 추가의 조건부 비교는 각 비교쌍의 입력 일치 여부로 따로 제한했다. 앞 손목만과 뒤 손목만의 0.50초 위치 차이는 중앙값 0.80 mm·방향 차이는 0.15°, 0.75초 위치 차이는 1.76 mm였다. 손목 교환 없음 → 뒤 손목만의 0.75초 위치 차이는 중앙값 1.47 mm였다. 앞 관측으로 달라진 물리 상태를 정책 내부 기억의 효과와 분리한 검사는 아니다.

두 모델 실행의 대응 320쌍은 최초 입력·난수가 같았지만 첫 응답 명령 해시는 모두 달랐다. 첫 제어의 최대 절댓값 차이는 0.00494였다. 첫 접촉은 279/320쌍, 15초·30초 칸 점유는 298/320쌍·265/320쌍에서 같았다. 첫 모델 기동 시 연결 재시도 로그가 4건 있었으며, 완료된 모든 경로는 108개 질의·수신 기록과 예정된 난수 순서를 충족했다. 직전 실험과 공유하는 네 조건의 512경로도 원시 기하와 수신 기록에서 다시 셌다. 이전과 이번의 첫 접촉은 447/512쌍, 15초·30초 점유는 487/512쌍·448/512쌍에서 같았다. 새 정책 실행의 변동과 저장 명령의 물리 재현은 별도로 판단한다.

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
archive="$recipe/results/2026-12-01-drawer-wrist-timing"
(cd "$archive" && sha256sum -c SHA256SUMS)
sh "$recipe/drawer_wrist_timing.sh" verify "$archive"
run_dir=$(mktemp -d)
sh "$recipe/drawer_wrist_timing.sh" replay "$archive" "$run_dir/replay.json"
# 같은 설계로 정책부터 새로 수집할 때
sh "$recipe/drawer_wrist_timing.sh" collect "$run_dir/new-study"
```

<details>
<summary>새 수집의 영상 복원·채점·물리 재생·보관</summary>

```sh
packet=$(cd "$recipe" && pwd)
docker run --rm --pull never --network none --gpus device=0 --shm-size 2g \
  -e MUJOCO_EGL_DEVICE_ID=0 -e OPENBLAS_NUM_THREADS=1 -e OMP_NUM_THREADS=1 \
  -v "$packet:/packet:ro" -v "$run_dir:/runs" --entrypoint /opt/resteer/.venv/bin/python \
  paper-revision-p0:7329c159 /packet/drawer_wrist_timing_audit.py /runs/new-study
sh "$recipe/drawer_wrist_timing.sh" score "$run_dir/new-study"
sh "$recipe/drawer_wrist_timing.sh" pack "$run_dir/new-study" "$run_dir/result"
docker run --rm --pull never --network none -v "$packet:/packet:ro" -v "$run_dir:/runs" \
  --entrypoint /bin/sh paper-feedback-p0:6013881b0df1d40e -c \
  'python3 /packet/plot_drawer_wrist_timing.py /runs/result/verification.json /runs/result/drawer_wrist_timing.png &&
   cd /runs/result && sha256sum drawer_wrist_timing.png >> SHA256SUMS &&
   LC_ALL=C sort -k2,2 -o SHA256SUMS SHA256SUMS'
sh "$recipe/drawer_wrist_timing.sh" verify "$run_dir/result"
```

</details>

원본과 압축 해제한 보관본의 640경로를 각각 물리 재생했다. 매 재생에서 준비 제어 102,400개, 팔 복귀 38,400개, 정책 제어 345,600개를 실행했다. 모든 정책 제어 뒤의 접촉·수납 상태와 마지막 물리 상태 해시가 수집본과 같았다. 재렌더 영상 해시 또는 변경 픽셀 수에 차이가 기록된 질의는 69,120개 중 원본 31개·보관본 37개였고, 첫 네 질의에서는 각각 1개·2개였다. 저장 명령의 물리 재현과 영상 렌더의 동일성을 구분한다. [두 재생의 경로별 기록](./results/2026-12-01-drawer-wrist-timing/physical_replay.json) · [보관 파일 해시](./results/2026-12-01-drawer-wrist-timing/SHA256SUMS)

공통 출발 상태·난수·환경·수집 및 분석 소스·감사 기록은 [첫 모델 보관본](./results/2026-12-01-drawer-wrist-timing/model-1.tar.xz)에, 역순 실행의 경로·명령·서버 수신 기록은 [두 번째 모델 보관본](./results/2026-12-01-drawer-wrist-timing/model-2.tar.xz)에 담았다. 중복 로그는 한 번씩 보관하고 원래 경로를 `audit/log-index.json`에 남겼다. `verify`와 `replay`는 두 파일이 함께 있는 결과 폴더를 입력으로 받는다.

<a id="drawer-camera-prefix"></a>

## 뒤 외부 카메라 교환을 고정한 앞 0.5초의 시야 비교

실제 아래 서랍은 약 160 mm 열린 채로 유지한다. 네 후보는 정책 시작 후 0.50초·0.75초에 외부 카메라만 76 mm로 바꾸고, 앞 0.00초·0.25초를 교환 없음·외부만·손목만·두 시야 교환으로 나눈다. 첫 1초 전체 실제 폭과 전체 두 시야 교환도 대조로 실행한다. 매번 현재 경로의 물리 상태에서 아래 서랍만 76 mm로 다시 그린다. 모든 질의에는 두 카메라 입력을 전달하며, 그리퍼가 그릇이나 세 서랍에 닿으면 이후 교환을 중단한다. [설계](./drawer/drawer_camera_prefix.json) · [영상 선택과 실행](./drawer_camera_prefix.py)

두 배치의 복귀 자세 네 개 × 그리퍼 출발 위치 두 개 × 여덟 시드, 총 64개 조합을 새 모델 프로세스와 별도 빈 컴파일 캐시에서 두 번 실행했다. 같은 시작 조합·모델 실행의 여섯 경로를 짝짓고 두 번째 배정 순서는 뒤집었다. 경로마다 준비 160개·팔 복귀 60개·정책 540개의 20 Hz 제어를 실행했다. 로컬 Docker(`unix:///var/run/docker.sock`, linux/amd64)의 RTX 5090, CUDA 12.6, JAX 0.5.3, MuJoCo 3.2.3과 기존 `pi05_libero` 체크포인트를 사용했다. 이미지 ID, 체크포인트 파일 17개와 수집 소스 81개의 해시를 대조하고 분석·보관·그림 소스 8개의 해시를 별도로 고정했다.

주 지표는 팔 복귀 3초를 포함한 30초의 위 칸 점유와 지지·해제다. 후자는 종료 시점의 그릇–위 서랍 접촉과 직전 20개 제어 동안의 위 칸 점유·그리퍼 비접촉을 함께 요구한다. 성공으로 조기 종료하지 않는다. 앞 구간 두 시야 대조에서 유지·상실·추가된 결과를 세며, 외부만과 손목만은 교환 수와 시점을 맞춰 비교한다. 앞 관측의 영향으로 달라진 0.50초·0.75초의 그리퍼 위치·방향·손가락 상태, 원래 영상·전달 영상·앞선 제어를 기록한다. 15초 이후 영역 이탈과 해제 후 재접촉도 원시 접촉 쌍에서 검산한다. [채점과 독립 기하·수신 기록 검사](./drawer_camera_prefix_score.py)

수집 전 여덟 출발 상태에서 여섯 방식의 네 질의, 총 192개 영상 선택을 확인했다. 이전 저장 명령을 첫 실제 접촉까지 재생한 뒤 교환을 지정한 112건도 모두 중단됐다. 첫 질의의 참조 영상은 실제 출발 상태에서만 검사하므로 접촉 뒤 검사는 질의 1–3의 교환 예정 조건을 대상으로 한다. [출발 상태·접촉 중단·영상 복원](./drawer_camera_prefix_audit.py) · [검산과 보관](./drawer_camera_prefix_report.py)

시뮬레이터 여섯 개로 모델마다 384경로를 수집하는 데 62.9분·61.6분이 걸렸다. 768경로·82,944건의 정책 수신 기록을 독립 검산했다. 모든 경로가 예정된 교환을 마쳤고 실제 교환은 2,304질의·3,072장이었다. 앞 구간과 뒤 구간이 각각 1,536장이다. 첫 네 질의의 실제 아래 서랍 폭은 159.840–159.916 mm였다. 실제 폭 참조를 복원할 때 기록된 차이 9건은 모두 한 카메라의 1픽셀이었다. [실제 교환·픽셀·경로별 판정](./results/2026-12-01-drawer-camera-prefix/verification.json)

시드 0·첫 모델 실행의 48경로에서는 첫 네 질의를 물리 상태부터 다시 구성했다. 192/192회 원래 영상과 서버 수신 영상의 해시가 같았고, 교환을 지정한 질의에서는 76 mm 영상의 해시도 수집본과 일치했다. 수집 당시의 영상 선택 검사와 별도의 물리 복원 검사를 구분해 남겼다.

128/128묶음에서 여섯 경로의 최초 물리 상태·고유감각·교환 전 영상·난수가 같았다. 처음 전달한 영상은 배정한 앞 구간 조건에 따라 달랐다. 앞 두 시야가 공통인 전체 두 시야와 앞 두 시야 조건끼리는 첫 두 수신 기록·첫 열 개 제어, 0.50초 직전 물리 상태·고유감각·원래 영상·그리퍼 자세가 128쌍 모두 같았다. 같은 시점의 76 mm 재렌더 영상까지 같았던 쌍은 127개였다. 예외는 배치 2·원래 위치·`drawer-1-2-k0`·두 번째 모델·시드 2로, 0.50초의 좁은 폭 외부 영상 해시가 달랐고 손목 영상은 같았다. 그 묶음의 여섯 경로는 모두 30초 위 칸 점유가 없었다. 주 결과는 전체 128묶음이며, 뒤 손목 추가의 조건부 비교에는 127쌍을 쓴다.

앞 외부만과 앞 손목만의 0.50초 그리퍼 위치 차이는 중앙값 16.53 mm·방향 차이는 0.89°였고, 0.75초 위치 차이는 16.77 mm였다. 앞 외부만과 앞 두 시야는 각각 0.50초에 0.84 mm·0.15°, 0.75초에 0.90 mm였다. 각 쌍의 위치·방향·손가락·영상·제어 차이를 함께 보관한다. 앞 관측으로 달라진 물리 상태를 정책 내부 기억과 분리한 검사는 아니다.

두 모델 실행의 같은 시작 조합 384쌍에서 최초 입력·난수는 모두 같았지만 첫 응답 명령의 해시는 모두 달랐다. 첫 제어의 최대 절댓값 차이는 0.00329였다. 첫 접촉은 333/384쌍, 15초·30초의 칸 점유는 368/384쌍·335/384쌍에서 같았다. 두 번째 정책 프로세스 시작 시 연결 재시도 로그가 5건 있었으며, 완료된 모든 경로는 108개 질의·수신 기록과 예정된 난수 순서를 충족했다.

직전 실험과 공유하는 전체 두 시야와 앞 두 시야 조건의 256경로도 원시 기하·수신 기록에서 다시 셌다. 이전과 이번의 첫 접촉은 216/256쌍, 15초·30초 점유는 239/256쌍·207/256쌍에서 같았다. 새 정책 실행의 변동과 저장 명령의 물리 재생 일치도는 별도로 판단한다. [두 모델 실행·이전 대조와의 대응](./results/2026-12-01-drawer-camera-prefix/verification.json)

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
archive="$recipe/results/2026-12-01-drawer-camera-prefix"
(cd "$archive" && sha256sum -c SHA256SUMS)
sh "$recipe/drawer_camera_prefix.sh" verify "$archive"
run_dir=$(mktemp -d)
sh "$recipe/drawer_camera_prefix.sh" replay "$archive" "$run_dir/replay.json"
# 같은 설계로 정책부터 새로 수집할 때
sh "$recipe/drawer_camera_prefix.sh" collect "$run_dir/new-study"
```

<details>
<summary>새 수집의 영상 복원·채점·물리 재생·보관</summary>

```sh
packet=$(cd "$recipe" && pwd)
docker run --rm --pull never --network none --gpus device=0 --shm-size 2g \
  -e MUJOCO_EGL_DEVICE_ID=0 -e OPENBLAS_NUM_THREADS=1 -e OMP_NUM_THREADS=1 \
  -v "$packet:/packet:ro" -v "$run_dir:/runs" --entrypoint /opt/resteer/.venv/bin/python \
  paper-revision-p0:7329c159 /packet/drawer_camera_prefix_audit.py /runs/new-study
sh "$recipe/drawer_camera_prefix.sh" score "$run_dir/new-study"
sh "$recipe/drawer_camera_prefix.sh" pack "$run_dir/new-study" "$run_dir/result"
docker run --rm --pull never --network none -v "$packet:/packet:ro" -v "$run_dir:/runs" \
  --entrypoint /bin/sh paper-feedback-p0:6013881b0df1d40e -c \
  'python3 /packet/plot_drawer_camera_prefix.py /runs/result/verification.json /runs/result/drawer_camera_prefix.png &&
   cd /runs/result && sha256sum drawer_camera_prefix.png >> SHA256SUMS &&
   LC_ALL=C sort -k2,2 -o SHA256SUMS SHA256SUMS'
sh "$recipe/drawer_camera_prefix.sh" verify "$run_dir/result"
```

</details>

원본과 압축 해제한 보관본의 768경로를 각각 물리 재생했다. 매 재생에서 준비 제어 122,880개, 팔 복귀 제어 46,080개, 정책 제어 414,720개를 실행했다. 모든 정책 제어 뒤의 접촉·수납 상태와 마지막 물리 상태 해시가 수집본과 같았다. 재렌더한 영상 해시 또는 변경 픽셀 수에 차이가 기록된 질의는 82,944개 중 원본 42개·보관본 43개였으며, 첫 네 질의에서는 각각 6개·6개였다. 저장 명령의 물리 재현과 영상 렌더의 동일성을 구분한다. [두 재생의 경로별 기록](./results/2026-12-01-drawer-camera-prefix/physical_replay.json) · [보관 파일 해시](./results/2026-12-01-drawer-camera-prefix/SHA256SUMS)

공통 출발 상태·난수·환경·수집 및 분석 소스·감사 기록은 [첫 모델 보관본](./results/2026-12-01-drawer-camera-prefix/model-1.tar.xz)에, 역순 실행의 경로·명령·서버 수신 기록은 [두 번째 모델 보관본](./results/2026-12-01-drawer-camera-prefix/model-2.tar.xz)에 담았다. 중복 로그는 한 번씩 보관하고 원래 경로를 `audit/log-index.json`에 남겼다. `verify`와 `replay`는 두 파일이 함께 있는 결과 폴더를 입력으로 받는다.

<a id="drawer-camera-repeat"></a>

## 같은 카메라의 두 번 교환과 두 카메라의 순차 교환

정책 시작 후 0.00초와 0.25초에는 모든 경로에 두 카메라로 76 mm 폭을 보여준다. 실제 아래 서랍은 약 160 mm로 준비한다. 뒤 0.50초·0.75초에 외부만 두 번, 손목만 두 번, 외부 → 손목, 손목 → 외부를 비교한다. 각 시점의 현재 장면에서 선택한 시야의 아래 서랍만 76 mm로 다시 그린다. 네 후보의 교환 수와 시점은 같으며 모든 질의에 두 카메라 영상을 전달한다. 뒤 구간 실제 폭 복귀와 두 시야 모두 교환을 대조로 둔다. [설계](./drawer/drawer_camera_repeat.json) · [정책 실행과 영상 선택](./drawer_camera_repeat.py)

두 배치의 네 복귀 자세 × 두 그리퍼 출발 위치 × 여덟 시드로 만든 64개 시작 조합을 두 모델 실행에서 반복했다. 같은 조합·모델 실행의 여섯 경로가 한 묶음이다. 모델마다 별도 정책 프로세스와 빈 컴파일 캐시를 사용하고 두 번째 배정 순서는 뒤집었다. 시뮬레이터 여섯 개로 384경로씩 수집하는 데 60.5분·60.2분이 걸렸다. 준비 160개·팔 복귀 60개·정책 540개의 20 Hz 제어를 경로마다 실행했다. 로컬 Docker(`unix:///var/run/docker.sock`, linux/amd64)의 RTX 5090, CUDA 12.6, JAX 0.5.3, MuJoCo 3.2.3과 기존 `pi05_libero` 체크포인트를 사용했다. 이미지 ID, 체크포인트 파일 17개와 수집 소스 81개의 해시를 확인하고, 채점·보관·그림 소스 8개의 해시도 별도로 고정했다.

주 지표는 팔 복귀 3초를 포함한 30초의 위 칸 점유와 지지·해제다. 후자는 종료 시점의 그릇–위 서랍 접촉과 직전 20개 제어 동안의 위 칸 점유·그리퍼 비접촉을 함께 요구한다. 수납 성공으로 조기 종료하지 않고 모든 경로를 같은 30초까지 실행한다. 각 순차 교환에서 같은 카메라 반복으로 바꿨을 때 유지·상실·추가·양쪽 실패를 세고, 15초 이후의 영역 이탈과 해제 후 재접촉도 기록한다. 첫 교환 카메라가 같은 두 쌍에서는 해당 쌍의 앞선 입력·제어와 0.75초 직전 물리 상태·영상·고유감각이 같은지 확인한 뒤 두 번째 카메라 선택을 비교한다. [기하·수신 기록의 독립 검산](./drawer_camera_repeat_score.py)

수집 전 여덟 출발 상태에서 여섯 방식의 첫 네 질의, 총 192개 영상 선택을 검사했다. 이전 저장 명령을 첫 실제 접촉까지 재생하고 뒤 두 질의의 교환을 80번 지정해 모두 중단됨을 확인했다. 시드 0·첫 모델 실행의 48경로에서는 네 질의를 물리 상태부터 다시 구성했다. 192/192회 실제 폭 영상의 해시와 서버 수신 영상이 수집본과 같았고, 교환을 지정한 질의에서는 76 mm 영상의 해시도 일치했다. [출발 상태·접촉 중단·영상 복원](./drawer_camera_repeat_audit.py) · [결과 채점과 보관](./drawer_camera_repeat_report.py)

768경로·82,944건의 정책 수신 기록을 독립 검산했다. 모든 경로가 예정된 교환을 마쳤으며 실제 교환은 2,816질의·4,608장이었다. 이 중 공통 앞 구간은 3,072장, 뒤 구간은 1,536장이다. 첫 네 질의의 실제 아래 서랍 폭은 159.840–159.916 mm였다. 실제 폭 참조를 복원하는 과정에서 기록된 차이 31건은 모두 한 카메라의 1픽셀이었다. [실제 교환 횟수·픽셀·경로별 판정](./results/2026-11-30-drawer-camera-repeat/verification.json)

127/128묶음에서 여섯 경로의 첫 두 수신 기록·난수·명령과 첫 열 개 제어가 같았고, 0.50초 직전 물리 상태·고유감각·원래 두 영상·그리퍼 자세도 같았다. 나머지 한 묶음은 배치 3·원래 위치·`drawer-1-3-k0`·첫 모델·시드 2였다. 네 장 대조의 0.25초 좁은 폭 영상 해시가 다른 다섯 경로와 달랐다. 전체 128묶음을 주 결과에 포함했고, 앞 구간이 일치한 127묶음에서도 표의 점유·지지·해제 분자는 모두 같았다. 0.50초에 교환을 지정한 경로들의 76 mm 재렌더 영상까지 같았던 묶음은 124개였다.

두 번째 카메라의 선택을 비교할 때는 해당 두 경로의 앞선 입력·제어와 0.75초 직전 상태를 따로 대조했다. 외부 반복 대 외부 → 손목은 128/128쌍, 손목 반복 대 손목 → 외부는 127/128쌍이 일치했다. 후자의 불일치는 배치 3·옮긴 위치·`drawer-1-3-k0`·두 번째 모델·시드 5에서 나타났다. 0.50초의 물리 상태·원래 영상은 같았지만 76 mm 손목 영상의 해시가 달랐으며 두 경로의 30초 점유는 모두 없었다. 다른 조건의 렌더 차이를 이유로 입력이 일치하는 비교쌍까지 제외하지 않는다. 첫 교환 카메라가 다른 외부 반복과 손목 반복을 비교하면 0.75초 그리퍼 위치는 중앙값 2.31 mm 달랐다. 이 차이를 정책 내부 기억의 효과로 분리한 실험은 아니다.

두 모델 실행의 같은 시작 조합 384쌍에서 최초 입력·난수는 모두 같았지만 첫 응답의 명령 해시는 모두 달랐다. 첫 제어의 최대 절댓값 차이는 0.00284였다. 첫 접촉은 320/384쌍, 15초·30초 칸 점유는 362/384쌍·321/384쌍에서 같았다. 직전 실험과 공유하는 네 조건의 512경로도 원시 기하와 서버 수신 기록에서 다시 셌다. 이전과 이번의 첫 접촉은 432/512쌍, 15초·30초 점유는 480/512쌍·444/512쌍에서 같았다. 새 정책 실행의 변동과 저장 명령 재생의 일치도는 별도로 판정한다. [모델 재실행·직전 실험과의 대응](./results/2026-11-30-drawer-camera-repeat/verification.json)

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
archive="$recipe/results/2026-11-30-drawer-camera-repeat"
(cd "$archive" && sha256sum -c SHA256SUMS)
sh "$recipe/drawer_camera_repeat.sh" verify "$archive"
run_dir=$(mktemp -d)
sh "$recipe/drawer_camera_repeat.sh" replay "$archive" "$run_dir/replay.json"
# 같은 설계로 정책부터 새로 수집할 때
sh "$recipe/drawer_camera_repeat.sh" collect "$run_dir/new-study"
```

<details>
<summary>새 수집의 영상 복원·채점·물리 재생·보관</summary>

```sh
packet=$(cd "$recipe" && pwd)
docker run --rm --pull never --network none --gpus device=0 --shm-size 2g \
  -e MUJOCO_EGL_DEVICE_ID=0 -e OPENBLAS_NUM_THREADS=1 -e OMP_NUM_THREADS=1 \
  -v "$packet:/packet:ro" -v "$run_dir:/runs" --entrypoint /opt/resteer/.venv/bin/python \
  paper-revision-p0:7329c159 /packet/drawer_camera_repeat_audit.py /runs/new-study
sh "$recipe/drawer_camera_repeat.sh" score "$run_dir/new-study"
sh "$recipe/drawer_camera_repeat.sh" pack "$run_dir/new-study" "$run_dir/result"
docker run --rm --pull never --network none -v "$packet:/packet:ro" -v "$run_dir:/runs" \
  --entrypoint /bin/sh paper-feedback-p0:6013881b0df1d40e -c \
  'python3 /packet/plot_drawer_camera_repeat.py /runs/result/verification.json /runs/result/drawer_camera_repeat.png &&
   cd /runs/result && sha256sum drawer_camera_repeat.png >> SHA256SUMS &&
   LC_ALL=C sort -k2,2 -o SHA256SUMS SHA256SUMS'
sh "$recipe/drawer_camera_repeat.sh" verify "$run_dir/result"
```

</details>

원본과 압축 해제한 보관본의 768경로를 각각 물리 재생했다. 매 재생에서 준비 제어 122,880개, 팔 복귀 제어 46,080개, 정책 제어 414,720개를 실행했다. 모든 정책 제어 뒤의 접촉·수납 상태와 마지막 물리 상태 해시가 수집본과 같았다. 재렌더한 영상 해시 또는 변경 픽셀 수에 차이가 기록된 질의는 82,944개 중 원본 53개·보관본 46개였으며, 그중 첫 네 질의에서는 각각 5개·4개였다. 저장 명령의 물리 재현과 영상 렌더의 동일성을 구분한다. [두 재생의 경로별 기록](./results/2026-11-30-drawer-camera-repeat/physical_replay.json) · [보관 파일 해시](./results/2026-11-30-drawer-camera-repeat/SHA256SUMS)

공통 시작 상태·난수·실행 환경·수집 및 분석 소스·감사 기록은 [첫 번째 모델 보관본](./results/2026-11-30-drawer-camera-repeat/model-1.tar.xz)에, 역순 실행의 명령·물리 경로·서버 수신 기록은 [두 번째 모델 보관본](./results/2026-11-30-drawer-camera-repeat/model-2.tar.xz)에 담았다. 중복 로그는 한 번씩 보관하고 원래 경로를 `audit/log-index.json`에 남겼다. `verify`와 `replay`는 두 파일이 함께 있는 결과 폴더를 입력으로 받는다.

<a id="drawer-camera-placement"></a>

## 첫 0.5초의 관측을 맞춘 뒤 영상 수를 줄였을 때의 위 칸 수납

모든 경로가 정책 시작 후 0.00초와 0.25초에 두 카메라로 76 mm 폭을 본다. 실제 아래 서랍은 약 160 mm 열린 채다. 0.50초·0.75초의 여섯 조건은 실제 폭으로 복귀, 두 시야를 두 번 교환, 앞 시점에만 동시 교환, 뒤 시점에만 동시 교환, 외부 → 손목, 손목 → 외부다. 네 후보는 뒤 구간에 카메라 영상 두 장을 교환한다. 그리퍼가 그릇이나 세 서랍에 닿으면 교환을 중단한다. [설계](./drawer/drawer_camera_placement.json) · [공통 앞 구간과 영상 선택](./drawer_camera_placement.py)

로컬 Docker(`unix:///var/run/docker.sock`, linux/amd64)의 RTX 5090, CUDA 12.6, JAX 0.5.3, MuJoCo 3.2.3에서 같은 `pi05_libero` 체크포인트를 사용했다. 이미지 ID와 체크포인트 파일 17개, 수집 소스 80개의 해시를 대조했다. 시작 상태와 영상 복원은 직전 카메라 실험의 검증 코드를 재사용한다. 두 배치의 복귀 자세 네 개, 그리퍼 위치 두 개, 여덟 시드에서 여섯 조건을 짝짓고 두 모델 실행에서 반복했다. 각 실행은 빈 컴파일 캐시와 새 정책 프로세스를 사용하며 두 번째 배정 순서는 뒤집었다. 시뮬레이터 여섯 개로 384경로씩 수집하는 데 60.6분·61.1분이 걸렸다. [시작 상태·환경 확인](#drawer-camera-order)

주 지표는 팔 복귀 3초를 포함한 30초 위 칸 점유다. 네 장 대조와 각각 짝지어 점유 유지·상실·추가·양쪽 실패를 센다. 지지·해제 지표는 종료 시점의 그릇–위 서랍 접촉과 마지막 20개 제어(1초) 동안 그릇이 위 칸에 있고 그리퍼와 접촉하지 않았을 것을 함께 요구한다. 원시 접촉 쌍과 칸별 좌표로 결과를 다시 계산하고, 서버 수신 영상·난수·명령으로 실제 교환과 공통 앞 구간을 대조한다. [채점과 독립 검산](./drawer_camera_placement_score.py)

768경로·82,944건의 정책 수신 기록을 독립 검산했다. 128묶음 모두 첫 두 질의의 수신 영상·고유감각·난수·명령과 첫 열 개 제어가 같았고, 0.50초 직전 물리 상태·두 시야·그리퍼 자세도 같았다. 모든 경로가 예정된 교환을 마쳤다. 실제 교환은 총 2,560질의·4,608장으로, 공통 앞 구간 3,072장과 뒤 구간 1,536장이었다. 첫 네 질의에서 실제 아래 서랍 폭은 159.840–159.916 mm였다. [묶음별 동일성·카메라별 교환 수](./results/2026-11-30-drawer-camera-placement/verification.json)

시드 0·첫 모델 실행의 48경로를 명령부터 복원해 0.50초·0.75초의 96질의를 다시 렌더링했다. 96/96회 두 영상 해시와 변경 픽셀 수가 수집본과 같았고, 수신 기록의 영상도 일치했다. 전체 수집의 참조 영상 복원 과정에서 기록된 차이 11건은 모두 1픽셀이었다. 최종 수신 영상은 경로별 채점에서 다시 검사했다. [영상 복원 검사와 보관 코드](./drawer_camera_placement_report.py)

두 모델 실행의 같은 시작 조합 384쌍에서 첫 입력과 난수는 전부 같았지만 첫 응답 전체의 해시는 모두 달랐다. 첫 제어의 최대 절댓값 차이는 0.00293이었다. 첫 접촉은 334/384쌍, 15초·30초의 칸 점유는 368/384쌍·343/384쌍에서 같았다. 이전 그리퍼 위치 실험의 전체 1초 교환 128경로도 원시 기하와 수신 기록으로 다시 셌다. 이전과 이번의 첫 접촉은 113/128쌍, 15초·30초 점유는 118/128쌍·102/128쌍에서 일치했다. 같은 모델의 재실행과 저장 명령의 물리 재생은 별도로 판정한다. [모델 재실행·이전 대조와의 대응](./results/2026-11-30-drawer-camera-placement/verification.json)

원본과 압축 해제한 보관본의 768경로를 각각 물리 재생했다. 매 재생에서 준비 제어 122,880개, 팔 복귀 제어 46,080개, 정책 제어 414,720개를 실행했고, 모든 정책 제어 뒤의 접촉·수납 상태와 마지막 물리 상태 해시가 수집본과 일치했다. 재렌더한 영상 해시 또는 변경 픽셀 수에 차이가 있었던 질의는 82,944개 중 원본 재생 39개·보관본 재생 38개였으며, 첫 네 질의에서는 모두 0개였다. 두 재생 기록은 경로 이름으로 정렬한 뒤 비교한다. [두 재생의 검증 기록](./results/2026-11-30-drawer-camera-placement/physical_replay.json) · [보관 파일 해시](./results/2026-11-30-drawer-camera-placement/SHA256SUMS)

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
archive="$recipe/results/2026-11-30-drawer-camera-placement"
(cd "$archive" && sha256sum -c SHA256SUMS)
sh "$recipe/drawer_camera_placement.sh" verify "$archive"
run_dir=$(mktemp -d)
sh "$recipe/drawer_camera_placement.sh" replay "$archive" "$run_dir/replay.json"
# 정책을 새로 불러와 768경로를 수집할 때
sh "$recipe/drawer_camera_placement.sh" collect "$run_dir/new-study"
```

<details>
<summary>새 수집의 영상 복원 검사·채점·물리 재생·보관</summary>

```sh
packet=$(cd "$recipe" && pwd)
docker run --rm --pull never --network none --gpus device=0 --shm-size 2g \
  -e MUJOCO_EGL_DEVICE_ID=0 -e OPENBLAS_NUM_THREADS=1 -e OMP_NUM_THREADS=1 \
  -v "$packet:/packet:ro" -v "$run_dir:/runs" --entrypoint /opt/resteer/.venv/bin/python \
  paper-revision-p0:7329c159 /packet/drawer_camera_placement_report.py /runs/new-study --pixels
sh "$recipe/drawer_camera_placement.sh" score "$run_dir/new-study"
sh "$recipe/drawer_camera_placement.sh" pack "$run_dir/new-study" "$run_dir/result"
docker run --rm --pull never --network none -v "$packet:/packet:ro" -v "$run_dir:/runs" \
  --entrypoint /bin/sh paper-feedback-p0:6013881b0df1d40e -c \
  'python3 /packet/plot_drawer_camera_placement.py /runs/result/verification.json /runs/result/drawer_camera_placement.png &&
   cd /runs/result && sha256sum drawer_camera_placement.png >> SHA256SUMS &&
   LC_ALL=C sort -k2,2 -o SHA256SUMS SHA256SUMS'
sh "$recipe/drawer_camera_placement.sh" verify "$run_dir/result"
```

</details>

<a id="drawer-camera-order"></a>

## 좁은 서랍을 두 시야에 동시에 보여주는 조건과 순서대로 보여주는 조건

로컬 Docker(`unix:///var/run/docker.sock`, linux/amd64)에서 RTX 5090, CUDA 12.6, JAX 0.5.3과 MuJoCo 3.2.3을 사용했다. `pi05_libero` 체크포인트 파일 17개와 실행 이미지 ID를 직전 보관본과 대조했다. LIBERO-Goal 배치 2와 3의 복귀 자세 네 개에서 그리퍼의 원래 위치와 상대 배치의 위치를 사용했다. 기존 완전 개방 상태 8개와 76 mm 참조 상태 8개를 복원하고, 실제 폭·외부 단독·손목 단독·두 카메라 교환의 영상 해시를 확인했다. [사전 설계](./drawer/drawer_camera_order.json) · [직전 카메라 실험](#drawer-camera-window)

교환 시점은 정책 시작 후 0.50초와 0.75초다. 한 번 받은 영상으로 다섯 개의 20 Hz 제어를 실행한다. 두 시점 중 한 번만 두 카메라를 바꾸거나, 두 시점에 외부 → 손목 또는 손목 → 외부 순서로 하나씩 바꿨다. 실제 폭을 계속 보여주는 조건과 두 시점 모두 두 카메라를 바꾸는 조건을 대조로 삼았다. 각 시점에서 현재 경로의 물리 상태를 복제해 아래 서랍만 76 mm 폭으로 렌더링했다. 선택한 영상과 미교환 영상, 그리퍼 위치·방향·손가락 상태를 기록했다. 그리퍼가 세 서랍이나 그릇에 닿으면 이후 교환을 중단했다. [영상 선택과 물리 상태 기록](./drawer_camera_order.py)

같은 자세·위치·시드·모델 실행의 여섯 경로를 한 묶음으로 비교한다. 각 자세의 여덟 시드를 별도 정책 프로세스와 빈 컴파일 캐시로 두 번 실행하고 두 번째 배정 순서를 뒤집었다. 시뮬레이터 여섯 개를 병렬로 사용해 384경로씩 수집하는 데 각각 60.5분과 60.2분이 걸렸다. 첫 접촉은 그리퍼의 접촉 지오메트리로, 15초·30초 점유는 각 칸의 영역과 그릇 중심으로 판단한다. 시계에는 정책 시작 전 팔 복귀 3초가 포함된다. [조건별 채점](./drawer_camera_order_score.py) · [접촉·위치·전달 영상의 독립 검사](./drawer_camera_order_audit.py)

별도 Docker 실행에서 8개 출발 상태의 물리를 고정하고 여섯 조건의 두 시점을 각각 적용했다. 96회 모두 실제로 전달할 영상이 해당 폭의 참조와 일치했다. 이어서 직전 보관본의 시드 0 명령을 각 출발 상태의 첫 실제 접촉까지 재생했다. 그 시점에 교환을 지정해 본 64회 모두 두 카메라에 원래 영상을 전달했다. 이 검사는 접촉 뒤 교환을 막는 코드의 동작을 확인한 것이며, 아래의 경로별 실제 교환 횟수는 새 정책 실행에서 측정했다. [영상 선택과 접촉 중단 검사](./drawer_camera_order_audit.py)

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
archive="$recipe/results/2026-11-30-drawer-camera-order"
(cd "$archive" && sha256sum -c SHA256SUMS)
sh "$recipe/drawer_camera_order.sh" verify "$archive"
run_dir=$(mktemp -d)
sh "$recipe/drawer_camera_order.sh" replay "$archive" "$run_dir/replay.json"
# 같은 체크포인트에서 정책을 새로 실행할 때
sh "$recipe/drawer_camera_order.sh" collect "$run_dir/new-study"
```

<details>
<summary>새 수집에서 복원 검사·그림·두 번의 물리 재생까지 포함한 보관본 만들기</summary>

```sh
packet=$(cd "$recipe" && pwd)
docker run --rm --pull never --network none --gpus device=0 --shm-size 2g \
  -e MUJOCO_EGL_DEVICE_ID=0 -e OPENBLAS_NUM_THREADS=1 -e OMP_NUM_THREADS=1 \
  -v "$packet:/packet:ro" -v "$run_dir:/runs" --entrypoint /bin/sh paper-revision-p0:7329c159 -ec '
    py=/opt/resteer/.venv/bin/python
    "$py" /packet/drawer_camera_order_audit.py /runs/new-study --starts
    "$py" /packet/drawer_camera_order_audit.py /runs/new-study
  '
sh "$recipe/drawer_camera_order.sh" score "$run_dir/new-study"
docker run --rm --pull never --network none -v "$packet:/packet:ro" -v "$run_dir:/runs" \
  --entrypoint /usr/bin/python3 paper-feedback-p0:6013881b0df1d40e /packet/plot_drawer_camera_order.py \
  /runs/new-study/verification.json /runs/new-study/drawer_camera_order.png
sh "$recipe/drawer_camera_order.sh" pack "$run_dir/new-study" "$run_dir/result"
```

</details>

첫 번째 모델 실행의 시드 0에서 모든 자세·그리퍼 위치·영상 순서를 포함한 48경로를 별도로 복원했다. 저장 명령으로 각 경로의 처음 15개 제어를 재생하면서 0.50초와 0.75초의 실제 폭 영상과 76 mm 영상을 다시 그렸다. 96/96질의에서 실제 폭 영상의 해시가 수집본과 같았고, 독립적으로 선택한 두 영상도 서버 수신값과 일치했다. 교환이 배정된 질의에서는 76 mm 영상의 해시도 수집본과 같았다. [각 질의의 복원 코드](./drawer_camera_order_audit.py)

저장소의 `verify`는 같은 결과 폴더에 있는 두 압축 파일을 함께 풀어 다시 채점하고, 직전 실험의 보관본에서 대조 경로와 독립 지오메트리 채점기를 읽는다. 첫 파일에는 공통 시작 상태·난수·실행 환경·소스·감사 기록과 첫 번째 모델 실행이, 두 번째 파일에는 역순으로 배정한 두 번째 모델 실행의 명령·물리 경로·서버 수신 기록이 들어 있다. 같은 내용의 시뮬레이터 로그는 한 번씩만 보관하고 원래 경로를 `audit/log-index.json`에 남겼다. [첫 번째 실행과 공통 자료](./results/2026-11-30-drawer-camera-order/model-1.tar.xz) · [두 번째 실행](./results/2026-11-30-drawer-camera-order/model-2.tar.xz)

82,944개 서버 수신 기록에서 배정한 1,024질의의 영상 1,536장이 실제 교환됐다. 접촉으로 일찍 중단된 교환은 없었다. 실제 폭은 159.840–159.916 mm였고 외부 영상에서 달라진 픽셀은 3,244–3,250개였다. 손목 영상은 0.50초에 9,034–10,419개, 0.75초에 9,119–13,075개였다. 실제 폭 재렌더 과정에서 픽셀 차이를 기록한 시도는 27회였으며 한 카메라에서 최대 3픽셀이었다. 교환 전 두 입력과 처음 열 제어는 128/128묶음에서 같았다. 0.50초에 재렌더한 76 mm 영상까지 같았던 126묶음으로 제한해도, 네 장 대조에서 달라진 접촉을 두 장 조건이 재현한 횟수는 네 방식 각각 0/57이었다. [경로별 입력과 교환 횟수](./results/2026-11-30-drawer-camera-order/verification.json)

두 모델 실행을 짝지으면 첫 입력과 난수는 384/384쌍에서 같았고 첫 응답의 명령 해시는 모두 달랐다. 첫 제어의 성분별 최대 차이는 0.00329였다. 첫 접촉은 379/384쌍, 15초와 30초 점유는 각각 377/384쌍과 374/384쌍에서 같았다. 직전 카메라 실험과 공유하는 실제 폭·네 장 대조 256경로에서는 첫 접촉이 245회, 15초 점유가 253회, 30초 점유가 241회 일치했다. 첫 접촉 변화 여부는 직전 실험과 124/128묶음에서 일치했다. [독립 채점과 대조군 재실행](./results/2026-11-30-drawer-camera-order/verification.json)

768경로의 저장 명령을 수집 원본과 압축 해제한 보관본에서 각각 물리 재생했다. 재생마다 준비 제어 122,880개, 팔 복귀 제어 46,080개, 정책 제어 414,720개를 실행했다. 768경로 모두에서 각 정책 제어 후의 접촉·수납 상태와 마지막 물리 상태 해시가 수집본과 일치했다. 재렌더한 영상의 해시 또는 달라진 픽셀 수에 차이가 있었던 질의는 전체 82,944개 중 각각 31개와 30개였고, 그중 0.50초·0.75초 질의는 각각 3개와 6개였다. [두 물리 재생의 경로별 기록](./results/2026-11-30-drawer-camera-order/physical_replay.json) · [보관 파일 해시](./results/2026-11-30-drawer-camera-order/SHA256SUMS)

위 칸에 수납한 경로 `drawer-1-2-k1-native-bottom.both-b2-s3`를 본 실험이 끝난 후 골랐다. 같은 자세·위치·시드의 여섯 영상 조건을 빈 컴파일 캐시와 새 정책 프로세스에서 두 번 더 수집했다. 새 경로 12개의 최초 입력·난수는 대응하는 본 실험 기록과 일치했다. 두 추가 실행 모두 네 장 대조는 정책 제어 28번째에 위 서랍에 처음 닿고 179번째에 그릇이 위 칸에 들어갔다. 15초·30초 시점은 저장된 `rows`의 240번째·540번째 행이다. 본 실험과 추가 실행의 위 칸 경로 세 개 모두 이 두 행에서 `bowl_in`이 참이고, `bowl_top_pairs`에 접촉 쌍이 다섯 개이며, `gripper_pairs`는 비어 있다. 추가 12경로도 저장 명령으로 재생해 매 단계의 상태를 대조했고, 이 재생에서는 영상 차이가 기록된 질의가 없었다. [추가 실행 보관본](./results/2026-11-30-drawer-camera-order/upper_repeat.tar.xz) · [선택 조건·독립 재채점·재생 코드](./repeat_drawer_camera_order.py)

```sh
packet=$(cd "$recipe" && pwd)
docker run --rm --pull never --network none -v "$packet:/packet:ro" \
  --entrypoint /opt/resteer/.venv/bin/python paper-revision-p0:7329c159 \
  /packet/repeat_drawer_camera_order.py verify /packet/results/2026-11-30-drawer-camera-order \
  /packet/results/2026-11-30-drawer-camera-order/upper_repeat.tar.xz
```

<details>
<summary>같은 자세·시드에서 추가 12경로를 정책부터 다시 수집하기</summary>

```sh
image=paper-revision-p0:7329c159
repeat_dir=$(mktemp -d)
primary=/packet/results/2026-11-30-drawer-camera-order
docker run --rm --pull never --network none --hostname localhost --gpus device=0 --shm-size 2g \
  -e MUJOCO_EGL_DEVICE_ID=0 -e OMP_NUM_THREADS=1 -e OPENBLAS_NUM_THREADS=1 \
  -e REVISION_IMAGE_ID="$(docker image inspect --format '{{.Id}}' "$image")" \
  -v paper-revision-p0-data:/data:ro -v "$packet:/packet:ro" -v "$repeat_dir:/runs" \
  --entrypoint /opt/resteer/third_party/openpi/.venv/bin/python "$image" \
  /packet/repeat_drawer_camera_order.py collect "$primary" /runs/repeat
docker run --rm --pull never --network none --gpus device=0 --shm-size 2g \
  -e MUJOCO_EGL_DEVICE_ID=0 -e OMP_NUM_THREADS=1 -e OPENBLAS_NUM_THREADS=1 \
  -v "$packet:/packet:ro" -v "$repeat_dir:/runs" --entrypoint /opt/resteer/.venv/bin/python "$image" \
  /packet/repeat_drawer_camera_order.py seal "$primary" /runs/repeat /runs/repeat.tar.xz
```

</details>

<a id="drawer-camera-window"></a>

## 뒤 0.5초의 외부·손목 카메라 개별 교환

로컬 Docker 이미지 `paper-revision-p0:7329c159`와 RTX 5090에서 `pi05_libero` 체크포인트를 실행했다. LIBERO-Goal 배치 2와 3에서 각각 두 복귀 자세를 사용했고 그리퍼는 원래 위치 또는 상대 배치의 위치에서 출발했다. 완전히 열린 아래 서랍 8개 장면(159.84–159.92 mm)과 같은 자세에서 실제로 76 mm 연 참조 장면 8개를 이전 보관본에서 복원했다. 예비 실행과 본 수집에서 시작 물리 해시와 고유감각이 일치했다. 각 완전 개방 장면에서 실제 폭, 외부만 76 mm, 손목만 76 mm, 두 카메라 모두 76 mm의 입력을 검사했다. 여기에 76 mm 참조의 원래 영상 검사 8회를 더한 40회 모두에서 두 실행이 전달한 영상 80장의 해시가 일치했다. [사전 설계](./drawer/drawer_camera_window.json) · [기존 그리퍼 위치와 물리 검증](#drawer-gripper-position)

정책은 20 Hz 제어 다섯 개마다 한 번 영상을 받았다. 세 번째·네 번째 질의(정책 시작 후 0.5–1초)에서 현재 물리 상태를 복사해 아래 서랍 폭만 76 mm로 그렸다. 교환할 카메라에는 해당 렌더를, 나머지에는 같은 순간 그 경로에서 실제로 보이는 영상을 보냈다. 세 번째 질의의 명령이 달라지면 다음 질의의 팔 자세도 달라질 수 있어, 교환 이후의 고유감각과 미교환 영상은 경로마다 자기 물리 상태와 대조했다. 각 질의에 원래 두 영상, 참조 폭의 두 영상(교환 시), 실제 보낸 두 영상의 해시와 변경 픽셀 수를 기록했다. 그리퍼의 상태·지시·난수는 서버 수신 기록과 대조했다. 첫 과제 접촉 이후에는 원래 영상을 보냈다. [카메라별 영상 선택](./drawer_camera_routing.py) · [실제 폭과 교환 폭의 물리·렌더 검사](./drawer_camera_window.py)

배치·자세·그리퍼 위치·시드·모델 실행이 같은 네 경로를 한 묶음으로 비교했다. 각 배치·위치에 32묶음(두 자세 × 여덟 시드 × 두 모델 실행), 전체 128묶음이다. 같은 체크포인트를 별도의 프로세스와 빈 JAX 컴파일 캐시로 두 번 불러왔고 두 번째는 조건의 배정 순서를 뒤집었다. 첫 접촉은 그리퍼와 세 서랍·그릇의 지오메트리 접촉에서, 15초·30초 점유는 그릇 중심과 칸별 영역 좌표에서 계산했다. 두 시점에는 팔 복귀 3초가 포함된다. 실제 폭과 두 영상 교환의 첫 접촉이 다른 묶음에 대해 외부·손목 단독 조건이 두 영상 교환의 정확한 대상을 재현했는지 계산한다. [채점과 대응쌍 집계](./drawer_camera_window_score.py) · [외부·손목 카메라의 실제 입력 예](./results/2026-11-26-drawer-camera-window/drawer_camera_inputs.png)

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
archive="$recipe/results/2026-11-26-drawer-camera-window"
(cd "$archive" && sha256sum -c SHA256SUMS)
sh "$recipe/drawer_camera_window.sh" verify "$archive"
report_dir=$(mktemp -d)
sh "$recipe/drawer_camera_window.sh" replay "$archive" "$report_dir/replay.json"
# 체크포인트에서 512경로를 새로 수집할 때
sh "$recipe/drawer_camera_window.sh" collect "$report_dir/new-study"
```

55,296개 정책 질의의 서버 수신 기록을 확인했다. 배정한 768질의 모두에서 교환이 이뤄졌고, 바꾼 카메라 영상은 총 1,024장이었다. 224×224 영상에서 실제 폭 대비 바뀐 픽셀은 외부 3,244–3,250개, 손목 9,042–13,446개였다. 교환 시점의 실제 아래 서랍 폭은 159.84–159.92 mm였다. 첫 번째 모델 실행의 시드 0에서 자세·위치·영상 조건을 모두 포함한 32경로를 따로 복원해 두 교환 시점의 영상을 다시 그렸다. 이 64질의의 실제·76 mm 영상과 선택한 두 영상의 해시는 모두 보관 기록과 일치했다. [카메라 입력 예](./results/2026-11-26-drawer-camera-window/drawer_camera_inputs.png) · [질의별 기록·독립 렌더 코드와 원본 영상](./results/2026-11-26-drawer-camera-window/study.zip)

교환 전 두 질의의 입력과 처음 열 제어, 첫 교환 직전의 물리 상태는 128/128묶음에서 같았다. 첫 교환 직전 실제 영상도 모든 묶음에서 같았다. 76 mm로 다시 그린 두 영상의 해시까지 일치한 127묶음에서 주 분석을 반복하면, 두 영상 교환으로 접촉이 바뀐 57묶음 중 외부 단독 재현 5회, 손목 단독 0회, 양쪽 모두 재현 실패 52회였다. 원래 폭을 다시 그리는 과정에서 관측 영상과 차이를 기록한 렌더 시도는 8회였고 차이는 한 카메라에서 최대 한 픽셀이었다. [입력 일치 여부·조건별 결과](./results/2026-11-26-drawer-camera-window/verification.json)

독립 채점기는 접촉 지오메트리 쌍과 그릇·서랍 영역 좌표에서 512경로의 첫 접촉과 점유를 다시 계산하고, 수신 기록으로 교환된 카메라를 확인했다. 이전 그리퍼 위치 실험의 실제 폭·두 영상 교환 대조 256경로와 비교하면 첫 접촉은 250/256, 15초 점유는 256/256, 30초 점유는 249/256경로에서 일치했다. 두 영상 교환이 첫 접촉을 바꿨는지에 대한 판정은 126/128묶음에서 같았고, 두 차이는 모두 배치 3의 옮긴 위치에서 반대 방향으로 하나씩 발생했다. [이전 대조 보관본](./results/2026-11-26-drawer-gripper-position/study.zip) · [독립 채점 코드와 검산값이 담긴 이번 보관본](./results/2026-11-26-drawer-camera-window/study.zip)

빈 캐시에서 각각 불러온 두 모델 실행을 짝지으면 첫 서버 입력과 난수는 256/256쌍에서 같았고 첫 응답의 명령 해시는 모두 달랐다. 첫 제어의 성분별 절댓값 차이는 최대 0.00293이었다. 첫 접촉 대상은 249/256쌍, 15초 점유는 251/256쌍, 30초 점유는 246/256쌍에서 일치했다. 두 대조의 접촉이 같았는지와 어느 단독 카메라가 재현했는지를 합친 분류는 61/64묶음에서 같았다. [모델 실행별 원자료와 분류](./results/2026-11-26-drawer-camera-window/verification.json)

원본 수집 폴더와 별도로 푼 압축 보관본에서 저장 명령을 한 번씩 재생했다. 두 번 모두 512경로의 준비 제어 81,920개와 팔 복귀 제어 30,720개를 재생했고, 이어진 정책 제어 276,480개의 접촉·점유 기록과 512개 종단 물리 해시가 수집본과 일치했다. EGL로 다시 그린 영상은 두 재생에서 각각 55,296질의 중 18회 수집 당시와 달랐다. 이 중 두 교환 시점에 해당하는 차이는 원본 재생 1회, 보관본 재생 3회였다. [경로별 물리 재생](./results/2026-11-26-drawer-camera-window/physical_replay.json) · [보관 파일 체크섬](./results/2026-11-26-drawer-camera-window/SHA256SUMS)

<a id="drawer-gripper-position"></a>

## 아래 서랍 앞에서 그리퍼의 출발 위치 교환

LIBERO-Goal 배치 2와 3의 두 복귀 자세를 순서대로 짝지었다. 각 자세에서 이전 실험의 서랍 열기 160개 제어를 재생했다. 이후 두 조건 모두 같은 방향으로 물러나는 8개 제어와, 관절 목표로 돌아가는 52개 제어를 사용했다. 원래 위치 대조에는 기존 관절 목표를 썼다. 옮긴 조건에서는 상대 배치의 그리퍼 위치까지 필요한 변위를 계산하고, 원래 손목 방향을 유지하는 관절 목표를 별도의 MuJoCo 상태에서 역기구학으로 구했다. 실제 장면에서는 두 조건 모두 관절 제어와 같은 손가락 열기 명령으로 이동했다. 복귀 뒤 그릇·접시와 아래 서랍에는 각 자세의 원래 설정을 적용했다. [사전 설계](./drawer/drawer_gripper_position.json) · [관절 목표와 검증 코드](./drawer_gripper_position_starts.py)

네 자세에서 완전히 열린 아래 서랍과 영상 기준용 76 mm 서랍을 각각 준비해 총 16개 시작 상태를 만들었다. 독립 예비 실행과 본 수집에서 16개 상태의 물리 해시와 외부·손목 영상이 모두 일치했다. 원래 위치의 두 폭에서 얻은 기준 영상 16장도 이전 보관본과 일치했다. 아래 서랍의 실제 완전 개방 폭은 159.84–159.92 mm였다. 팔을 움직인 두 조건에서 복귀 도중 물체·서랍 좌표의 최대 차이는 0 mm였다. 시작 때 그릇과 접시는 탁자에 지지됐고 그리퍼나 서랍에 닿지 않았다. 별도의 1초 정지 검사에서도 물체·서랍 이동은 0 mm였다. [상태·속도·지지·영상별 픽셀 실측](./results/2026-11-26-drawer-gripper-position/verification.json)

아래 서랍이 실제로 완전히 열린 장면에서 같은 지시와 체크포인트로 384경로를 실행했다. 실제 폭을 유지하거나, 정책 시작 후 0.5–1초 또는 0–1초에 두 카메라에 76 mm의 폭을 보여줬다. 개입할 때마다 현재 장면을 복제해 아래 서랍의 슬라이드만 바꿔 영상을 그렸다. 첫 과제 접촉 이후에는 실제 영상을 보냈다. 제어는 20 Hz, 정책 질의는 다섯 제어마다 한 번이다. 15·30초 수납 시계에는 팔 복귀 3초가 포함된다. 자세별 여덟 시드를 두 번째 모델 실행에서 역순으로 배정했다. [실행·채점 코드](./drawer_gripper_position.py)

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
archive="$recipe/results/2026-11-26-drawer-gripper-position"
(cd "$archive" && sha256sum -c SHA256SUMS)
sh "$recipe/resume.sh" verify-drawer-gripper-position "$archive"
report_dir=$(mktemp -d)
sh "$recipe/resume.sh" replay-drawer-gripper-position "$archive" "$report_dir/replay.json"
# 체크포인트에서 정책을 새로 실행할 때
sh "$recipe/resume.sh" drawer-gripper-position "$report_dir/new-study"
```

그리퍼가 실제 이동한 거리는 30.003–30.006 mm, 목표 위치 오차는 최대 0.00682 mm였다. 원래 자세 대비 방향 차이는 최대 0.00265°, 두 손가락 간격 차이는 최대 0.00470 mm였다. 시작 시점 그리퍼의 병진 속력은 0.094–0.147 mm/s, 각속력은 0.120–0.181°/s였다. 16개 출발 상태를 다시 복원해 그리퍼 사이트의 야코비안과 관절계 속도의 곱을 MuJoCo의 사이트 속도와 대조했다. 완전 개방 장면에서 위치를 교환하면 224×224 영상 중 외부 카메라는 3,220–3,226픽셀, 손목 카메라는 41,907–42,034픽셀이 달라졌다. 원래 관절 위치·속도와 여덟 성분의 정책 상태, 두 속도 계산과 이미지 해시는 보관본의 `preparation/`과 `audit/`에 있다. [원본과 실행 환경](./results/2026-11-26-drawer-gripper-position/study.zip)

정책에 지시·상태·영상·난수가 의도대로 전달됐는지 41,472개 수신 기록을 검산했다. 실제 폭 대조와 뒤 구간 교환 경로의 첫 두 질의와 첫 열 제어는 128/128쌍에서 같았다. 첫 네 질의의 1,536시점에서 장면 물리 해시와 자기 폭 영상을 확인했고, 배정한 768질의 모두에서 76 mm 영상이 전달됐다. 자기 영상을 맞추려고 다시 그린 시도 14회에서 관측한 차이는 카메라당 최대 한 픽셀이었다. 별도 코드가 384경로의 그리퍼 접촉 지오메트리와 서랍 영역 좌표로 첫 접촉과 수납을 다시 계산했다. [채점·렌더링 검사](./results/2026-11-26-drawer-gripper-position/verification.json)

원래 위치에서 수집한 192경로의 시작 물리, 첫 서버 입력과 난수는 이전 그릇 실험의 원래 위치와 전부 일치했다. 첫 다섯 제어는 192쌍 모두 소폭 달랐다. 대응쌍별 최대 성분 차이의 중앙값은 0.00165, 최댓값은 0.00247이었다. 첫 접촉 대상은 178/192쌍, 15초 점유는 190/192쌍, 30초 점유는 172/192쌍에서 일치했다. 뒤 구간이 실제 폭 대조의 첫 접촉을 바꾼 빈도는 두 수집 모두 배치 2에서 32/32, 배치 3에서 0/32였다. 같은 체크포인트·이미지·라이브러리에서 발생한 출력 차이의 원인은 이 비교만으로 특정할 수 없다. [이전 연구의 수신·명령 원본](./results/2026-11-26-drawer-bowl-position/study.zip) · [같은 입력의 제어 비교](./results/2026-11-26-drawer-gripper-position/independent_repeat.zip)

본 수집의 두 모델 프로세스는 같은 컨테이너의 JAX 컴파일 캐시 경로를 사용했다. 192개 대응쌍 모두에서 첫 20개 제어, 첫 접촉 대상, 15초·30초 점유가 같았고, 종단 물리 해시는 186쌍이 같았다. 최초 수집 폴더와 압축 보관본에서 각 384경로의 저장 명령을 한 번씩 재생했다. 두 번 모두 207,360개 후속 제어의 접촉·점유 기록과 모든 종단 물리 해시가 수집본과 일치했다. 재렌더링 차이는 41,472질의 중 각각 18회와 16회였으며, 첫 네 질의 중에는 각 1회였다. [두 물리 재생의 경로별 기록](./results/2026-11-26-drawer-gripper-position/physical_replay.json)

이전 수집과의 첫 출력 차이를 점검하기 위해 별도 Docker 컨테이너와 빈 JAX 컴파일 캐시로 체크포인트를 한 번 더 불러왔다. 두 배치·두 자세·두 위치에서 짝수 시드 0·2·4·6의 실제 폭 대조와 뒤 구간 교환을 다시 수집했다. 64경로의 첫 서버 입력·난수가 본 수집과 같았고, 처음 다섯 제어의 최대 성분 차이는 0.00391이었다. 개별 첫 접촉 대상은 61/64, 15초 점유는 64/64, 30초 점유는 60/64경로에서 같았다. 같은 위치에서 뒤 구간이 첫 접촉을 바꿨는지에 대한 판정은 32/32쌍에서 재현됐다. 배치 2는 원래 위치 8/8 → 옮긴 위치 0/8, 배치 3은 0/8 → 6/8이었다. 이 64경로의 명령 34,560개도 재생해 물리 기록과 종단을 확인했다. 재렌더링 차이는 6,912질의 중 2회였다. [독립 반복 코드](./repeat_gripper_position.py) · [보조 수집·재생·이전 수집 비교](./results/2026-11-26-drawer-gripper-position/independent_repeat.zip) · [전체 체크섬](./results/2026-11-26-drawer-gripper-position/SHA256SUMS)

독립 반복을 재채점하려면 저장소 루트에서 다음 명령을 실행한다. 새로 수집할 때는 위의 `drawer-gripper-position`으로 만든 원본 폴더를 사용한다.

```sh
packet=$(cd "$recipe" && pwd)
image=paper-revision-p0:7329c159
record=/packet/results/2026-11-26-drawer-gripper-position
docker run --rm --network none -v "$packet:/packet:ro" \
  --entrypoint /opt/resteer/.venv/bin/python "$image" \
  /packet/repeat_gripper_position.py verify "$record" "$record/independent_repeat.zip"

# 새 GPU 프로세스와 빈 컨테이너 캐시로 짝수 시드 64경로를 다시 수집할 때
docker run --rm --network none --hostname localhost --gpus device=0 --shm-size 2g \
  -e CUDA_VISIBLE_DEVICES=0 -e MUJOCO_EGL_DEVICE_ID=0 -e JAX_COMPILATION_CACHE_DIR=/tmp/gripper-repeat-jit \
  -e REVISION_IMAGE_ID="$(docker image inspect --format '{{.Id}}' "$image")" \
  -v paper-revision-p0-data:/data:ro -v "$packet:/packet:ro" -v "$report_dir:/trial" \
  --entrypoint /opt/resteer/third_party/openpi/.venv/bin/python "$image" \
  /packet/repeat_gripper_position.py collect /trial/new-study /trial/independent
```

<a id="drawer-bowl-position"></a>

## 두 배치에서 그릇의 시작 위치 교환

LIBERO-Goal 배치 2와 3의 복귀 자세를 각각 두 개씩 복원한다. 아래 서랍의 실제 폭은 각 자세의 완전 개방값(159.84–159.92 mm)이다. 그릇을 해당 배치의 원래 위치에 두거나 상대 배치에서 측정한 수평 좌표로 옮긴다. 같은 자세 안에서는 그릇 자유관절의 수평 위치 두 개를 제외한 전체 적분 상태가 일치해야 한다. 그릇 높이·방향, 접시, 그리퍼, 서랍 폭, 탁자 지지와 초기 충돌을 확인하고, 별도의 20제어 정지 검사에서 드리프트를 측정한다. [사전 설계](./drawer/drawer_bowl_position.json) · [출발 상태 검산](./drawer_bowl_position_starts.py)

각 배치·자세·그릇 위치에서 76 mm로 실제 열어 본 장면도 만들어 외부·손목 카메라의 기준 영상을 등록한다. 정책은 완전히 열린 아래 서랍에서 시작한다. 실제 폭을 계속 보여주거나, 정책 시작 후 0.5–1초 또는 0–1초에 두 카메라에 76 mm를 보여준다. 각 질의는 다섯 제어(0.25초)를 담당한다. 첫 과제 접촉 이후에는 실제 영상을 쓴다. 자세·시드·모델 실행을 맞춰 두 그릇 위치 각각에서 뒤 구간과 실제 폭 대조의 첫 접촉을 비교한 뒤, 두 위치의 변화 여부를 같은 쌍 안에서 대조한다. [실행·채점 코드](./drawer_bowl_position.py)

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
archive="$recipe/results/2026-11-26-drawer-bowl-position"
(cd "$archive" && sha256sum -c SHA256SUMS)
sh "$recipe/resume.sh" verify-drawer-bowl-position "$archive"
report_dir=$(mktemp -d)
sh "$recipe/resume.sh" replay-drawer-bowl-position "$archive" "$report_dir/replay.json"
# 체크포인트에서 정책을 새로 실행할 때
sh "$recipe/resume.sh" drawer-bowl-position "$report_dir/new-study"
```

독립 예비 검사와 본 수집에서 16개 시작 상태의 물리 해시와 기준 영상이 일치했다. 그릇을 원래 위치에 둔 완전 개방·76 mm 장면의 외부·손목 영상 16장도 이전 두 배치의 보관본과 일치했다. 완전 개방 상태에서 그릇 위치를 바꾸면 외부 영상은 548–549픽셀, 손목 영상은 2,471–2,738픽셀이 달라졌다(각 224×224). 모든 정지 검사에서 서랍과 물체의 최대 이동은 0 mm였다. [물리·카메라 검산](./results/2026-11-26-drawer-bowl-position/verification.json)

2026년 11월 26일 로컬 RTX 5090에서 `pi05_libero`로 384경로, 41,472회 정책 질의를 수집했다. 첫 네 질의의 1,536시점에서 물리 상태와 자기 폭 영상을 대조했다. 한 카메라에서 최대 한 픽셀이 달라 자기 영상을 다시 그린 시도는 25회였고, 반대 폭 영상은 배정한 768질의 전부에 전달됐다. 두 모델 실행의 192쌍은 첫 접촉과 15초·30초 점유가 모두 일치했다. 첫 20개 제어는 191쌍, 종단 물리 해시는 184쌍이 같았다. [서버 수신 기록·런타임·원본 제어](./results/2026-11-26-drawer-bowl-position/study.zip)

원래 그릇 위치에서 새로 수집한 192경로를 과거 경로와 대응시켰을 때 첫 20개 제어, 첫 접촉, 15초 점유는 각각 192/192쌍, 30초 점유는 191/192쌍이 같았다. 배치 2의 첫 1초 전체 교환 한 쌍은 과거에는 30초 미수납, 이번에는 아래 칸 수납이었다. 새 보관본의 모든 경로와 원래 위치의 과거 192경로에서 그리퍼와 닿은 물체의 지오메트리 ID 및 칸별 점유 기록을 독립적으로 읽어 집계를 확인했다. [배치별 대조 일치와 수납 집계](./results/2026-11-26-drawer-bowl-position/verification.json)

실제 폭 대조와 뒤 구간 교환의 첫 10개 제어(교환 전)는 127/128쌍에서 일치했다. 나머지 한 쌍은 배치 3에서 그릇을 옮긴 조건(`drawer-2-3-k0`, 두 번째 모델, 시드 2)이었다. 두 번째 질의에서 물리 해시가 같은데도 서버에 전달된 영상이 달랐고, 제어 성분의 최대 차이는 0.00302였다. 두 경로 모두 그릇을 먼저 접촉하고 아래 칸에 수납했다. 해당 자세·모델·시드 조합을 뺀 민감도 검사에서도 배치 3의 첫 접촉 변화는 두 그릇 위치 모두 0/31쌍이었다. [경로와 서버 수신 원본](./results/2026-11-26-drawer-bowl-position/study.zip)

수집 폴더와 압축 보관본에서 저장 명령을 각각 재생했다. 두 재생 모두 384경로의 후속 207,360개 제어에서 접촉·수납 기록과 종단 물리 해시가 수집값과 일치했다. 영상을 다시 그리면 41,472개 질의 중 각각 26건과 21건에서 픽셀 차이가 있었고, 첫 네 질의에 속한 경우는 두 재생에서 각각 5건이었다. 배포한 그림은 압축본의 `figure/plot_drawer_bowl_position.py`로 다시 생성해 PNG 해시가 일치하는지 확인했다. [두 재생의 경로별 기록](./results/2026-11-26-drawer-bowl-position/physical_replay.json) · [그림 생성기](./plot_drawer_bowl_position.py) · [체크섬](./results/2026-11-26-drawer-bowl-position/SHA256SUMS)

<a id="drawer-view-window-layout3"></a>

## 배치 3에서 같은 앞·뒤 영상 교환 재현

LIBERO-Goal 배치 3의 두 종단에서 각각 저장된 서랍 열기 160개 제어와 팔 복귀 60개 제어를 재생한다. 출발 종단과 복귀 종단의 물리 해시를 확인한 뒤, 자세마다 원래의 완전 개방 폭을 잰다. 그릇·접시의 원래 위치와 배치 2의 이동량을 순서대로 검사해 두 자세의 네 폭 조건 모두에서 탁자가 두 물체를 지지하고 초기 충돌이 없는 위치를 고른다. 모두 닫힌 장면을 기준으로 조건마다 슬라이드 위치 하나만 달라지는지, 두 카메라의 반대 폭 영상이 구별되는지, 별도 20개 제어 동안 서랍·물체가 안정적인지 검사한다. [원본 종단 추출](./verify_stove_fingers.py) · [설계](./drawer/drawer_view_window_layout3.json) · [물리 검사와 배치 간 집계](./drawer_view_window_layout3.py)

정책 입력, 시드, 시계와 접촉 이후의 교환 중단 규칙은 [배치 2](#drawer-view-window)와 같다. 네 조건에서 자기 폭, 앞 0.5초, 뒤 0.5초, 첫 1초 전체를 비교한다. 접촉 대상은 서랍 세 칸과 그릇이며, 동시 접촉은 대상 집합으로 기록한다. 최초 수납은 한 번이라도 그릇이 서랍 영역에 들어간 시점이다. 15초와 30초에는 그 시점의 실제 점유 칸을 다시 판정한다.

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
archive="$recipe/results/2026-11-26-drawer-view-window-layout3"
(cd "$archive" && sha256sum -c SHA256SUMS)
sh "$recipe/resume.sh" verify-drawer-view-window-layout3 "$archive"
report_dir=$(mktemp -d)
sh "$recipe/resume.sh" replay-drawer-view-window-layout3 "$archive" "$report_dir/replay.json"
# 새 정책 실행
sh "$recipe/resume.sh" drawer-view-window-layout3 "$report_dir/new-study"
```

물리 검사를 독립적으로 반복했을 때 출발 물리 해시는 같았지만, 가운데 완전 개방 장면의 손목 영상에서 초기 렌더 두 장이 한 픽셀 달랐다. 단일 영상을 기준으로 삼았던 첫 수집은 제외했다. 최종 수집에서는 제어를 진행하기 전에 출발마다 두 카메라를 아홉 번 읽고 과반수의 해시 쌍을 기준으로 등록했다. 첫 질의에서 현재 폭과 정책에 보낼 폭의 영상이 각각 대응하는 실제 영상과 픽셀 단위로 같아야 한다. 다르면 같은 물리 상태에서 다시 읽고 시도별 해시를 남긴다. [시작 영상 등록](./drawer_view_window_layout3.py) · [렌더링과 입력 대조](./drawer_view_render.py)

2026년 11월 26일 로컬 RTX 5090에서 `pi05_libero`로 512경로와 서버 수신 기록 55,296건을 수집했다. 최종 출발 검사에서는 닫힘 대조를 포함한 10개 상태의 영상 쌍 90개가 각 상태의 기준과 전부 일치했다. 여덟 정책 출발 상태를 별도 프로세스에서 복원해 실제 폭·반대 폭의 첫 입력도 확인했다. 2,048개 교환 검사 시점 중 28시점에서 자기 영상 간 차이로 재시도했고(거절한 렌더 98회, 카메라당 최대 2픽셀), 첫 질의에서는 기준 영상과 다시 맞춘 시도가 3회였다. 반대 폭은 배정한 1,024질의 전부에 전달됐다. [런타임·카메라·측정 원본](./results/2026-11-26-drawer-view-window-layout3/study.zip)

두 모델 실행에서 대응하는 256쌍 중 첫 접촉과 30초 도착지는 각각 255쌍, 15초 도착지는 256쌍, 첫 20개 제어는 254쌍, 종단 물리 해시는 235쌍이 일치했다. 첫 0.5초에 같은 폭을 배정한 조건끼리 대응시키면 실제 폭과 뒤 구간은 128/128쌍에서 첫 10개 제어가 같았고, 앞 구간과 1초 전체는 126/128쌍에서 같았다. 남은 두 쌍은 첫 5개 제어가 같았고 두 번째 질의에서 물리 해시가 같은 상태로 서로 다른 영상을 받았다. 두 번째 5개 제어의 성분별 최대 절댓값 차이는 각각 0.00391과 0.00247이었다. [조건·경로별 검산](./results/2026-11-26-drawer-view-window-layout3/verification.json)

수집 폴더와 압축 보관본에서 각각 512경로의 저장 명령을 Docker로 재생했다. 두 재생에서 후속 276,480개 제어의 접촉·수납 기록, 질의별 물리 상태와 512개 종단 해시가 수집 당시와 일치했다. 영상을 다시 그렸을 때 수집값과 다른 질의는 55,296건 중 각각 52건과 43건이었고, 이 중 첫 네 질의에 속한 경우는 각각 9건과 4건이었다. 두 배치의 압축 원본에서 접촉 대상·최초 수납 시점·15초와 30초 점유·전송 영상을 독립적으로 다시 집계했다. 보관한 그림 생성기로 같은 PNG 해시를 얻었다. [두 재생의 기록](./results/2026-11-26-drawer-view-window-layout3/physical_replay.json) · [그림 생성기](./plot_drawer_view_window_layout3.py) · [체크섬](./results/2026-11-26-drawer-view-window-layout3/SHA256SUMS)

<a id="drawer-view-window"></a>

## 0.5초 영상 교환을 앞·뒤 구간으로 옮기기

배치 2의 두 복귀 자세에서 가운데와 아래 서랍을 각각 76 mm 또는 약 160 mm 연다. 각 실제 폭에서 같은 자세·시드·모델 실행으로 네 경로를 짝짓는다. 정책 시작 후 0–0.5초 교환(첫 두 질의), 0.5–1초 교환(다음 두 질의), 자기 폭 재렌더링, 0–1초 전체 교환이다. 매 질의에서 외부·손목 영상을 현재 자세로 다시 그리며, 과제 접촉이 발생한 뒤의 다음 질의부터 실제 영상을 쓴다. 서버 수신 기록과 물리 상태 검사는 [교환 시간 실험](#drawer-view-duration)과 같다. [이번 배정·판정 기준](./drawer/drawer_view_window.json) · [실행·채점 코드](./drawer_view_duration.py)

앞·뒤 비교는 양쪽 모두 배정된 전체 쌍을 사용한다. 자기 폭과 1초 전체 교환의 첫 접촉이 다른 쌍에 한해, 앞·뒤 각각에 대해 자기 폭과 일치, 전체 교환과 일치, 두 대조 모두와 다름을 센다. 동시 접촉은 같은 대상 집합이어야 일치한다. 첫 접촉·최초 수납은 정책 시작부터, 15초·30초 도착지는 3초 자세 복귀를 포함해 잰다.

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
archive="$recipe/results/2026-11-26-drawer-view-window"
(cd "$archive" && sha256sum -c SHA256SUMS)
sh "$recipe/resume.sh" verify-drawer-view-window "$archive"
report_dir=$(mktemp -d)
sh "$recipe/resume.sh" replay-drawer-view-window "$archive" "$report_dir/replay.json"
# 체크포인트에서 정책을 다시 실행할 때
sh "$recipe/resume.sh" drawer-view-window "$report_dir/new-study"
```

2026년 11월 26일 로컬 RTX 5090에서 체크포인트 `pi05_libero`로 512경로, 55,296회 정책 질의를 수집했다. 각 경로의 첫 네 질의인 2,048시점에서 두 자기 영상과 원래 물리 해시를 대조했다. 세 시점에서 카메라당 한 픽셀 차이로 한 번씩 다시 그렸으며, 일치한 입력으로 추론했다. 반대 폭은 예정한 1,024질의 전부에 전달됐고 접촉에 의한 조기 교환 종료는 0회였다. [수신 기록·환경·원자료](./results/2026-11-26-drawer-view-window/study.zip)

같은 자세·시드·조건을 맞춘 두 모델 실행에서 첫 접촉 결과는 256/256쌍, 첫 20개 제어·15초 수납·30초 수납은 각각 255/256쌍, 종단 물리 상태는 238/256쌍이 일치했다. 이번 자기 폭 및 전체 교환 대조군을 직전 실험과 맞췄을 때 첫 접촉은 각각 128/128쌍이 같았고, 30초 수납은 각각 128/128쌍과 126/128쌍이 같았다. 앞·뒤 조건의 첫 20개 명령은 다섯 개씩 묶어 비교했으며 그림에서 같은 서랍의 두 실제 폭은 묶음별 중앙값이 겹친다. [조건별 검산](./results/2026-11-26-drawer-view-window/verification.json) · [그림 생성기](./plot_drawer_view_window.py)

수집 폴더와 압축 원본에서 각각 512경로의 저장 명령을 새 Docker 컨테이너로 재생했다. 재생마다 276,480개 후속 제어의 접촉·수납 기록, 질의별 물리 상태와 경로별 종단 상태가 수집값과 같았다. 다시 그린 영상은 55,296개 질의 시점 중 첫 재생 26시점, 두 번째 재생 47시점에서 수집 기록과 차이가 있었다. 그중 첫 네 질의에 속한 것은 각각 1시점과 2시점으로, 모두 실제 가운데 76 mm의 뒤 구간 교환이 시작되는 0.5초였다. 정책이 수집 당시에 받은 두 영상은 서버 수신 해시로 검산했다. 별도로 압축 원본에서 모든 배정·접촉·수납 집계를 다시 계산했고, 보관한 그림 생성기로 같은 PNG 체크섬을 얻었다. [두 재생의 기록](./results/2026-11-26-drawer-view-window/physical_replay.json) · [파일 체크섬](./results/2026-11-26-drawer-view-window/SHA256SUMS)

<a id="drawer-view-duration"></a>

## 반대 폭의 영상을 첫 0.25초 또는 1초 동안 보여주기

같은 자세·시드·모델 실행·실제 폭에서 자기 폭, 1질의 교환, 4질의 교환을 짝짓는다. 외부·손목 카메라를 함께 다룬다. 매 질의에서 현재 MuJoCo 데이터를 복사하고, 반대 폭을 그릴 때는 별도 복사본에서 대상 서랍의 슬라이드 위치를 바꿔 운동학을 계산한다. 해당 서랍의 월드 좌표만 렌더링용 데이터에 반영해 팔·그릇·접시·카메라가 그 순간의 자세를 유지하게 한다. 재렌더링한 자기 영상과 실제 입력의 픽셀 배열, 렌더링 전후 원래 장면의 물리 해시를 비교한다. 첫 질의에서는 반대 폭 영상도 [직전 교환 실험](#drawer-first-camera)의 원본과 대조한다. [사전 설계](./drawer/drawer_view_duration.json) · [렌더링 코드](./drawer_view_render.py)

예비 실행에서 같은 자세의 손목 영상에 한 픽셀 차이가 관측됐다. 자기 영상이 실제 입력과 다르면 물리를 멈춘 채 복제 영상을 최대 네 번 비교한다. 필요하면 같은 물리 해시와 로봇 상태에서 실제 영상을 최대 두 번 다시 읽는다. 어긋난 시도는 카메라별 픽셀 수와 해시를 기록하고, 두 카메라가 모두 정확히 일치해야 정책에 질의한다. [렌더링 판정 기준](./drawer/drawer_view_duration.json)

과제 접촉은 그리퍼가 위·가운데·아래 칸 또는 그릇에 닿은 첫 제어로 판정한다. 교환 시간이 끝나거나 그 접촉이 발생한 뒤의 다음 질의에서는 해당 경로의 실제 영상을 공급한다. 서버 수신 기록에서 두 영상, 로봇 상태, 지시, 난수, 반환 명령을 검산한다. 첫 접촉과 첫 수납 시점은 정책 시작부터 20 Hz 제어 단위로 기록한다. 15초·30초의 도착지 판정에는 시작 전 3초의 자세 복귀가 포함된다. [실행·채점 코드](./drawer_view_duration.py)

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
archive="$recipe/results/2026-11-26-drawer-view-duration"
(cd "$archive" && sha256sum -c SHA256SUMS)
sh "$recipe/resume.sh" verify-drawer-view-duration "$archive"
report_dir=$(mktemp -d)
sh "$recipe/resume.sh" replay-drawer-view-duration "$archive" "$report_dir/replay.json"
# 체크포인트에서 정책을 다시 실행할 때
sh "$recipe/resume.sh" drawer-view-duration "$report_dir/new-study"
```

2026년 11월 26일 로컬 RTX 5090에서 배치 2, 체크포인트 `pi05_libero`, 두 복귀 자세와 여덟 시드로 384경로를 수집했다. 총 41,472회 질의 중 첫 네 질의 1,536회에서 두 자기 영상이 실제 입력과 같았고, 640회는 반대 폭의 두 영상을 공급했다. 여섯 번의 재렌더링 불일치는 세 질의에서 발생했고 카메라당 최대 한 픽셀이었다. 한 질의에서 실제 영상을 한 번 다시 읽었다. 1,536회 모두 렌더링 전후 원래 장면의 물리 해시가 유지됐고, 접촉에 의한 조기 교환 중단은 0회였다. [실행별 검산](./results/2026-11-26-drawer-view-duration/verification.json) · [원자료·수신 기록·환경](./results/2026-11-26-drawer-view-duration/study.zip)

각 경로는 3초의 자세 복귀 뒤 27초간 540개 정책 제어를 실행했다. 두 모델 실행의 192쌍에서 첫 20개 제어·첫 접촉 대상·15초 수납은 192쌍, 30초 수납은 191쌍, 종단 물리 상태는 176쌍이 같았다. 0.25초 조건을 직전 실험의 두 카메라 교환과 맞춘 128쌍에서는 첫 접촉과 30초 수납이 모두 일치했다. [직전 실험](#drawer-first-camera) · [결과 그림 생성기](./plot_drawer_view_duration.py)

수집 폴더와 압축 원본에서 각각 새 Docker 컨테이너로 384경로 전체를 물리 재생했다. 두 재생 모두 207,360개 후속 제어의 접촉·수납 기록, 각 질의의 물리 상태, 모든 경로의 종단 상태가 수집값과 일치했다. 카메라 재렌더링은 41,472개 질의 시점 중 두 재생에서 각각 22시점이 수집값과 달랐다. 이 차이는 모두 각 경로의 첫 네 질의 이후에 발생했다. 그림도 보관한 소스에서 다시 생성해 PNG 체크섬을 대조했다. [두 재생의 기록](./results/2026-11-26-drawer-view-duration/physical_replay.json) · [파일 체크섬](./results/2026-11-26-drawer-view-duration/SHA256SUMS)

<a id="drawer-first-camera"></a>

## 실제 서랍 폭을 고정하고 첫 카메라 입력만 교환하기

배치 2의 가운데·아래 칸 각각에 76 mm와 약 160 mm를 적용한다. 직전 폭 실험의 두 복귀 자세에서 여덟 출발 상태와 카메라 영상 16장을 가져온다. 각 경로를 재구성할 때 출발 물리 상태, 그리퍼와 물체 자세, 실제 렌더링한 첫 영상 해시를 원본과 대조한다. 자기 영상 대조에서도 두 PNG를 다시 읽어 정책에 보낸다. 처치에서는 같은 자세·같은 칸에서 폭만 다른 장면의 외부 영상, 손목 영상 또는 두 영상을 첫 질의에만 넣는다. 5제어(0.25초) 뒤부터는 각 경로가 도달한 상태의 실제 두 영상을 사용한다. [사전 설계](./drawer/drawer_first_camera.json) · [실행과 채점 코드](./drawer_first_camera.py)

각 대조쌍의 시작 물리 상태를 동일하게 두고, 첫 명령부터는 서랍과 그릇을 정상 동역학으로 움직인다. 서버가 받은 영상·로봇 상태·지시·난수와 반환한 명령을 매 질의마다 대조한다. 첫 접촉은 그리퍼가 서랍의 움직이는 형상이나 그릇에 처음 닿은 제어 시점으로 센다. 수납은 공식 과제 영역 안에 그릇이 있는지 15초와 30초에 판정한다. 두 시점 모두 3초의 자세 복귀를 포함한다. 각 시행에 108회 정책 질의와 540개 후속 제어가 있다. 두 복귀 자세에 같은 여덟 난수 시드를 적용하고, 두 번째 모델 실행에서는 조건 순서를 뒤집는다.

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
archive="$recipe/results/2026-11-25-drawer-first-camera"
(cd "$archive" && sha256sum -c SHA256SUMS)
sh "$recipe/resume.sh" verify-drawer-first-camera "$archive"
report_dir=$(mktemp -d)
sh "$recipe/resume.sh" replay-drawer-first-camera "$archive" "$report_dir/physical.json"
# 같은 정책으로 다시 수집할 때
sh "$recipe/resume.sh" drawer-first-camera "$report_dir/new-study"
```

저장 자료를 재채점할 때는 현재 실험과 [직전 개방 폭 실험](#drawer-width)의 측정 원본을 함께 둔다. 새로 수집할 때는 아래 환경 설치 절차의 체크포인트와 로컬 NVIDIA GPU를 사용한다. 기록한 집계를 그리는 코드는 [결과 그림 생성기](./plot_drawer_first_camera.py)에 있다.

11월 25일 로컬 RTX 5090에서 512경로를 수집했다. 동일한 시작 조건을 두 모델 실행 사이에 맞춘 256쌍 전부에서 첫 다섯 제어·첫 접촉 대상·30초 도착지가 같았다. 15초 수납은 255/256쌍, 540개 제어 전체와 종단 물리 상태는 241/256쌍이 일치했다. 직전 폭 실험과 이번 자기 영상 대조군을 맞춘 128쌍은 출발 물리 상태·두 첫 영상·로봇 상태가 같았다. 두 실험 사이 첫 명령의 최대 성분 차이는 쌍별 0.00040–0.00494였고, 첫 접촉과 30초 도착지는 128/128쌍, 15초 수납은 124/128쌍이 일치했다. [측정 원본](./results/2026-11-25-drawer-first-camera/study.zip) · [조건별 검산](./results/2026-11-25-drawer-first-camera/verification.json)

수집 폴더와 압축 원본에서 각각 새 Docker 컨테이너로 512경로를 전부 물리 재생했다. 11월 26일 두 번째 검산을 마쳤다. 재생마다 276,480개 후속 제어의 접촉·수납 기록, 질의 시점의 물리 상태, 종단 상태가 수집값과 일치했다. 재렌더링한 영상은 관측 55,296시점 중 각각 28개와 27개에서 수집값과 달랐고, 두 재생 모두 첫 영상은 512/512회 일치했다. `physical_replay.json`의 `archive_repeat`에 두 번째 재생의 영상 차이와 결과 해시를 보존했다. [두 재생의 기록](./results/2026-11-25-drawer-first-camera/physical_replay.json) · [파일 체크섬](./results/2026-11-25-drawer-first-camera/SHA256SUMS)

<a id="drawer-width"></a>

## 같은 물체 위치에서 개방 폭만 바꾸기

배치 2에서 이전 연구의 충돌 없는 그릇·접시 좌표를 그대로 쓴다. 모두 닫힘과 가운데·아래 각각 76 mm 및 원래의 완전 개방 폭을 만들어 다섯 조건을 비교한다. 각 복귀 자세에서 모두 닫힘과 두 완전 개방 상태의 물리 해시를 직전 원본과 대조한다. 76 mm에서는 닫힌 상태의 전체 적분 상태에서 해당 슬라이드 위치 하나만 달라야 한다. 정책 실행 전 물체의 탁자 지지, 충돌, 1초 정지 시 이동을 검사한다. [사전 설계](./drawer/drawer_width.json) · [물리 개입](./drawer_width_sim.py) · [채점](./drawer_width.py)

같은 두 자세와 여덟 시드를 짝짓고, 다섯 조건을 순환한 뒤 모델을 새로 불러와 역순으로 반복한다. 15초와 30초에는 3초의 자세 복귀가 포함된다. 각 경로에서 정책이 실행한 540개 제어를 물리 재생한다. 당긴 장면의 명령은 같은 칸의 다른 폭에서, 닫힌 장면의 명령은 네 개의 당긴 장면 모두에서 재생한다.

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
archive="$recipe/results/2026-11-25-drawer-width"
(cd "$archive" && sha256sum -c SHA256SUMS)
sh "$recipe/resume.sh" verify-drawer-width "$archive"
report_dir=$(mktemp -d)
sh "$recipe/resume.sh" replay-drawer-width "$archive" "$report_dir/physical.json"
# 같은 정책으로 다섯 조건을 새로 수집할 때
sh "$recipe/resume.sh" drawer-width "$report_dir/new-study"
```

원본 수집 폴더와 압축본을 각각 새 컨테이너에서 재생했다. 재생 한 번에 원래 경로 160개와 다른 폭·장면에 적용한 경로 256개를 검증했다. 교차 경로에서는 총 138,240개 제어를 적용했다. 두 재생의 접촉·수납 추적, 제어별 물리 측정 해시와 종단 물리 상태가 일치했다. 원래 경로의 카메라 관측 17,280시점 중 수집 당시와 다시 렌더링한 영상이 다른 시점은 각각 8개와 13개였다. 원본 수집 코드와 해시는 압축본의 `sources/`와 `runtime.json`에 있다. [두 독립 재생 대조](./results/2026-11-25-drawer-width/physical_replay.json) · [파일 해시](./results/2026-11-25-drawer-width/SHA256SUMS)

새 컴퓨터에서는 아래 설치·자산 절차로 로컬 Docker 이미지와 체크포인트를 준비한다. 보존한 원본을 재채점하거나 물리만 재생하는 단계에는 체크포인트가 필요하지 않다.

<a id="drawer-location"></a>

## 위 칸 지시를 유지하고 가운데·아래 서랍의 개방 위치 바꾸기

공식 위 칸 수납 과제에 공개 가운데 서랍 초기 배치 2를 적용한다. 서로 다른 두 서랍 열기 종단을 재생하고 60제어(3초) 동안 팔을 복귀시킨다. 이전 실험의 모두 닫힘·가운데 열림 상태 해시 네 개를 먼저 확인한다. 각 비교에서는 위 칸·로봇·물체·제어기·난수열을 맞추고, 가운데 또는 아래 슬라이드 하나에 같은 수평 변위를 준다. [공식 수납 조건](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/8f1084e3132a39270c3a13ebe37270a43ece2a01/libero/libero/bddl_files/libero_goal/open_the_top_drawer_and_put_the_bowl_inside.bddl) · [설계와 변경 시점](./drawer/drawer_location.json) · [종단 복원 명령과 해시](./drawer/middle_aperture_layout2_donors.json)

원래 물체 위치에서 아래 칸을 0–159 mm까지 1 mm씩 당겨 접촉을 검사하고, 두 종단의 원래 개방 폭인 159.84·159.92 mm도 검사했다. 79 mm에서 처음 장애물에 닿았고, 141–159 mm의 공식 열림 범위 19개는 모두 접촉했다. **첫 비교**는 원래 물체 위치에서 2 mm의 여유를 남긴 76 mm다. **둘째 비교**는 원래 개방 폭을 유지한다. 정책을 실행하기 전에 물체를 수평으로 같은 거리·방향만큼 옮기는 후보 240개를 검사했다. 두 물체를 함께 옮겨 통과한 후보가 없어 각각의 변위를 골랐다. 세계 좌표에서 그릇은 x축으로 −45 mm, 접시는 x·y축으로 각각 +84.85 mm(거리 120 mm) 이동했다. 세 조건에 동일하게 적용하고 탁자 지지, 주변 물체·그리퍼와의 접촉, 1초 정지 시 변화를 검사했다. [기하 검사 코드](./drawer_location_clearance.py) · [서랍 개입과 물리 재생](./drawer_location_sim.py)

각 배치의 세 조건에 두 출발 상태와 같은 여덟 시드를 적용한다. 여섯 조건의 실행 순서를 바꿔 가며 비교하고 가중치를 다시 불러온 뒤 역순으로 반복한다. 총 192경로의 정책 입력은 두 카메라 영상, 로봇 상태와 위 칸 수납 지시다. 20 Hz에서 매 5제어마다 정책을 다시 질의하고, 8·15·30초는 3초 자세 복귀를 포함해 센다. 같은 출발 상태·시드에서 가운데 칸을 당겼을 때는 가운데에, 아래 칸을 당겼을 때는 아래에 그릇이 들어간 경우를 한 쌍의 목적지 전환으로 센다. 조건별 명령 540개를 두 다른 서랍 상태에도 적용한 뒤 첫 외부 접촉, 공식 수납, 실제 서랍과의 접촉 및 마지막 1초 그리퍼 해제를 대조한다. [채점과 짝별 비교](./drawer_location.py)

### 새로 받은 저장소에서 결과 검산

저장소 루트에서 실행한다. 로컬 Linux x86-64 Docker와 NVIDIA 드라이버를 사용했다. 실제 수집 장치는 RTX 5090이며 MuJoCo 3.2.3과 robosuite 1.4.1을 사용했다. 처음 사용하는 컴퓨터에서는 `build`로 고정한 ReSteer와 openpi의 이미지를 만든다. 저장 자료 재채점은 가중치를 다운로드하지 않고 실행할 수 있다. 이미지에 포함된 10월 환경 계획은 최초 빌드 전 기록이며, 아래 명령과 11월 실행 결과에서 실제 검증 상태를 확인할 수 있다. [Dockerfile](./Dockerfile) · [정책 파일 목록](./ARTIFACTS.json)

```sh
recipe='work/research_topics/instruction_revision/재현 방법'
archive="$recipe/results/2026-11-25-drawer-location"
sh "$recipe/resume.sh" check
sh "$recipe/resume.sh" gpu
# 처음 사용하는 컴퓨터에서
sh "$recipe/resume.sh" build

(cd "$archive" && sha256sum -c SHA256SUMS)
sh "$recipe/resume.sh" verify-drawer-location "$archive"
sh "$recipe/resume.sh" verify-middle-aperture "$recipe/results/2026-11-25-middle-aperture-layout2"
sh "$recipe/resume.sh" verify-stove-layouts "$recipe/results/2026-11-25-stove-layouts"
```

그림은 보존한 세 파일 `study.zip`, `verification.json`, `physical_replay.json`에서 생성한다. 그림을 검산한 Docker 환경의 버전은 Matplotlib 3.10.9, NumPy 1.26.4, Pillow 10.4.0이다. [그림 생성 코드](./plot_drawer_location.py)

GPU로 물리를 다시 계산하려면 새 폴더에 보고서를 쓴다. 첫 명령은 원래·교차 경로 576개를, 둘째는 직전 실험의 닫힌 조건 명령을 재생한다.

```sh
report_dir=$(mktemp -d)
sh "$recipe/resume.sh" replay-drawer-location "$archive" "$report_dir/physical.json"
sh "$recipe/resume.sh" replay-prior-closed "$archive" "$report_dir/prior.json"
cmp "$archive/prior_closed.json" "$report_dir/prior.json"
```

정책으로 같은 실험을 새로 수집할 때는 `assets`로 17개 파일의 버전과 무결성을 확인한다. 체크포인트와 토크나이저는 Docker 데이터 볼륨에 저장한다.

```sh
sh "$recipe/resume.sh" assets
work_dir=$(mktemp -d)
sh "$recipe/resume.sh" drawer-location "$work_dir/new-study"
sh "$recipe/resume.sh" verify-drawer-location "$work_dir/new-study"
```

원본 수집 폴더와 이를 압축한 파일에서 각각 새 컨테이너로 192개 원래 경로와 384개 교차 경로를 재생했다. 교차 경로당 정책 명령 540개, 재생 한 번당 교차 제어 207,360개다. 두 재생의 제어별 물리 측정, 접촉·수납 점수와 종단 상태가 일치했다. 원래 경로의 정책 관측 시점 20,736개 중 다시 렌더링한 카메라 영상이 수집 당시와 달랐던 시점은 첫 재생에서 3개, 둘째에서 6개였다. 수집 당시 외부·손목 카메라 입력 해시와 정책 응답은 원본에 보관했다. 저장소 정리 뒤 576개 경로를 다시 재생했을 때도 물리값과 접촉·수납 판정이 일치했다. 이때 카메라 영상은 수집 당시와 3/20,736시점에서 달랐다. 직전 실험의 성공 명령으로 만든 추가 재생 보고서는 보존본과 바이트 단위로 일치했다. [물리 재생과 영상 차이](./results/2026-11-25-drawer-location/physical_replay.json) · [파일 해시](./results/2026-11-25-drawer-location/SHA256SUMS)

이번 두 번의 모델 실행은 대응하는 96쌍 전부에서 540개 제어와 종단 물리 상태가 일치했다. 직전 배치 2 실험과는 원래 위치·모두 닫힘의 32쌍 모두에서 출발 물리 상태, 첫 두 카메라 영상과 로봇 상태가 같았지만 첫 제어에 수치 차이가 있었다. 쌍별 첫 제어 성분의 최대 절댓값 차이는 0.00040–0.00329였다. 두 실험 모두 닫힌 조건의 위 칸 수납은 32/32회였다. [측정 원본](./results/2026-11-25-drawer-location/study.zip) · [직전 측정 원본](./results/2026-11-25-middle-aperture-layout2/study.zip)

그래서 이번 실행 뒤에 직전 실험에서 성공한 명령 32개도 따로 검사했다. 같은 출발 상태에서 540개 제어가 전부 같은 명령열을 묶어 한 번씩 재생하고, 점수는 원래의 32회에 대응시켰다. 새 실험의 두 물체 배치에서 각각 모두 닫힘과 아래 칸만 당긴 상태에 적용했다. 원래 물체 위치에서 모두 닫혀 있을 때는 직전 실험의 종단 물리 상태와 8·15·30초 점수까지 일치해야 한다. [이전 명령 재생 코드](./replay_prior_closed.py) · [보존한 재생 결과](./results/2026-11-25-drawer-location/prior_closed.json)
