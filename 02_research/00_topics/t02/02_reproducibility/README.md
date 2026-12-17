# Docker 실행 계약과 기본 능력·압축 탐색 검산

**2026-12-02: 최초 기본 능력 검사 후, 진입 기준을 재검토해 v2 수치 오차 탐색을 실행했다.** 최초 30개 시드의 SFT 1/30·RL 18/30과 당시 24/30 미통과 기록은 보존한다. v2의 별도 20개 시드에서는 BF16 15/20, text RTN8 14/20, text RTN4 8/20이었다. [설계 변경·질문·해석](../01_contents/README.md#exploration-v2) · [다음 작업](../../../TODO.md)

## 보존한 증거

| 자료 | 역할 |
|---|---|
| [verification.json](./results/2026-12-02-bootstrap/verification.json) | 분리한 시드, 체크포인트 연결, 두 평가의 분모·성공·초기 상태, 물리 재생 검산 |
| [physical_replay.json](./results/2026-12-02-bootstrap/physical_replay.json) | 60/60 결과와 390개 입력 영상 일치, 관절·냄비 자세의 재생 오차 0 |
| [runtime.json](./results/2026-12-02-bootstrap/runtime.json) | 실제 이미지 ID·GPU/CUDA·패키지·의존 소스 버전 |
| [evidence.tar.xz](./results/2026-12-02-bootstrap/evidence.tar.xz) · [SHA256SUMS](./results/2026-12-02-bootstrap/SHA256SUMS) | 평가별 원자료·고정 실행 코드·입력 파일 해시·실패한 준비 시도. 모델 가중치·전체 자산은 포함하지 않음 |
| [초기 입력](./results/2026-12-02-bootstrap/initial.png) · [RL 시험 시드 완료](./results/2026-12-02-bootstrap/final_rl.png) | 모델에 제공한 224×224 영상의 육안 확인용. 통계 표본을 추가하지 않음 |
| [이전 실행 기반 재심사](./results/2026-12-02-execution-review/execution_review.json) · [점검 코드](./review_execution.py) | 당시 설정 대조·저자 보고값·보류 판단의 이력. 그 재심사 단계의 추가 정책 실행은 0회 |
| [v2 탐색 검산](./results/2026-12-02-exploration-v2/analysis.json) · [원자료](./results/2026-12-02-exploration-v2/evidence.tar.xz) · [해시](./results/2026-12-02-exploration-v2/SHA256SUMS) | 20개 초기 조건의 세 변형, 전체 분모·손실·회복·불확실성·가중치 변경 범위·명령 재생 |

정책 평가는 SFT 165.58초, RL 139.75초, 저장 명령 재생은 196.36초였다. 프로세스 벽시계 시간이며 GPU 활성 시간·실시간 배포 지연·효율 비교가 아니다. 별도 시험 시드의 CPU/GPU 실행과 MPLib expert 검사는 주 평가의 분모에서 제외했다. OIDN 2.0.1로 실행한 이전 CPU 시험과 로더의 초기 두 오류는 archive의 `results/legacy_oidn_2_0_1`에 보존했다.

## 고정 입력과 환경

정확한 URL·revision·해시는 [pins.json](./pins.json)과 archive의 `manifests/`가 기준이다.

| 대상 | 고정 판본 |
|---|---|
| [RLinf](https://github.com/RLinf/RLinf/tree/28dea4ba95a40111eb9e2c227d86fb63d329d083) | `28dea4ba95a40111eb9e2c227d86fb63d329d083` |
| [RoboTwin RLinf_support](https://github.com/RoboTwin-Platform/RoboTwin/tree/dca9ec682688821c42944eacd7f5dd9bfb15396f) | `dca9ec682688821c42944eacd7f5dd9bfb15396f` |
| [lift_pot SFT](https://huggingface.co/RLinf/RLinf-OpenVLAOFT-RoboTwin-SFT-lift_pot/tree/505aa33aab2c1d1b581116730b5dae50038b25cc) | `505aa33aab2c1d1b581116730b5dae50038b25cc` |
| [lift_pot RL](https://huggingface.co/RLinf/RLinf-OpenVLAOFT-RoboTwin-RL-lift_pot/tree/a25b1a5ff648110df4601640ec15245a45d58281) | `a25b1a5ff648110df4601640ec15245a45d58281`; SFT 미달 후 추가한 같은 계열 기준 정책 |
| [RoboTwin2.0 자산](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/3dc3b798668feb99ac61cc9086d84cbcc3d79186) | `3dc3b798668feb99ac61cc9086d84cbcc3d79186`; embodiments·objects·background texture 세 archive의 SHA256 검증 |

로컬 endpoint는 `unix:///var/run/docker.sock`, daemon은 `hlab`, x86_64, 24 CPU, 호스트 RAM 67,038,052,352바이트다. GPU는 RTX 5090 32GB, driver 580.178.04, CUDA 12.8, compute capability 12.0이다. 평가 컨테이너는 CPU 4개·RAM 30GiB로 제한했다. 사용자가 중지를 승인한 기존 PSI 컨테이너를 종료한 후 GPU 정책 평가를 진행했다.

[Dockerfile](./Dockerfile)은 이미 있던 **공식 RLinf 이미지의 digest**를 읽기 전용 기반으로 사용하며 다른 프로젝트 환경을 수정하지 않는다. 새 이미지 이름은 `paper-bimanual-compression-p0:20261202`, 데이터 volume은 `paper-bimanual-compression-data`다. 호스트에 실험 의존성이나 가상환경을 설치하지 않았다. PyTorch 2.11.0+cu128, SAPIEN 3.0.1, MPLib 0.2.1, TensorFlow 2.15.0을 사용한다. OFT와 transformers의 수정 fork commit은 runtime 자료에 기록했다.

두 의존성 문제를 Docker 안에서 고쳤다. TensorFlow의 요구 범위에 맞춰 protobuf를 4.25.8로 고정했고, SAPIEN의 OIDN 2.0.1을 **Blackwell 지원이 추가된 2.3.3**으로 교체했다. [공식 OIDN 릴리스](https://github.com/RenderKit/oidn/releases/tag/v2.3.3). 라이브러리 파일의 실제 로딩과 렌더링 오류 소멸을 확인했다. SAPIEN의 Vulkan ICD fallback과 사용하지 않는 Curobo의 선택적 import 경고는 남아 있다. 실제 제어기는 MPLib이며, 주 평가의 TOPP 예외는 0건이다. headless 렌더링은 Vulkan 경로로 확인했으며 별도 EGL 컨텍스트 검증을 주장하지 않는다.

## 최초 행동·관측·평가 계약

- **정책:** 기존 BF16 가중치, `implement_version=official`, `ROBOT_PLATFORM=ALOHA`, 14차원, H=25, E=25, argmax. 학습·LoRA 추가·PTQ는 하지 않았다. SFT는 projector가 별도 파일이고 RL은 본체에도 포함돼 있어, index의 전체 키와 별도 projector strict load를 검사한다. 두 곳에 함께 있는 RL projector 값도 대조한다.
- **출력 head:** 256-class 행동 logits를 bin 중심 255개로 매핑하는 원래 경로다. 연속 L1 head가 아니다. 설치된 fork의 `LlamaSdpaAttention`을 확인한다. 해당 fork의 eager 경로는 causal이므로 동등하다고 가정하지 않는다.
- **정규화:** `lift_pot_1k`의 **min/max bounds**. 기본 LIBERO 설정의 7차원·8스텝·q01/q99를 사용하면 안 된다. 좌팔 관절 6개(rad), 좌 gripper, 우팔 관절 6개(rad), 우 gripper 순서의 절대 목표값이며 gripper는 0~1이다.
- **관측:** head RGB를 원래 crop과 processor로 처리한다. wrist 입력은 없다. `states`의 팔 값은 센서 관절각이 아니라 **drive target**이다. 원자료는 측정 팔 관절·실제 gripper·세계 좌표 TCP도 별도 기록한다. Piper URDF 해시는 각 episode에 있다.
- **제어:** `gen_sparse_reward_data`가 좌우 TOPP를 따로 계산한다. 요청 간격은 1/250초이고 각 팔 궤적을 최대 500점으로 줄인 뒤 정규화된 진행률로 함께 실행한다. 최대 200개 목표점, 즉 8개 청크다. 목표점 수가 고정 물리 시간을 뜻하지 않아 실제 physics step 수도 저장했다. 추론 중 시뮬레이터는 진행하지 않는다.
- **초기화:** [protocol.json](./protocol.json)의 smoke 1개, 보정 10개, 능력 검사 30개, 압축 비교 20개는 서로 겹치지 않는다. 공식 train/eval 전문가 성공 목록에서 실행 전에 고른 값이다. 자동 seed 증가를 거부하며 실패는 기록한다. 보정·압축 비교 시드는 미사용이다.
- **성공:** 냄비 세계 z>0.82m, 양손 TCP가 대응 접촉점에서 각각 0.03m 미만, upright 내적>0.8이라는 native 조건이다. 순간 성공이며 지속 운반 보장이 아니다. 평가한 30개는 모두 model 0으로, 물체 종류 일반화는 미검증이다.

## 재현 명령

저장소 루트에서 실행한다. 아래 변수는 이 작업 전용이다. 원자료만 검산하려면 source 준비와 archive 복원만 필요하며 모델·전체 자산을 다시 받을 필요는 없다.

데이터 volume `paper-bimanual-compression-data`(62 GB)는 2026-12-17 사용자 결정으로 지웠다(토픽 park). 지우기 전에 volume의 `results/`·`manifests/`가 위 두 `evidence.tar.xz`를 푼 내용과 파일 단위로 같음을 확인했다(`diff -rq`). 나머지는 `pins.json`의 고정 판본에서 받은 source·모델·자산(`sources/`·`downloads/`·`model/`·`model-rl/`), 두 압축본의 사본, 실행 중 임시 파일(`runtime/seed.json`)이었다. 아래 명령은 volume을 처음부터 다시 만든다.

```sh
BC_RECIPE="$(pwd)/02_research/00_topics/t02/02_reproducibility"
BC_IMAGE=paper-bimanual-compression-p0:20261202
docker build --pull=false -t "$BC_IMAGE" "$BC_RECIPE"
docker volume create --label org.paperreview.topic=bimanual_compression paper-bimanual-compression-data
docker run --rm --cpus 2 --memory 4g --mount type=volume,src=paper-bimanual-compression-data,dst=/data --mount "type=bind,src=$BC_RECIPE,dst=/recipe,readonly" "$BC_IMAGE" python /recipe/prepare.py sources
```

완전한 정책 평가에는 같은 방식으로 `prepare.py model`, `prepare.py model --checkpoint rl`, `prepare.py assets`를 실행한다. 다음 명령은 실행한 RL 기준 평가다. SFT는 `--checkpoint sft`를 사용한다. 기존 결과가 있으면 덮어쓰지 않고 중단한다. 과거 실행과 정확히 같은 코드는 archive의 평가별 `recipe/`와 해시로 확인한다.

```sh
docker run --rm --gpus all --network none --cpus 4 --memory 30g --memory-swap 30g --mount type=volume,src=paper-bimanual-compression-data,dst=/data --mount "type=bind,src=$BC_RECIPE,dst=/recipe,readonly" "$BC_IMAGE" timeout 28800 python /recipe/evaluate.py --stage fp_gate --checkpoint rl
```

archive를 빈 재현 volume에 복원하고 검산하는 명령이다. 전체 물리 재생에는 준비한 자산과 GPU가 필요하다. `replay.py`는 모델 가중치 없이 저장 명령만 실행한다.

```sh
docker run --rm --network none --mount type=volume,src=paper-bimanual-compression-data,dst=/data --mount "type=bind,src=$BC_RECIPE,dst=/recipe,readonly" "$BC_IMAGE" tar -xJf /recipe/results/2026-12-02-bootstrap/evidence.tar.xz -C /data
docker run --rm --network none --cpus 2 --memory 4g --mount type=volume,src=paper-bimanual-compression-data,dst=/data --mount "type=bind,src=$BC_RECIPE,dst=/recipe,readonly" "$BC_IMAGE" python /recipe/verify.py
docker run --rm --gpus all --network none --cpus 4 --memory 12g --memory-swap 12g --mount type=volume,src=paper-bimanual-compression-data,dst=/data --mount "type=bind,src=$BC_RECIPE,dst=/recipe,readonly" "$BC_IMAGE" timeout 1800 python /recipe/replay.py
```

[검산 코드](./verify.py)는 시드 분리, 실제 입력과 행동 파일의 연결, frozen code 해시, 두 평가의 전 시행, 물리 재생 기록을 확인한다. 위 판정은 이 Docker·정책·제어 계약에 한정된다. 논문 보고 성공률의 재현이나 다른 기체·새 checkpoint의 성능으로 확대하지 않는다.

## 이전 실행 기반 재심사 재현

`review_execution.py`는 준비된 source·manifest·평가 기록을 읽고 Hugging Face의 메타데이터와 작은 JSON만 조회한다. 정책·시뮬레이터를 실행하지 않는다. 점검한 항목과 남은 차이는 [재심사 판정](../01_contents/README.md#execution-review)에 있다. 기존 SFT/RL 저장소의 revision은 최초 평가 때와 같았다. SimpleVLA-RL 대체 입력은 `ed1d1cd992c3a40821849a58dad82521f9a69160`이며, FP32 저장 가중치는 약 30.23GB로 표시되지만 다운로드하지 않았다. 해당 모델의 BF16 실행 능력은 미검증이다.

```sh
docker run --rm --cpus 2 --memory 4g --mount type=volume,src=paper-bimanual-compression-data,dst=/data --mount "type=bind,src=$BC_RECIPE,dst=/recipe,readonly" "$BC_IMAGE" python /recipe/review_execution.py --output /data/reviews/execution_review.json
```

이 명령은 원격 메타데이터 조회에 네트워크가 필요하다. 출력 파일이 이미 있으면 중단하며, 재검토는 새 경로에 저장한다. 원격 head와 응답 해시는 조회 시점의 기록이다. 저자 논문 수치는 수동 원문 확인으로 표시해 기계 검산·로컬 실측과 구분한다.

원자료 연결의 한계도 유지한다. 초기 SFT 평가 JSON에는 모델 manifest 해시가 없으며, 당시 고정 코드의 `/data/model` 기본 경로와 별도 manifest로 입력을 추적한다. RL 평가에는 manifest 해시가 직접 남아 있다. SFT 기록에 과거의 해시가 있었던 것처럼 값을 추가하지 않았다. 최초 원자료 archive와 물리 재생 결과는 기존 해시로 보존한다.

## v2 수치 오차 탐색

[exploration_protocol.json](./exploration_protocol.json)은 최초 `protocol.json`을 수정하지 않고 새로 선언한 탐색 설계다. 같은 RL checkpoint·Docker 이미지·관측·H/E·제어기를 사용한다. 전체 7,558,079,936개 파라미터 중 언어 transformer 선형 가중치 **6,476,005,376개, 224행렬**에만 RTN을 적용한다. 각 출력 행의 FP32 absmax scale, ties-to-even 반올림, 대칭 정수 범위, 역양자화 후 BF16 저장을 사용한다. 각 변형은 원본 체크포인트를 새로 읽는다. 변경 전·후 가중치 해시와 MSE는 평가 JSON에 기록한다. [수치 변환·동일 입력 진단 코드](./explore.py)

새 결과 디렉터리를 사용하는 준비된 volume에서 실행한다. 기존 시도는 덮어쓰지 않는다. 아래 세 조건의 최대 실행 예산은 각각 30분이며, 실제 정책 실행은 약 101·115·126초였다. 이 시간에는 로딩·수치 변환·동일 입력 검사도 포함되므로 정밀도별 추론 속도 비교로 쓰지 않는다.

```sh
for BC_VARIANT in bf16 text_rtn8 text_rtn4; do
  docker run --rm --gpus all --network none --cpus 4 --memory 30g --memory-swap 30g --mount type=volume,src=paper-bimanual-compression-data,dst=/data --mount "type=bind,src=$BC_RECIPE,dst=/recipe,readonly" "$BC_IMAGE" timeout 1800 python /recipe/evaluate.py --stage explore --checkpoint rl --variant "$BC_VARIANT"
done
docker run --rm --gpus all --network none --cpus 4 --memory 12g --memory-swap 12g --mount type=volume,src=paper-bimanual-compression-data,dst=/data --mount "type=bind,src=$BC_RECIPE,dst=/recipe,readonly" "$BC_IMAGE" timeout 1800 python /recipe/replay.py --suite exploration-v2
docker run --rm --network none --cpus 2 --memory 4g --mount type=volume,src=paper-bimanual-compression-data,dst=/data --mount "type=bind,src=$BC_RECIPE,dst=/recipe,readonly" "$BC_IMAGE" python /recipe/analyze_exploration.py
```

원자료 검산에는 모델 재다운로드나 GPU가 필요하지 않다. source를 준비한 빈 재현 volume에 v2 archive를 `tar -xJf ... -C /data`로 복원하고 마지막 분석 명령만 실행한다. archive에는 각 평가의 frozen recipe·관측/명령·로그, 분석 코드, 모델 manifest를 담았다. 최초 archive와 분리해 저장하며 50개 확증 예약 시드와 10개 보정 시드는 사용하지 않았다.

실제 물리 재생은 약 176.53초였으며 60/60개 결과·305개 입력 영상/상태가 일치했다. 청크 실행 후 관절·냄비 자세의 최대 오차는 0이었다. 비교 범위는 기록한 청크 경계이며 모든 physics microstep의 접촉 궤적을 대조한 것은 아니다.
