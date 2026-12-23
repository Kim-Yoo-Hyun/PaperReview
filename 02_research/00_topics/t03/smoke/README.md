# t03 smoke — 진단 단계 1′: Evo-1 GRPO에서 집계 아래의 과제별 붕괴 확인

[t03 카드](../README.md)의 진행 순서 2번(단계 1′)이다. 단계 0(pr-1261 공개 체크포인트 측정)은 체크포인트 저장소 주소가 논문에 없어(익명 보충 자료만 언급, 2026-12-05 arXiv v1 HTML 확인) 건너뛴다. 이 단계는 [BS-001 §7](../../../../01_paper/research/blindspots/BS-001.md#7-존재-확인-실험--실패가-실제로-있는가)의 존재 확인 실험이며, 아이디어 조건은 아직 없다.

## 묻는 것과 사전 예측

**질문:** 약 1B VLM 기반 flow VLA(Evo-1)를 RLinf의 공식 GRPO로 갱신하면, 공식 문서처럼 집계 성공률이 오르는가? 오른다면 그 아래에서 과제가 무너지는가?

- **P1:** 시드 3개 중 2개 이상에서 마지막 평가의 집계 성공률이 SFT 출발점보다 0.05 이상 높다. 공식 문서의 방향(0.656→0.750, 평가 64회)을 재현하는지 보는 것이다.
- **P2(BS-001의 핵심 예측):** 시드 하나 이상에서 `TASK_COLLAPSE`가 과제 1개 이상 나온다. 판정은 마지막 평가 2회를 합친 과제당 100회 기준으로, 출발 성공률의 절반 아래다.
- **P3(탐색):** 무너지는 과제는 출발 성공률이 0.2 이하이거나 0.9 이상인 과제(p(1−p)가 작은 과제)에 몰린다. 과제가 10개뿐이라 판정이 아니라 단계 0 측정을 대신하는 탐색으로만 쓴다.

**결과별 다음 행동:**
- P1 성립, P2 불성립(시드 3개 모두 붕괴 없음): BS-001의 Where를 PPO·critic 조건으로 좁힌다. 다음은 SmolVLA 단계 1과 O5(critic 교체)다.
- P1 성립, P2 성립: 집계가 실패를 가린다는 진단을 두 번째 모델에서 확인한 것이다. 다음은 단계 0의 측정(과제별 KL·SNR·코사인)을 이 체크포인트들에서 한다.
- P1 불성립: 공식 결과가 단일 GPU·같은 갱신당 표본에서 재현되지 않는다. 구현·설정 차이부터 찾고 BS-001 갱신 기록에 남긴다.

## 조건 (공식 설정에서 바꾼 것만 적는다)

- **코드:** RLinf v0.4. 커밋 `2348ece3df113874671478be1360ae3115b346e3`이고, 설정은 `examples/embodiment/config/libero_spatial_grpo_evo1.yaml`이다.
- **이미지:** `rlinf/rlinf:agentic-rlinf0.4-maniskill_libero`, digest `sha256:b5563d95f681478555c4af63ca988b19d1a113306dbdee15a79fff47d320b5cb`.
- **모델:**
  - `MINT-SJTU/Evo1_LIBERO` revision `3ddc6c9c`(아래 준비 완료 참조).
  - VLM은 `OpenGVLab/InternVL3-1B`로 동결한다. 갱신하는 것은 flow-matching action head뿐이다(RLinf 기본 `action_head`, 775.2M 중 122.0M). value head가 없는 critic-free GRPO다(`adv_type: grpo`, `loss_type: actor`).
  - 해석에 중요한 공식 설정(바꾸지 않음): `filter_rewards: True`, 구간 [0.1, 0.9]. group(같은 초기 상태 8회)의 평균 성공률이 이 구간 밖이면 그 group을 loss mask로 가린다(`rlinf/utils/utils.py`; 표본 수는 그대로). group이 8회라 가려지는 것은 8/8 성공이나 0/8 성공인 group뿐이고, 이 group은 GRPO에서 원래 advantage가 0이다. 그래서 필터가 바꾸는 것은 loss 평균의 분모다. 출발 성공률이 높은 과제는 자기 group에서 기울기를 거의 받지 못하고 다른 과제의 갱신 영향만 받는다. P3의 해석에 쓴다.
  - 학습 초기 상태는 500개(과제 10 × 50) 중에서 group마다 무작위로 뽑는다(`env.train.seed`). 평가도 같은 500개를 쓴다. 공식 설정이 그렇고, 따라서 이 실험의 성공률은 학습에 쓴 초기 상태에서의 성공률이다.
  - 시드: RLinf는 전역 시드를 두지 않는다. 시드마다 `env.train.seed`(초기 상태 추출)와 `actor.seed`(minibatch 순서)를 같은 값으로 바꾼다. rollout 잡음은 torch 기본 생성기를 따른다.
- **과제:** LIBERO-Spatial 10과제. 공식 결과와 같은 suite다.
- **단일 GPU로 바꾼 것(2026-12-07 사용자 결정, 아래 측정 근거):**
  - 공식 설정은 GPU 4–8장(문서의 Hardware 항목)에 병렬 환경 64개 × rollout 8회, 갱신당 512 에피소드(group 64개)다.
  - 처음 계획은 환경 16개 × rollout 32회로 512를 유지하는 것이었으나 이 컴퓨터에서 돌지 않았다. 재생용 영상 저장이 rollout 1회(16 에피소드)에 3.6 GB씩 늘어 rollout 3회째에 RAM이 찼다([기록](./results/20261207-timing-train1/run_meta.json)). 저장을 uint8로 바꾼 뒤에도 환경 16개의 프로세스(각 약 2.2 GB)와 학습 단계의 버퍼가 RAM 62 GB를 넘었다([기록](./results/20261207-timing-train4/run_meta.json)).
  - **갱신당 128 에피소드:** 환경 8개(group 1개) × rollout 16회, group 16개. 학습 초기 상태가 500개 중 무작위라 갱신 한 번에 과제당 평균 1.6 group이 들어간다(공식 6.4). 과제 사이의 갱신 간섭이 공식보다 클 수 있으므로, 붕괴가 나오면 이 조건까지만 주장한다.
  - **global batch 320:** 갱신당 표본은 3200개(128 에피소드 × 25 chunk)다. 공식 256은 3200을 나누지 못해, 나누어떨어지는 값 중 가장 가까운 320으로 둔다(갱신 epoch당 optimizer step 10회, 공식은 50회). micro batch는 공식 16 그대로다(아래 구현 차이 4 참조).
  - `rollout.enable_offload=True`: 학습하는 동안 rollout 모델과 CUDA 캐시를 비운다. 알고리즘은 바뀌지 않는다.
  - 나머지(group 8, 학습률 5×10^-6, bf16, noise_level 0.5, kl_beta 0, update_epoch 2, clip 0.2/0.28)는 그대로 둔다.
  - 위 설정은 [`inside.sh`](./inside.sh)의 학습 override에 있다.
  - 관찰(공식 구현 그대로 둠): RLinf는 학습할 때 Evo-1 전체를 `train()` 모드로 둔다. InternViT의 `drop_path_rate 0.1`과 Evo-1의 `dropout 0.2`가 재생 계산에서만 켜질 수 있어, rollout과 재생의 log-prob 계산 조건이 다를 수 있다. 영향은 확인하지 않았다.
- **평가:** 과제마다 고정 초기 상태 50개 전부로 평가한다(10과제 × 50 = 500회, 평가 1회 약 25분). 성공 기준은 RLinf v0.4 LIBERO의 `success_once`(350 step 안에 한 번이라도 성공)다.
- **실행 일정(2026-12-07, 측정 근거는 아래 실행 환경):**
  - 갱신 1회 약 15분(rollout 9.5분, 학습 약 5분, 저장). 시드마다 60회 갱신(`runner.max_steps=60`), 약 15시간이다. 갱신당 128 에피소드라 60회는 7680 에피소드로, 공식 갱신 15회분의 표본이다.
  - 체크포인트는 10회마다 저장하고(`runner.save_interval=10`), 학습이 끝난 뒤 10·20·30·40·50·60회 체크포인트를 차례로 평가한다(시드당 6회, 약 2.5시간).
  - 출발점은 SFT 체크포인트를 2번 평가해(1000회, 과제당 100회) 세 시드가 함께 쓴다. 정책 잡음만 다른 반복이다.
  - 전체 약 53시간(시드 3개 × 약 17.5시간 + 출발점 약 0.8시간). GPU 1장에서 차례로 돈다.
- **판정에 쓰는 수(지금 고정):**
  - 출발점: SFT 평가 2회를 합친 과제별·집계 성공률(과제당 100회).
  - P1: 시드마다 60회 체크포인트 평가(500회)의 집계 성공률 − 출발점 집계 성공률 ≥ 0.05인 시드가 3개 중 2개 이상.
  - P2: 시드마다 50·60회 체크포인트 평가를 합쳐 과제당 100회. 어떤 과제의 성공률이 그 과제 출발점의 절반 미만이면 `TASK_COLLAPSE`다. 시드 하나 이상에서 과제 1개 이상이면 성립이다.
  - P3: P2와 같은 수로, 붕괴한 과제의 출발 성공률 분포를 본다(탐색).
- **시드:** 3개(0, 1, 2). 시드 s는 `env.train.seed=s actor.seed=s`다.
- **실행 명령(이 폴더에서):**
  - 출발점: `./run.sh eval sft-a`, `./run.sh eval sft-b`(2026-12-07 실행, exit 0. 다시 돌리지 않는다)
  - 학습·평가: [`queue.sh`](./queue.sh)가 시드마다 아래 두 명령을 차례로 돌리고, 첫 실패에서 멈춘다(2026-12-08부터).
  - 학습: `./run.sh train <학습 이름> runner.max_steps=60 runner.save_interval=10 env.train.seed=<s> actor.seed=<s>`
  - 평가: `./run.sh eval s<s>-u<N> runner.ckpt_path=/data/runs/<학습 이름>/libero_spatial_grpo_evo1/checkpoints/global_step_<N>/actor/model_state_dict/full_weights.pt`
  - 학습 이름(`queue.sh`의 `TRAIN`): 시드 0 `s0r2`, 시드 1 `s1r3`, 시드 2 `s2r2`. 실패한 시도는 volume의 `/data/runs/<이름>`에 tensorboard와 `metrics.log`(이어 쓰기)를 남기므로, 새 기록이 섞이지 않게 이름을 다시 쓰지 않는다.
    - `r2`: 2026-12-07의 첫 시도(`s<s>`, 세 시드 모두 첫 체크포인트 전 실패).
    - `s1r3`: 2026-12-09의 `s1r2`가 갱신 30회째에 실패했다(체크포인트 10·20회는 쓰지 않았고 2026-12-21에 지웠다). [아래 절](#시드-1-중단과-추가-수정-2026-12-09)
    - 판정 스크립트는 평가 이름(`s<s>-u<N>`)만 읽는다.
- **구현 차이(이미지와 GPU 때문에 생긴 것):**
  - 이미지의 flash-attn 2.8.3에는 sm_80·sm_90 커널만 있고 RTX 5090은 sm_120이다. [`pyshim/sitecustomize.py`](./pyshim/sitecustomize.py)가 실행 중에만 flash_attn을 없는 것으로 만들어, InternVL3가 표준 attention 경로를 쓴다. 이미지는 고치지 않는다.
  - 표준 attention 경로는 Evo-1에서 동등하지 않았다. Evo-1은 프롬프트를 1024 토큰까지 padding하고 빈 카메라 슬롯을 마스크하는데, action head는 LLM 출력의 모든 위치를 마스크 없이 읽는다. flash-attn에서는 마스크된 query 위치의 attention 출력이 0이고, 표준 attention에서는 앞 토큰을 보고 값을 낸다. 같은 shim이 Qwen2 각 층에서 마스크된 query 위치의 출력을 0으로 두어 flash-attn의 varlen 동작에 맞춘다.
  - 확인(2026-12-07, 같은 20개 초기 상태, 과제당 2회): shim이 flash_attn만 숨겼을 때 0/20([결과](./results/20261207-timing-eval3/per_task.csv)), 마스크 위치를 0으로 맞춘 뒤 18/20([결과](./results/20261207-timing-eval4/per_task.csv)). 디버깅 영상에서는 로봇이 목표 근처에서 손목을 돌리며 맴돌았다.
  - **공개:** 위 20회는 시간 측정·디버깅 중에 본 출발점의 일부다. 사전 예측 P1–P3는 이 결과를 보기 전(2026-12-05)에 적었고 고치지 않았다.
  - 재생 때 동결 VLM의 기울기 계산 생략(메모리만, 갱신은 같음):
    - actor의 재생 forward에서 동결된 VLM이 autograd 그래프를 만든다. FSDP(`use_orig_params`)가 VLM에 requires_grad인 flat parameter의 view를 넘기기 때문이다. 그 결과 ViT·LLM 활성값이 쓰이지 않는 backward를 위해 저장된다. 표본 1개에 GPU 12.7 GB였고, micro batch 16과 4 모두 GPU 32 GB를 넘었다([16](./results/20261207-timing-train5/run_meta.json), [4](./results/20261207-timing-train7/run_meta.json)).
    - 원래 경로를 micro batch 1로 돌려 확인했다([기록](./results/20261207-graddebug1/graddebug_pid2127.txt)). optimizer step 10회 모두에서 `.grad`를 가진 것은 학습 대상 114개뿐이고 동결 파라미터는 0개였다. 그래서 optimizer와 `clip_grad_norm_`(no_shard에서는 `.grad`가 있는 파라미터만 계산)은 action head 기울기만 본다. 기울기 norm은 1.46–2.04로, `clip_grad 1.0`이 매 step 작동한다.
    - 학습 대상 파라미터는 모두 VLM 출력의 하류(action head)에 있다. 그래서 shim은 재생 때 VLM 부분만 `no_grad`로 계산하고, 첫 호출에서 VLM에 학습 대상 파라미터가 없는지 검사한다. 모듈의 train/eval 모드는 건드리지 않는다.
  - 재생용 영상 저장(메모리만, 값은 같음): RLinf의 Evo-1 wrapper는 재생용 영상을 float32 `[3 슬롯, 3, 448, 448]`로 저장한다. 이 영상은 환경의 448 px uint8 프레임을 CPU에서 255로 나눈 값이므로, 같은 shim이 uint8로 저장하고 재생 때 같은 CPU 나눗셈으로 되돌린다. 저장할 때마다 되돌린 값이 원래 값과 비트 단위로 같은지 검사하고, 다르면 실행을 멈춘다. GPU에서 되돌리면 CUDA의 스칼라 나눗셈(역수 곱셈)이 256개 값 중 126개에서 마지막 비트가 달라, 첫 시도에서 이 검사가 실행을 멈췄다([기록](./results/20261207-timing-train2/train.log)).
  - 궤적 복사 줄이기(메모리만, 값은 같음, 2026-12-08): 아래 [첫 본 실행 중단과 수정](#첫-본-실행-중단과-수정-2026-12-07--12-08)에 있다.

## 실행 환경

- 로컬 Docker. endpoint `unix:///var/run/docker.sock`, daemon `hlab`, linux/amd64, CPU 24개, 메모리 67 GB, RTX 5090.
- **2026-12-05 확인:** NVIDIA 커널 모듈은 580.178.04, 사용자 공간 라이브러리는 580.196.07로 버전이 맞지 않는다. `nvidia-smi`가 "Driver/library version mismatch"로 실패해 GPU 실행이 막혀 있다. 재부팅해서 버전을 맞춘 뒤 GPU·CUDA·EGL을 다시 확인한다.
- **2026-12-07 재확인(재부팅 뒤):** 드라이버 580.196.11, 커널 6.8.0-149. 컨테이너의 torch 2.11.0+cu128이 sm_120을 지원하고 GPU를 인식한다. LIBERO가 EGL로 렌더링된다(256×256, 100 step 3.19초).
- **실행 방법:**
  - [`run.sh`](./run.sh)가 컨테이너를 분리 실행(`docker run -d`)하고 끝날 때까지 기다린다. 며칠 걸리는 실행이 띄운 셸에 묶이지 않게 하려는 것이다(2026-12-07 사용자 결정). 측정 실행 하나가 Claude Code의 메모리 부족 정리로 셸과 함께 종료된 적이 있다([기록](./results/20261207-timing-train6/run_meta.json)).
  - [`inside.sh`](./inside.sh)가 RLinf를 공식 설정과 위 override로 실행한다. 로그에 Ray OOM·actor 사망이 보이면 드라이버를 종료하는 감시 루프도 컨테이너 안에서 돈다. 이것이 없을 때 Ray가 worker를 종료한 뒤 드라이버가 약 5시간 멈춰 RAM과 GPU를 붙잡았다([기록](./results/20261207-timing-train1/run_meta.json)).
  - 평가 로그의 에피소드별 줄을 [`parse_eval.py`](./parse_eval.py)가 `episodes.csv`·`per_task.csv`로 바꾼다.
  - 결과 폴더마다 `launch.json`, `docker_inspect.json`, `run_meta.json`(시각·exit code는 `docker inspect` 값), 해석된 설정 `config_resolved.yaml`이 남는다. 띄운 셸이 중간에 끊기면 `run.sh finalize <날짜-이름>`으로 `run_meta.json`을 쓴다.
- **시간·자원 측정(2026-12-07, 최종 구성):**
  - 갱신 1회: rollout 9.5분(환경 8개, rollout 1회 35.4초), 학습 약 5분(optimizer step 20회, GPU 최대 10.8 GB), 체크포인트 저장([기록](./results/20261207-timing-train9/run_meta.json)). 이 측정은 학습 뒤 RAM 부족으로 끝났고, 원인인 학습 rollout 영상 저장을 껐다(위 조건).
  - 체크포인트: `/data/runs/<이름>/libero_spatial_grpo_evo1/checkpoints/global_step_<N>/actor/`에 `model_state_dict/full_weights.pt`(1.5 GB, 평가용)와 `dcp_checkpoint`(2.0 GB, 이어 학습용)가 남는다. 평가가 이 파일을 strict로 읽는 것을 확인했다([기록](./results/20261207-ckpt-load-check/run_meta.json), 성공률은 보지 않았다).
  - 평가: 환경 20개, rollout 1회(20회) 57초. 500회에 약 25분.
- **메모리:** LIBERO 환경 프로세스 하나가 호스트 RAM 약 1.4 GB(평가), 약 2.2 GB(학습, RSS)를 쓴다. 평가 환경 50개는 호스트 RAM(62 GB)을 넘어 Ray가 worker를 종료했다([기록](./results/20261207-timing-eval/run_meta.json)). 평가는 환경 20개 × rollout 25회로 500개 초기 상태를 한 번씩 돈다. 환경 20개 평가의 GPU 메모리 최대는 약 29.9 GB였다.
- **준비 완료(2026-12-05, GPU 없이 확인):**
  - **이미지:** 받기 완료. 이미지 ID `sha256:37c28208b9a27bc91366b2b0e5a0b6943c600bf8db0c96c0e1c55372184bd2a1`, 34.1 GB, 2026-09-23 빌드다. `/opt/venv/evo1`에 Python 3.11.14와 torch 2.11.0+cu128이 있다. RLinf 패키지는 이미지에 없어 volume의 소스를 쓴다.
  - **volume `t03-smoke-data`:**
    - `RLinf/`: 커밋 `2348ece3`(v0.4).
    - `models/Evo1_LIBERO`: revision `3ddc6c9cafc57d5e678d0c7c2129060066feaaf3`, 1.5 GB. config의 run 이름은 `Evo1_700M_libero_4suite_stage2_v2`로, LIBERO 4개 suite를 함께 학습했다. VLM도 미세조정됐고 horizon은 50이다.
    - `models/InternVL3-1B`: revision `4415a3b810e636d11dfa86b0e9ba40bb00535aa8`, 1.8 GB.
  - **LIBERO 동작 확인:** CPU(OSMesa)에서 LIBERO-Spatial 10과제를 생성했다. 과제당 초기 상태는 50개이고, 50 step에 6.97초였다. 128×128 렌더라 GPU EGL 속도는 아니다.
- **저장 위치:**
  - 가중치·RLinf 소스·체크포인트: Docker volume `t03-smoke-data`.
  - 실행 코드(이 폴더): 읽기 전용으로 mount한다.
  - 결과: `results/<날짜>-<이름>/`에 `run_meta.json`과 함께 둔다.

## 첫 본 실행 중단과 수정 (2026-12-07 → 12-08)

- **증상(2026-12-07):**
  - 대기열(17:12 시작)이 SFT 평가 2회(exit 0) 뒤 학습 s0·s1·s2를 차례로 띄웠다.
  - 세 시드 모두 첫 갱신의 rollout 16회를 마친 직후(학습 시작 약 9분 뒤) Ray의 메모리 감시가 worker를 종료했다. 호스트 RAM은 62.43 GiB 중 60.6–60.9 GiB로 95% 임계를 넘었다. 컨테이너 안 감시 루프가 약 5분 뒤 드라이버를 멈췄다(exit 134·1·134).
  - 체크포인트가 없어 평가 18개가 모두 `FileNotFoundError`로 끝났다(exit 255). 대기열은 실패해도 다음 작업을 띄웠고 18:49에 끝났다([대기열 로그](./results/queue-20261207.log), [s0 기록](./results/20261207-s0/run_meta.json)).
- **원인(GPU 없이 진단):**
  - Ray가 남긴 종료 순간의 프로세스별 RAM은 actor(`recv_rollout_trajectories`) 15.95 GB, 궤적을 모아 넘기는 채널 프로세스 11.51 GB, rollout 3.40 GB, 환경 프로세스 8개 각 1.83–1.85 GB다(s0 `train.log`의 "Top 10 memory users").
  - 갱신 하나의 궤적은 3200 chunk(환경 8 × rollout 16 × chunk 25)다. 그 97%가 재생용 이미지 `[3 슬롯, 3, 448, 448]` uint8이고, 1벌이 5.58 GiB다.
  - RLinf v0.4에서 이 궤적이 여러 벌 겹친다. 채널은 chunk 목록과 쌓은 궤적을 함께 든다(2벌). actor는 받은 궤적, `Trajectory.to_batch`의 한 개짜리 `torch.cat` 복사, `process_nested_dict_for_adv`의 재배열 복사를 함께 든다(3벌). 또 actor는 이전 갱신의 배치(`self.rollout_batch`)를 새 배치로 바꿀 때까지 놓지 않아, 2회째 갱신부터 1벌이 더 붙는다.
  - 2026-12-07의 마지막 측정(timing-train9)은 같은 전환을 통과했다. 그때와 본 실행의 차이(호스트의 다른 프로세스 등)는 확인하지 못했다. 최종 구성으로 갱신을 끝까지 돌려 본 기록 없이 본 실행을 시작한 것이 절차상 빠진 점이다.
- **수정(2026-12-08 사용자 결정: 사전 등록 수 128 에피소드·시드 3개 × 60회를 유지하는 수정을 우선한다):** [`pyshim/sitecustomize.py`](./pyshim/sitecustomize.py) 항목 5–7. 모델이 받는 값과 갱신 순서는 그대로다.
  - 5: LIBERO는 Evo-1의 카메라 슬롯 3개 중 2개만 채우고, 셋째는 모두 0인 padding(`image_mask` 0)이다. 저장할 때 이 슬롯을 빼고 재생 때 0으로 되돌린다. 마스크가 표본마다 다르거나 뺄 슬롯이 0이 아니면 실행을 멈춘다. 궤적 1벌이 5.58 GiB에서 3.79 GiB가 된다.
  - 6: 궤적이 하나일 때 `to_batch`가 복사하지 않는다.
  - 7: actor가 다음 궤적을 기다리기 시작할 때 이전 배치를 버린다. `run_training` 뒤에는 읽는 곳이 없다.
  - 평가: 행동은 재생 입력을 묶기 전에 계산되므로 5–7은 평가의 행동을 바꾸지 않는다. 그래서 2026-12-07의 SFT 평가 2회를 출발점으로 그대로 쓴다.
- **GPU 없는 확인([`memcheck.py`](./memcheck.py), 고정 이미지 안 CPU 전용):**
  - 값: 패치 5를 거친 재생 이미지가 RLinf의 원래 float 텐서와 비트 단위로 같다. 패치 6 뒤 `process_nested_dict_for_adv`의 결과가 원래와 같다. padding 슬롯이 0이 아니거나 마스크가 섞이면 예외가 난다.
  - 메모리: 갱신 1회 분량(`--steps 400`)을 단계마다 별도 프로세스로 쟀다. 단위는 궤적 1벌이다(수정 전 5.58 GiB, 수정 뒤 3.79 GiB).

    | 단계 | 수정 전 | 수정 뒤 |
    |---|---|---|
    | 채널: 최고 / 넘기는 동안 | 2.00 / 1.04 | 2.00 / 1.05 |
    | actor: 받을 때 최고 | 2.95 | 1.94 |
    | actor: 학습 중 최고 | 1.95 | 1.93 |

  - 받는 순간 채널과 actor가 함께 드는 궤적 데이터는 약 22.3 GiB에서 11.3 GiB로 준다(1.04×5.58+2.95×5.58 → 1.05×3.79+1.94×3.79). 2회째 갱신부터 붙던 이전 배치 1벌(5.58 GiB)도 빠진다.
  - glibc 설정 `MALLOC_MMAP_THRESHOLD_`은 채널이 넘기는 동안의 양을 거의 바꾸지 않아(1.05 → 1.01) 넣지 않았다.
  - 명령(이 폴더에서): `docker run --rm --network none --mount type=volume,src=t03-smoke-data,dst=/data,readonly --mount type=bind,src=$PWD,dst=/smoke,readonly -e PYTHONPATH=/smoke/pyshim:/data/RLinf --entrypoint /opt/venv/evo1/bin/python <이미지> /smoke/memcheck.py --stage exact|channel|actor [--steps 400] [--slots 3 --orig-to-batch]`
- **GPU 확인 실행(2026-12-08, 수정한 shim, 커밋 전 작업 트리):**
  - 갱신 2회, 저장, 평가 1회(500회)가 모두 exit 0으로 끝났다([학습](./results/20261208-verify-train/run_meta.json), [평가](./results/20261208-verify-eval/run_meta.json)). 갱신을 2회 돌린 것은 패치 7이 2회째 갱신부터 작동하기 때문이다. 성공률은 보지 않았고, 평가는 500회·10과제 행 수만 확인했다.
  - 호스트 RAM(MemTotal − MemAvailable, 2초 간격, [기록](./results/20261208-verify-mem.csv)): rollout 중 35–44 GiB, rollout→학습 전환 56.5 GiB(1회째)·57.8 GiB(2회째), 학습 중 51 GiB, 평가 중 54–58.3 GiB였다. Ray의 종료 임계는 59.3 GiB(62.43의 95%)다. 2026-12-07 본 실행은 같은 전환에서 60.65 GiB로 종료됐다.
  - 여유는 학습 약 1.5 GiB, 평가 약 1.0 GiB로 얇다. 컨테이너 밖에서 쓰인 양이 약 10.5 GiB였다(데스크톱 앱: Chrome 3.4, Zoom 1.6, Zotero 1.2 GiB 등). 평가는 바꾼 것이 없는데도 임계에 가깝다(환경 20개 × 약 2.0 GiB RSS).
  - 전환 순간의 프로세스별 RSS: 채널 8.2 GiB(궤적 2벌. 넘긴 뒤 학습 중에도 줄지 않았다), actor 5.1–7.1, rollout 3.9, 환경 8개 각 2.2 GiB([기록](./results/20261208-verify-mem.csv.top)).
  - GPU 메모리 최고(화면 1.6 GB 포함): 학습 24.3 GiB, 평가 29.4 GiB(32 GB 중).
  - 시간: 갱신 2회와 저장에 28.5분, 평가에 23분이 걸렸다. 위 일정(갱신 1회 약 15분, 평가 약 25분)과 맞는다.
- **대기열:** [`queue.sh`](./queue.sh)는 첫 실패에서 멈춘다. 정상 종료(exit 0)한 작업은 건너뛰므로, 고친 뒤 다시 띄우면 멈춘 곳부터 잇는다(2026-12-08 사용자 결정). [`memwatch.sh`](./memwatch.sh)가 호스트 RAM(Ray가 임계와 비교하는 MemTotal − MemAvailable)과 GPU 메모리를 10초마다 남긴다.
- **판정:** 판정에 쓰는 수와 P1–P3는 바꾸지 않았다. 판정 스크립트는 실패한 실행과 다시 돌린 실행이 같은 이름으로 함께 있으면 exit 0인 쪽을 읽는다. [t03 판정 절](../README.md#단계-1-결과별-다음-행동-결과-확인-전-기록-2026-12-07)의 입력 누락 규칙을 구현한 것이다.

## 시드 1 중단과 추가 수정 (2026-12-09)

- **경과:**
  - 2026-12-08 13:31에 시작한 대기열에서 시드 0 학습(`s0r2`, 14시간)과 평가 6회는 모두 exit 0으로 끝났다([학습](./results/20261208-s0r2/run_meta.json), [마지막 평가](./results/20261209-s0-u60/run_meta.json)).
  - 시드 1 학습(`s1r2`, 12-09 05:51 시작)은 갱신 30회째의 rollout→학습 전환(12:35)에서 Ray의 메모리 감시에 멈췄다. 호스트 RAM은 62.43 GiB 중 59.75 GiB였다.
  - Ray는 채널 프로세스(11.70 GB)를 종료했다. 그때 actor(`run_training`)는 14.35 GB였다. 감시 루프가 12:40에 드라이버를 멈췄고(exit 134), 대기열은 설계대로 그 자리에서 멈췄다([기록](./results/20261209-s1r2/run_meta.json)).
  - 체크포인트 10·20회가 `/data/runs/s1r2`에 남았다. 쓰지 않는다.
    - 2026-12-21 사용자 결정으로 지웠다. 실패하거나 점검만 한 실행(`s1r2`, `graddebug1`, `lr0`, `timing-train9`, `verify-train`, `verify2-train`)의 체크포인트 폴더만 지웠고 `metrics.log`·tensorboard는 볼륨에 남겼다.
- **여유를 잘못 본 점:**
  - 대기열의 `memwatch.sh`는 10초 간격이었다. 전환 89번의 표본 최고가 55.8 GiB여서 여유를 3.5 GiB 이상으로 보고했다.
  - Ray는 0.25초마다 잰다. 전환 순간의 최고치는 몇 초만 지속되어 10초 표본에 잡히지 않았다. 2초 간격이던 2026-12-08 확인 실행의 57.8 GiB(여유 약 1.5 GiB)가 실제에 가까웠다.
- **원인:**
  - 갱신마다 채널이 rollout 끝에 드는 양이 달랐다([기록](./results/queue-20261208-mem.csv.top)). 29회째에는 4.5 GiB였는데 30회째에는 7.8 GiB로 끝났다. 이전 갱신의 chunk 메모리가 glibc 안에 남은 채, 새 chunk는 그것을 다시 쓰지 않고 새 메모리를 받은 것으로 본다[추론].
  - 그 위에 채널이 chunk를 쌓은 궤적 1벌(3.79 GiB)을 더해 11.7 GiB가 됐다. actor는 받은 궤적, 재배열 사본, 섞은 사본 가운데 2벌을 함께 든다.
- **수정(2026-12-09 사용자 결정: 추가 수정과 실행 중 데스크톱 앱 닫기):** [`pyshim/sitecustomize.py`](./pyshim/sitecustomize.py) 항목 8–10. 모델이 받는 값과 갱신 순서는 그대로다.
  - 8: 1 MiB 이상의 할당은 mmap으로 받고 해제 즉시 OS에 돌려준다(`mallopt`). glibc 기본값은 임계가 32 MiB까지 올라간다. 2026-12-08에 `MALLOC_MMAP_THRESHOLD_`를 넣지 않은 것은 한 프로세스 안의 한 번 측정에서 차이가 없었기 때문이다. 갱신을 넘어 남는 메모리는 그 측정으로 재현되지 않았다.
  - 9: `Trajectory.from_steps`가 chunk를 한 개씩 쌓은 텐서에 복사하고, 복사한 chunk의 텐서는 바로 버린다. 채널이 궤적을 2벌 들지 않는다.
  - 10: actor가 `forward_inputs`를 받은 배치 그대로 두었다가, 학습 직전에 재배열과 섞기를 합친 순서로 제자리에서 옮긴다. 사본을 만들지 않는다. 그 사이에 `forward_inputs`를 읽는 곳(OPD, `recompute_logprobs`)은 이 설정에서 쓰지 않고, 읽으면 실행이 멈춘다.
- **GPU 없는 확인([`memcheck.py`](./memcheck.py), 갱신 1회 분량 `--steps 400`):**
  - 값: 패치 9의 궤적이 RLinf `from_steps`의 결과와 모든 필드에서 같다. 패치 10의 섞은 학습 배치가 같은 `shuffle_id`로 만든 RLinf의 배치와 모든 필드·순서에서 같다(시드 2개). 패치 10을 거치지 않은 배치를 넘기면 예외가 난다.
  - 메모리(단위: 궤적 1벌 3.79 GiB, 모두 항목 8 적용):

    | 단계 | RLinf 함수 | 패치 9·10 |
    |---|---|---|
    | 채널: 최고 | 2.00 | 1.05 |
    | actor: 받을 때 최고 | 1.94 | 0.95 |
    | actor: 학습 중 최고 | 1.92 | 0.95 |

- **GPU 확인 실행(2026-12-09, 항목 8–10, 커밋 전 작업 트리, 시드 1 설정):**
  - 갱신 3회, 저장, 평가 1회(500회)가 모두 exit 0으로 끝났다([학습](./results/20261209-verify2-train/run_meta.json), [평가](./results/20261209-verify2-eval/run_meta.json)). 갱신을 3회 돌린 것은 갱신을 넘어 채널 메모리가 남는지 보려는 것이다. 성공률은 보지 않았고, 평가는 500회·10과제 행 수만 확인했다.
  - 로그의 `[t03 pyshim]` 줄로 보면 항목 9는 채널 프로세스에서, 항목 10은 actor 프로세스에서 작동했고 두 곳 모두 mmap 임계 설정이 성공했다. 평가는 두 함수를 쓰지 않으므로 항목 8만 걸린다.
  - 호스트 RAM(1초 간격, [기록](./results/20261209-verify2-mem.csv)):
    - 시작 전(컨테이너 밖) 7.5 GiB, rollout 중 29–38 GiB였다.
    - 학습 중 최고는 43.6·43.1·42.9 GiB(1·2·3회째)이고, 마지막 저장 때 44.6 GiB였다. 전환 순간에 따로 튀는 최고치는 없었다.
    - 평가 최고는 53.4 GiB였다.
  - 2026-12-08 확인 실행과 비교: 시작 전 값을 컨테이너 밖 사용량으로 빼면, 학습 최고는 약 47.3 GiB(57.8 − 10.5)에서 약 37.1 GiB(44.6 − 7.5)로 약 10 GiB 줄었다. 앱 사용량은 실행 중에도 변하므로 근사다[추론].
  - Ray 임계(59.3 GiB)까지 이 실행의 여유는 학습 약 14.7 GiB, 평가 약 5.9 GiB로, 이제 평가가 가장 얇다. 평가는 바꾼 것이 없다. 이전 평가 최고는 2026-12-08 확인 실행 58.3 GiB, 시드 0 평가 6회 52.2–52.7 GiB(10초 간격)였다.
  - 프로세스별 RSS(5초 간격, 상위 8개, [기록](./results/20261209-verify2-mem.csv.top)):
    - 채널은 rollout 끝으로 가며 chunk가 들어와 4.2–4.4 GiB까지 오른다. 학습 중에는 4.7 GiB(1·2·3회째 4.73·4.72·4.69)이고, 다음 rollout이 시작되면 상위 8개(약 2.2 GiB) 아래로 내려간다. 2026-12-08에는 8.2 GiB(궤적 2벌)였고 학습 중에도 줄지 않았다.
    - actor는 학습 중 6.9 GiB(기본 약 3.0 + 궤적 1벌), rollout 중 3.0 GiB였다.
    - s1r2가 멈출 때 Ray가 보고한 값은 채널 11.70 GB, actor 14.35 GB였다.
    - 갱신 3회로는 채널의 잔류가 갱신마다 달라지는 일(s1r2 30회째)을 배제하지 못한다. 본 실행의 2초 기록으로 계속 본다.
  - GPU 메모리 최고(화면 포함, 32 GB 중):
    - 학습 24.5 GiB, 평가 31.0 GiB였다.
    - 평가의 31.0 GiB는 14:35–14:38의 약 3분뿐이고, 그 밖에는 29.1–29.5 GiB였다. 2026-12-08 확인 실행과 시드 0 평가 6회는 28.9–29.4 GiB였다.
    - 기록에는 GPU 전체 사용량만 있어 그 3분의 증가가 어느 프로세스에서 왔는지 모른다.
  - 시간: 갱신 3회와 저장에 45.3분(갱신당 약 15분, 시드 0은 약 14.0분), 평가에 26.5분(시드 0 평가 6회는 22.9–23.1분)이 걸렸다.
    - 평가에 걸리는 수정은 항목 8뿐이라 그것이 원인일 수 있다[추론]. 그러나 한 번의 실행으로는 호스트의 다른 부하와 구분하지 못한다.
    - 이 속도면 남은 두 시드는 시드당 약 17.5시간 걸린다(시드 0은 약 16.3시간).
- **시드 1 재실행(2026-12-09 사용자 결정):** 새 이름 `s1r3`로 처음부터 60회를 돌린다. 시드 0·2와 절차가 같다.
- **시드 0:** 다시 돌리지 않는다. 시드 0은 항목 8–10 없이 돌았지만, 항목 8–10은 메모리 배치만 바꾸고 값은 바꾸지 않는다(위 확인).
- **대기열:** `memwatch.sh`를 2초 간격으로 바꿨다(프로세스 목록은 1분마다).
- **판정:** 판정에 쓰는 수와 P1–P3는 바꾸지 않았다.
- **재시작(2026-12-09 15:14, 커밋 `e4e31e6b`):**
  - 패치: 항목 1–10이 모두 걸린 상태로 돈다. 학습 로그로 보면 항목 9는 채널에서, 항목 10은 actor에서 작동했고 mmap 임계 설정이 성공했다.
  - 근거가 된 확인 실행(위 GPU 확인 실행): 호스트 RAM 최고는 학습 44.6 GiB(저장 때), 평가 53.4 GiB였다. Ray 임계는 59.3 GiB이고, 시작 전 사용량은 7.5 GiB였다.
  - 대기열은 15:14:04에 시작했다.
    - 시드 0의 학습과 평가 6회는 exit 0 기록이 있어 건너뛰었다.
    - 순서는 `s1r3` 학습 → 평가 6회 → `s2r2` 학습 → 평가 6회다.
    - 메모리는 `results/queue-20261209-mem.csv`에 2초 간격으로 남는다.
  - 데스크톱 앱은 다 닫지 못했다(2026-12-09 사용자). 시작 때 호스트 RAM은 6.6 GiB로, 확인 실행 시작 전(7.5 GiB)보다 낮았다.
  - 첫 1시간(16:14까지, rollout→학습 전환 4회):
    - 오류 줄은 0개였다.
    - 최고치는 호스트 RAM 42.7 GiB, GPU 23.8 GiB였다.
    - 채널 RSS는 갱신마다 약 2.2 GiB에서 4.7 GiB로 올랐다가 다시 내려갔다. 갱신을 넘어 남지 않았다.
  - 예상 종료:
    - 전환 간격은 약 14.7분(15:24·15:39·15:53·16:08)이고, 평가 1회는 23–26.5분으로 잡았다.
    - `s1r3`: 학습 12-10 06시 무렵, 평가 6회 08시 반 무렵.
    - `s2r2`: 학습 12-10 23시 무렵, 마지막 평가 12-11 02시 무렵.

<a id="cleanup-20261223"></a>

## 정리 기록 (2026-12-23, 사용자 승인)

t03을 park한 뒤 아래를 지웠다. 볼륨 `t03-smoke-data`는 140.4 GB에서 43.8 GB가 됐다. 지우기 전에 대상이 목록과 같은지, 그 안에 가중치와 이어하기용 저장본 말고 다른 파일이 없는지 확인했다. 판정, 지표, 로그, `metrics.log`, tensorboard는 그대로다.

| 지운 것 (`t03-smoke-data`의 `runs/` 아래) | 크기 | 다시 만드는 비용 |
|---|---|---|
| 단계 1′ `s0r2`·`s1r3`·`s2r2`: 갱신 10–50 체크포인트 15개 | 53.9 GB | 세 시드 43.8 GPU-시간 |
| 단계 1′ 같은 실행: 갱신 60의 `dcp_checkpoint` 3개 | 6.1 GB | 위와 같음 |
| 재시험 `rt-s0r2`·`rt-s1`·`rt-s2`: 갱신 10–50의 `dcp_checkpoint` 15개 | 30.6 GB | 세 시드 52.0 GPU-시간 |
| (b) `rt-ups100-s0`: 갱신 10 체크포인트, 갱신 20의 `dcp_checkpoint` | 5.6 GB | 12.8 GPU-시간 |
| 시간·메모리 점검 실행의 mp4 108개 | 0.3 GB | 필요 없음 |

- 저장소에서는 추적하지 않던 `smoke/shim/`(초기 flash_attn 우회 파일 하나, `pyshim/`이 대신함)과 `analysis/__pycache__/`를 지웠다.
- `dcp_checkpoint`에는 모델, optimizer, 학습률 스케줄러, 난수 상태가 들어 있었다. 그래서 지운 실행은 이어서 학습할 수 없다. 평가는 `full_weights.pt`만 쓴다.
- **남긴 것:**
  - 단계 1′ 갱신 60의 `full_weights.pt` 3개
  - 재시험 갱신 10–50의 `full_weights.pt` 15개와 갱신 60 체크포인트 전체 3개
  - (b) 갱신 20의 `full_weights.pt`
  - 출발점 가중치(`models/`), RLinf 소스, 볼륨 `t03-liberoplus-assets`
- 같은 시드로 다시 학습해도 같은 가중치가 나온다는 보장은 없다 [추론].
