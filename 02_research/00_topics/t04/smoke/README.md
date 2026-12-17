# t04 smoke — BS-002 §7 단계 0 실행

[t04 카드](../README.md)의 실행 세부다. 무엇을 재고 언제 멈추는지는 [BS-002 §7](../../../../01_paper/research/blindspots/BS-002.md#7-존재-확인-실험--실패가-실제로-있는가)에 사전 기록돼 있고(2026-12-07·12-08), 여기에는 그것을 어떻게 돌리는지만 둔다.

## 설계

| 항목 | 값 | 근거 |
|---|---|---|
| 소형 | SmolVLA `lerobot/smolvla_libero` revision `1611e7bf`, VLM `HuggingFaceTB/SmolVLM2-500M-Video-Instruct` `4cde9d20`(t05와 같음) | §7(공개 체크포인트를 이 revision으로 고정) |
| 대형 | π0.5 `gs://openpi-assets/checkpoints/pi05_libero`(16개 파일, 12.44 GB), openpi `215abfb2` | §7. t01과 같은 openpi 커밋(2026-12-16에도 main) |
| 소형 실행 환경 | `t05:0.1` 그대로(LeRobot 0.4.4, torch 2.10, rlinf-libero 0.1.3, robosuite 1.4.1, MuJoCo 3.3.7). 따로 빌드하지 않는다. | t05 이미지 빌드 기록 `../../t05/smoke/results/20261214-build` |
| 대형 실행 환경 | `t04-openpi:0.1`([Dockerfile.openpi](./Dockerfile.openpi)): t05와 같은 rlinf 기반 이미지에 새 venv `/opt/venv/t04_openpi`를 만들어 openpi uv.lock을 그대로 깔고(기반 이미지의 `/opt/venv/openpi`는 RLinf가 고친 판 `rlinf_openpi 0.1.1`이라 쓰지 않는다), 시뮬레이터는 t05와 같은 판(rlinf-libero 0.1.3, robosuite 1.4.1, MuJoCo 3.3.7). lock에서 바뀐 것은 MuJoCo 2.3.7 → 3.3.7 하나이고, 다른 패키지가 바뀌면 빌드가 실패한다. 정책은 웹소켓 서버 없이 같은 프로세스에서 부른다(`create_trained_policy` → `infer`, serve_policy와 같은 경로). | 아래 "사전 기록과 다른 점" 2 |
| 평가 | LIBERO-10 10과제 × 고정 초기 상태 50 × 시드 1. `set_init_state`, 빈 행동 10 step, 최대 520 step, 성공 `check_success()`. 영상 256×256을 180° 돌린다. 상태는 손끝 위치·axis-angle·손가락 qpos(8). | 두 코드의 LIBERO-10 공식 값([common.py](./common.py) 머리말에 원문 위치) |
| 정책별 공식 설정 | SmolVLA: 체크포인트 전·후처리, `select_action` 대기열, 시드 1000(LeRobot `configs/eval.py` 38행). π0.5: 224로 패딩 리사이즈, 묶음 10 중 5 실행, 시드 7(openpi `examples/libero/main.py`) | §7 "각 정책의 공식 LIBERO 평가 설정" |
| a. 지연 | 실제 LIBERO-10 관측 1개(과제 0, 초기 상태 0)를 반복해 넣고, 예열 10회 뒤 200회의 p50·p95. 전처리·후처리 포함. π0.5는 클라이언트 리사이즈 + `infer` + host 복사. SmolVLA는 VLM prefix(KV cache) 1회, 잡음 N개(`common.SmolVLA.candidates`). peak 메모리는 `torch.cuda.max_memory_reserved`. N* = p95 ≤ L이고 메모리 ≤ 8 GB인 최대 N. | §7 a |
| b·d | 에피소드마다 성공, step 수, 정책 호출 수, `env.step`(시뮬레이션+렌더) 평균 시간, 정책 시간을 남긴다. d는 b의 기록에서 계산한다. | §7 b·d |
| c 과제 | 과제별 G ≥ 10%p인 과제 중 G가 큰 순서로 최대 4개(4개를 넘으면 큰 쪽부터). | §7 c의 "최대 4개"를 고르는 규칙, 이번에 정함(결과 확인 전) |
| GPU 상한 | 13시간. 단계마다 시작 전에 `results/`의 모든 `smolvla`·`pi05` 실행의 `gpu_hours` 합으로 확인한다(날짜와 재시작에 관계없이). | §7(2026-12-08) |

## 사전 기록과 다른 점 (결과 확인 전, 2026-12-16)

1. **SmolVLA 실행 step 수: 10(2026-12-16 사용자 결정).** §7은 "청크 50, 실행 50 step(체크포인트 설정)"으로 적었다. 이는 `train_config.json`(학습 때 값)과 같다. 평가 때 `from_pretrained`가 읽는 `config.json`(같은 revision)은 `n_action_steps: 10`이다 [관측 코드]. `pr-0915` 표 13(LIBERO)에서 1·10·30·50 step의 Object 성공률은 94·94·91·70이고, 10의 네 suite 평균(82.8)이 가장 높다(t05 smoke README의 평가 행) [관측]. 10이면 에피소드당 결정 수 비(π0.5 5 대 SmolVLA)가 "약 10배"에서 2배가 된다. 그래서 체크포인트의 평가 설정인 10을 쓴다. `stage0.sh`는 `T04_SMOLVLA_N_ACTION_STEPS`를 받아야 시작하고, 값은 연쇄 로그 첫 줄에 남는다. §7의 문구는 BS-002에서 10으로 정정됐다(`de61b727`, 2026-12-16).
2. **π0.5 실행 환경.** §7은 "t01의 openpi 이미지(MuJoCo 3.2.3)"를 썼는데, 그 이미지는 2026-12-02 정리로 지워졌다(t01 `02_reproducibility/README.md`). openpi 공식 LIBERO 클라이언트는 Python 3.8·MuJoCo 3.2.3이고 LeRobot 0.4.4는 Python 3.10 이상이라, 두 정책을 각자의 공식 클라이언트로 돌리면 시뮬레이터 판이 달라진다. 그래서 π0.5도 t05와 같은 시뮬레이터 판에서 돌리고, openpi 클라이언트의 입력·실행 규칙(위 표)만 옮겼다. openpi lock의 MuJoCo 2.3.7은 ALOHA 시뮬레이터 쪽 의존성이라 [추론] 3.3.7로 바꿨고, 정책 추론 코드는 MuJoCo를 쓰지 않는다 [추론]. π0.5 b의 성공률은 openpi가 보고한 LIBERO-10 92.4와 비교해 경로를 점검하는 데 쓴다.
3. **시드.** §7의 "시드 1"을 정책마다 공식 기본값 하나(π0.5 7, SmolVLA 1000)로 둔다.

## 실행

```sh
# 0. 모델 받기(네트워크, GPU 없음): 볼륨 t04-hf, t04-openpi. 큰 shard 6개의 CRC32C는 4에서 확인한다.
./run.sh fetch models
# 1. t03 확인 3의 350 step이 끝난 뒤(RAM 여유): π0.5 이미지 빌드와 import 확인(네트워크, GPU 없음)
./build.sh
# 2. 받은 shard의 CRC32C 확인(GPU 없음)
./run.sh pi05cpu verify verify_gcs.py --manifest /smoke/results/20261216-fetch-models/gcs_manifest.json
# 3. 단계 0 연쇄: smoke → a → (N* < 2면 멈춤) → b → (G < 10%p면 멈춤) → c 전에 멈춤
T04_SMOLVLA_N_ACTION_STEPS=10 setsid nohup ./stage0.sh > /dev/null 2>&1 < /dev/null &
```

- 결과: `results/<날짜>-<종류>-<이름>/`(run.log, launch.json, mem.csv, docker_inspect.json, run_meta.json과 스크립트 출력), 연쇄 로그 `results/stage0-<날짜>.txt`, 판정 계산 `results/stage0-<날짜>.json`.
- `eval_libero.py`의 `policy_s_per_call`은 정책 시간 합을 새 묶음을 만든 호출 수로 나눈 값이다. SmolVLA는 대기열에서 꺼내는 step마다 체크포인트 전처리도 돌리므로(LeRobot 평가와 같다), 이 값은 지연이 아니다. smoke에서는 약 270 ms였다. 지연은 a(`latency.py`)로만 잰다.
- `launch.json`에 smoke 스크립트들의 sha256을 남긴다. 실행 시점의 미커밋 변경도 추적하기 위해서다.
- c의 스크립트와 계산 세부(M_eff의 기하 상관 ρ는 arXiv:2610.14588 식 30의 정의를 원문에서 확인해 옮긴다, 실패 유형 판정 규칙)는 b가 끝난 뒤, c를 돌리기 전에 정해 커밋한다.

## 탐색 측정: SmolVLA 지연의 고정 비용 (사전 기록 없음, 2026-12-16, 실행 전 기록)

- 단계 0 a에서 멈춘 뒤 사용자 요청으로 하는 측정이다. §7에 사전 기록되지 않은 탐색이다. t04 판정("공식 실행 경로 기준, 전제 없음(H4)")은 바꾸지 않고, 결과는 실시간 노드(T2-B)의 정보로 쓴다.
- 묻는 것: a에서 SmolVLA 지연이 N=1–16에서 거의 일정했다. 그 고정 비용이 어디서 나오는지, 컴파일하면 얼마나 남는지를 본다.
- [latency_breakdown.py](./latency_breakdown.py): a와 같은 관측(과제 0, 초기 상태 0), 같은 `candidates` 경로, N ∈ {1, 16, 32}, 호출 200회(예열 10회).
  1. PyTorch 그대로(eager): 매 호출을 전처리 / VLM 앞부분(prefix, KV cache 채우기) / 잡음 제거(cache 복제 + 10 step) / 후처리로 나눠 단계마다 동기화해 잰다. N=1에서 torch.profiler로 호출당 CUDA 커널 수와 GPU 계산 시간 합도 잰다.
  2. 컴파일: VLM 앞부분과 잡음 제거를 각각 `torch.compile(mode="reduce-overhead")`(CUDA graph)로 감싸 같은 단계로 잰다. 전처리·후처리는 그대로 둔다. 같은 잡음으로 컴파일 전후 출력 차이(역정규화 뒤 최대 절대값)를 확인한다.
- LeRobot에도 `compile_model` 설정이 있다(기본 꺼짐, 켜면 `sample_actions`를 `max-autotune`으로 컴파일). 이번에는 쓰지 않는다. 그 경로는 후보마다 VLM 앞부분을 다시 계산한다.
- 실행: `./run.sh smolvla breakdown latency_breakdown.py --n 1,16,32`(t05:0.1, GPU, 네트워크 없음). 예상 GPU 0.1–0.2시간이고, b는 돌리지 않는다(사용자 결정).
- **결과 (2026-12-16) [관측 실행]:** 16:23–16:33에 0.158 GPU-시간을 썼고, 커밋 `5f4d2aa7`에서 이 메모와 스크립트만 미커밋인 상태로 돌렸다. 스크립트 sha256은 `launch.json`에 있다([기록](./results/20261216-smolvla-breakdown/)). 값은 단계별 p50(ms)과 합계 p95다.

  | 경로 | N | 전처리 | VLM 앞부분 | 잡음 제거 | 후처리 | 합계 p50 | 합계 p95 |
  |---|---|---|---|---|---|---|---|
  | PyTorch 그대로 | 1 | 21.2 | 14.6 | 67.7 | 0.1 | 104.1 | 112.1 |
  | PyTorch 그대로 | 16 | 21.3 | 14.8 | 72.9 | 0.1 | 109.5 | 118.4 |
  | PyTorch 그대로 | 32 | 21.2 | 14.8 | 108.4 | 0.1 | 144.6 | 155.3 |
  | 컴파일(CUDA graph) | 1 | 20.9 | 7.9 | 11.6 | 0.1 | 40.3 | 44.3 |
  | 컴파일(CUDA graph) | 16 | 21.1 | 8.0 | 34.9 | 0.1 | 64.3 | 68.6 |
  | 컴파일(CUDA graph) | 32 | 21.3 | 8.1 | 62.3 | 0.1 | 92.0 | 95.4 |

  - PyTorch 그대로 N=1 호출 1회는 CUDA 커널 약 14,000개이고, GPU 시간 합은 30.6 ms다(torch.profiler, 20회 평균). 단계마다 동기화하므로 합계는 a보다 약간 크다(a는 p50 103.2, p95 108.9).
  - 컴파일 전후 출력 차이(같은 잡음, 역정규화 뒤)는 최대 0.0045–0.0059이고, 행동 절대값의 최대는 약 1.0이다. N마다 첫 3회 호출(컴파일 포함)에 117–123초가 들었다.
  - [추론] PyTorch 그대로의 지연은 대부분 GPU 계산이 아니라 커널을 실행하는 CPU 쪽 비용이다(104 ms 중 GPU 시간 31 ms). 컴파일하면 잡음 제거가 68 → 12 ms(N=1)로 줄고, 남는 것 가운데 가장 큰 것은 PyTorch 그대로인 전처리 21 ms다. L = 61.5 ms 안에 드는 컴파일 경로의 N은 1과 16 사이다. 잡음 제거가 N에 거의 비례한다고 보고 내삽하면 N=8 정도인데, N=2–8은 재지 않았다.
  - 이 결과는 t04 판정을 바꾸지 않고 실시간 노드(T2-B)의 정보로 쓴다(사용자 결정). π0.5 쪽도 openpi PyTorch 경로 등 다른 실행 경로가 있지만 재지 않았다.

## 비용 추정 [추론, 미측정]

smoke·지연 약 0.5 GPU-시간, b 두 정책 합 3–4시간(§7), c 1,600회 이하 6–8시간(§7). 합계가 13시간에 가까우므로 c 전에 b·d의 실제 시간으로 다시 추산한다.

## 실행 기록

| 날짜 | 실행 | 결과 |
|---|---|---|
| 2026-12-16 | `fetch models` 시도 1 | exit 1. HF 두 저장소는 받았고 blob sha256이 맞았다. GCS 큰 shard 6개가 MD5 없는 composite 객체라 `KeyError: 'md5Hash'`. 크기 확인과 CRC32C 목록으로 고쳤다([기록](./results/20261216-fetch-models-try1/)). |
| 2026-12-16 | `fetch models` 시도 2 | exit 1. pi05_libero 16개를 다 받았다(MD5 있는 10개 일치, shard 6개는 CRC32C 대기). `big_vision` 버킷은 목록 조회가 막혀(HTTP 401) 토크나이저를 못 받았다. 객체 하나를 이름으로 조회하도록 고쳤다. 실행 중에 `run.sh`를 고쳐 호스트 실행기가 문법 오류로 죽었고, `run.sh finalize`로 기록을 채웠다(mem.csv는 11:12:50까지, [기록](./results/20261216-fetch-models-try2/)). 실행 중인 스크립트는 고치지 않는다. |
| 2026-12-16 | `fetch models` | exit 0. HF 두 저장소 blob sha256 일치, pi05_libero 16개(12.44 GB, MD5 10개 일치, CRC32C 대기 6개)와 PaliGemma 토크나이저(MD5 일치). 대기 6개는 `gcs_manifest.json`에 있다([기록](./results/20261216-fetch-models/)). |
| 2026-12-16 | `build.sh` 시도 1 | 실패(2초). 기반 이미지에 `/opt/venv/openpi`(RLinf 판 openpi)가 이미 있어 venv를 만들지 못했다. 공식 openpi는 새 경로 `/opt/venv/t04_openpi`에 깔도록 고쳤다([기록](./results/20261216-build-try1/)). |
| 2026-12-16 | `build.sh` 시도 2 | 실패. openpi uv sync(202개)는 끝났고, 시뮬레이터 추가에서 editable `openpi` 줄을 uv가 제약으로 받지 않았다. 버전이 고정된 줄만 제약으로 넘기고, lock 패키지가 바뀌면 실패하는 검사를 넣었다([기록](./results/20261216-build-try2/)). |
| 2026-12-16 | `build.sh` 시도 3 | 실패. lock이 MuJoCo를 2.3.7로 고정해 3.3.7과 충돌했다. MuJoCo만 제약에서 빼고, 바뀐 것이 MuJoCo 하나인지 검사하게 했다([기록](./results/20261216-build-try3/)). |
| 2026-12-16 | `build.sh` | exit 0. `t04-openpi:0.1` `sha256:71c49648…`, 42.9 GB. lock에서 바뀐 줄은 `mujoco==2.3.7` 하나. import 검사: openpi 0.1.0, JAX 0.5.3, torch 2.7.1, rlinf-libero 0.1.3, robosuite 1.4.1, MuJoCo 3.3.7, numpy 1.26.4, `pi05_libero` 묶음 10·bfloat16([기록](./results/20261216-build/)). |
| 2026-12-16 | `pi05cpu verify` | exit 0. MD5 없는 큰 shard 6개(합계 12.44 GB, 체크포인트 크기의 대부분) CRC32C 모두 일치(`google_crc32c` C 구현, [기록](./results/20261216-pi05cpu-verify/)). |
| 2026-12-16 | `stage0.sh`(16:08–16:14, `a974101f`, 미커밋 0, SmolVLA 실행 step 10) | 연쇄 로그 `results/stage0-20261216.txt`, 판정 계산 `results/stage0-20261216.json`. smoke: π0.5 과제 0 2/2, SmolVLA 1/2(호출 수로 실행 step 10 확인). a: π0.5 p50 60.0, p95 61.5 ms, JAX peak 7.2 GB. SmolVLA N=1·2·4·8·16·32의 p95는 108.9·119.2·118.1·121.3·124.3·160.3 ms, 예약 메모리 최대 1.4 GB. N* = 0이라 "전제 없음(H4)"에서 멈췄다. GPU 0.089시간, 호스트 RAM 최고 23.9 GiB. |
| 2026-12-16 | `smolvla breakdown`(탐색, 사전 기록 없음) | exit 0, 0.158 GPU-시간, 호스트 RAM 최고 24.7 GiB. 결과는 위 "탐색 측정" 절에 있다. |
| 2026-12-17 | 볼륨 정리(사용자 결정) | 볼륨 `t04-hf`(2.9 GB: `lerobot/smolvla_libero`·`HuggingFaceTB/SmolVLM2-500M-Video-Instruct`의 HF 캐시)와 `t04-openpi`(12.4 GB: `pi05_libero` 체크포인트, PaliGemma tokenizer)를 지웠다. 토픽이 park이고, 측정 결과는 모두 이 폴더에 있다. 지우기 전에 두 볼륨에 모델 캐시 밖의 파일이 xet 내려받기 로그 하나뿐임을 확인했다. **복원:** "실행" 절의 0(`./run.sh fetch models`)과 2(`./run.sh pi05cpu verify …`)를 돌린다. HF는 revision이 고정되어 같은 파일을 받는다. GCS `gs://openpi-assets/checkpoints/pi05_libero`는 판본 고정이 아니므로, 다시 받은 내용이 [gcs_manifest.json](./results/20261216-fetch-models/gcs_manifest.json)의 크기·CRC32C와 맞는지 2에서 확인한다. 같은 날 사용자가 이미지 `t04-openpi:0.1`(42.9 GB, `sha256:71c49648…`)도 지웠다. 다시 만들려면 "실행" 절의 1(`./build.sh`, [Dockerfile.openpi](./Dockerfile.openpi))을 돌린다. 기반 이미지는 digest로 고정되어 있고 로컬에 남아 있다(t05와 같은 rlinf 기반). openpi는 uv.lock을 그대로 쓴다. 새 이미지 ID는 달라질 수 있으므로 import 확인을 다시 본다. |
