# (b) t03 갱신/표본 비율 — 갱신당 optimizer step 20 → 100 (사전 기록)

상태: **사전 기록 (2026-12-21, 결과 확인 전).** 같은 날 결과 전에 한 번 고쳤다(batch 64 → `update_epoch` 10, 아래 [조건](#조건)). t03의 다음 실험이다. Tier 1 점검의 (b)이고, 결과는 [블라인드 스팟 LOG](../../../../01_paper/research/blindspots/LOG.md)의 2026-12-21 행에서 "오름"·"평평"을 정하는 데 쓴다(사용자 결정). 공식 규모 재현(a)은 하지 않는다. 이 기록을 고칠 때는 날짜와 이유를 덧붙인다.

## 왜

- 재시험은 5행(이득·붕괴 없음)이었다([판정](../retest/judgement-20261221.md)).
- 로그 점검 [관측 로그]: 갱신 1회의 정책 이동은 작았다(KL 약 0.0016, clip 1% 미만).
- 공식 설정은 갱신당 optimizer step이 100회인데, 재시험은 20회였다([설정 차이](../retest/README.md#결과-2026-12-21)).
- 공식 결과 곡선은 66회 갱신이다. 재시험이 쓴 표본은 그 곡선의 step 15에 해당한다.
- 묻는 것: 표본 하나에 계산을 더 쓰면(표본당 학습 2회 → 10회, 갱신당 optimizer step 20 → 100) 적은 예산 안에서 BC 위로 오르는가.
  - 2026-12-21, 결과 전에 사용자 결정으로 고쳤다. 처음 기록은 "같은 표본에서 갱신당 optimizer step만 늘리면"이었다.

## 조건

- **T (새로 학습):** [재시험](../retest/README.md)과 같은 설정에서 다음 두 가지만 바꾼다.
  - `algorithm.update_epoch=10` (2에서). `global_batch_size` 320과 micro batch 16은 그대로라 갱신당 optimizer step이 3,200 ÷ 320 × 10 = 100이 된다. 표본 하나를 10번 학습한다(C와 공식은 2번).
  - 갱신 20회(`runner.max_steps=20`), 저장 간격 10.
  - 나머지는 그대로다: LIBERO-Plus 2,402개 과제, `LP_INITSTATE=1`, 350 step, 갱신당 128 에피소드(group 8 × 16), 학습률 5×10⁻⁶, `filter_rewards` [0.1, 0.9], clip 0.2/0.28, kl_beta 0.
  - **수정 (2026-12-21, 결과 전, 사용자 결정): `global_batch_size` 64 → `update_epoch` 10.**
    - 처음 기록(커밋 `bf83d329`)은 batch를 64로 줄이고 `update_epoch` 2를 그대로 두었다. 그러면 표본 하나를 학습하는 횟수는 그대로이고, 작은 batch로 더 자주 갱신할 뿐이다.
    - (b)가 묻는 것은 "표본 하나에 계산을 더 쓰면 오르는가"이므로 `update_epoch`를 늘린다.
    - 공식 설정 [관측 코드]: RLinf `2348ece3`의 `examples/embodiment/config/libero_spatial_grpo_evo1.yaml`은 `update_epoch` 2, `global_batch_size` 256, micro batch 16이다. Docker 볼륨 사본과 SHA256이 같다(`d88278a0…`).
      - 공식의 갱신당 100 step은 갱신당 표본이 4배(512 에피소드 × 25 chunk = 12,800)라서 나온다.
      - 그래서 T는 공식과 step 수가 같고 batch 크기도 비슷하지만(320 대 256), 표본 재사용은 공식의 5배다. 공식 설정에 없는 조건이다.
    - 처음 기록의 비용 줄(학습 약 26분)은 처음부터 `update_epoch` 10 기준이었다. batch 64와는 맞지 않았고, 이 수정으로 맞게 됐다.
- **C (대조):** 재시험 시드 0(`rt-s0r2`)의 갱신 20 체크포인트를 쓴다. 갱신당 20 step이고, 이미 있다.
- **시드:** 0. 첫 시드라서 골랐다.
  - 어느 갱신 20 결과도 보기 전에 정했다.
  - `s0r2`의 갱신 60 평가가 세 시드 중 가장 낮았다는 것(A 대비 −12.5%p)은 알고 있다.
- **평가:** T와 C의 갱신 20 체크포인트를 재시험과 같게 한 번씩 평가한다(2,402개 과제, trial 0, 350 step). A(0.674)도 비교에 쓴다.
- **예산:** 20 × 128 = 2,560 에피소드로, 원 과제당 약 9만 step이다(기준 5 상호작용 예산의 약 1.2배, [TODO](../../../TODO.md)).
- **명령(이 폴더 밖의 재시험 스크립트 그대로, 결과는 `../retest/results/`):**
  - 학습: `../retest/run.sh train ups100-s0 runner.max_steps=20 runner.save_interval=10 env.train.seed=0 actor.seed=0 algorithm.update_epoch=10`
  - 평가: `../retest/run.sh eval ups100-s0-u20 runner.ckpt_path=/data/runs/rt-ups100-s0/libero_spatial_grpo_evo1/checkpoints/global_step_20/actor/model_state_dict/full_weights.pt`
  - 대조 평가: `../retest/run.sh eval s0-u20 runner.ckpt_path=/data/runs/rt-s0r2/libero_spatial_grpo_evo1/checkpoints/global_step_20/actor/model_state_dict/full_weights.pt`
- **실행 전 확인 (CPU):**
  - `retest/inside.sh`가 넣는 설정(`actor.global_batch_size=320` 등)과 함께 위 덧붙임이 적용되는지 설정 풀이(`--cfg job`)로 본다.
  - 적용되지 않으면 스크립트를 고치고, 그 사실을 여기에 적은 뒤 커밋한다.
  - **결과 (2026-12-21, 수정 뒤) [관측 실행]: 적용됨.** `../retest/run.sh cpucheck ue10-cfg`에 학습과 같은 덧붙임을 줬다([설정](../retest/results/20261221-ue10-cfg/config_resolved.yaml)).
    - 풀린 설정은 `update_epoch` 10, `actor.global_batch_size` 320, `micro_batch_size` 16, `runner.max_steps` 20, `save_interval` 10이었다.
    - 재시험 시드 0(`s0r2`)의 풀린 설정과 다른 줄은 실행 경로 말고 `update_epoch`(2 → 10)와 `max_steps`(60 → 20) 두 줄뿐이었다.
    - 같은 실행의 group 확인(check1)도 통과했다.
  - 수정 전 batch 64 설정의 확인(`cpucheck ups100-cfg`, [설정](../retest/results/20261221-ups100-cfg/config_resolved.yaml))도 적용·통과였다. 기록으로만 남긴다.
- **비용 [추론]:**
  - 학습: rollout 약 12.5분 + 학습 약 26분(지금의 약 5배)으로 갱신당 약 39분, 20회면 약 13 GPU-시간이다.
    - 근거 [관측 로그]: 재시험 시드 0의 60회 갱신은 평균 17.8분이었다. 그중 학습(`actor_training`)이 5.4분(316–325초), rollout이 12.4분이다.
  - 평가: 2회 × 3.6 = 7.2 GPU-시간이다.
  - 합계 약 20 GPU-시간이다. RAM은 재시험과 같은 구성이라 학습 최고 약 45 GiB, 평가 최고 약 52–55 GiB로 본다.
- **순서:** GPU는 t05 단계 R → (c) 평가 → 이 실험이다. [chain.sh](./chain.sh)가 위 명령을 이 순서로 띄우고, 로그는 `results/chain-<날짜>.txt`에 남긴다.
  - **RAM 확인 (2026-12-21 사용자 결정):** 작업마다 시작 전에 호스트 RAM 사용량과 GPU를 본다. 학습은 16.0 GiB 이하, 평가는 8.5 GiB 이하이고 다른 GPU 프로세스가 없을 때만 시작한다(1분 간격 3회 연속). 아니면 기다리며, 10분마다 로그를 남기고 1시간마다 데스크톱 알림을 띄운다.
  - 기준은 사용자 경고선 57 GiB에서 지난 실행이 시작 때보다 RAM을 가장 많이 올린 값을 뺐다. 학습은 재시험 3회 중 최대 40.2 GiB, 평가는 14회 중 최대 48.2 GiB다.
  - 작업 중에는 2초마다 재고, 57 GiB를 넘으면 로그와 알림을 남긴다. 다른 프로그램은 멈추지 않는다.
  - 작업이 실패하면 연쇄를 멈추고 알린다. 다음은 사용자가 정한다.
  - **중단 기록 (2026-12-22):**
    - 01:00: 연쇄가 t05 종료 확인을 잘못해 멈췄다. 고쳐서 09:39에 다시 띄웠다(`4325829e`).
    - 11:49: 학습이 갱신 2회 뒤 밖에서 종료됐다(exit 143, 1.31 GPU-시간, [기록](../retest/results/20261222-ups100-s0-try1/run_meta.json)). 호스트의 `apt upgrade`가 Docker를 업데이트하며 재시작했다. RAM 최고는 43.2 GiB로 원인이 아니다.
    - 체크포인트가 없어(저장 간격 10) 같은 설정·시드로 처음부터 다시 돌린다. 멈춘 실행은 이름에 `-try1`을 붙여 남기고, 판정과 clip 기록에 쓰지 않는다. 조건과 판정 기준은 바꾸지 않는다.
    - `chain.sh`에 (b)부터 시작하는 선택지(둘째 인자 `b`)를 넣었다. (c)는 이미 판정이 끝났다.

## 예측 [추론]

- T의 갱신당 KL이 재시험 시드 0의 갱신 1–20보다 크다(약 5배).
- T의 학습 rollout 성공률이 갱신 1–20 동안 재시험 시드 0보다 더 오른다.
- T − C > 0이다.

## 판정 (집계 성공률, 2,402개 과제)

| 결과 | 조건 |
|---|---|
| **오름** | T − A ≥ +5%p, T − C ≥ +5%p, T에서 원 과제 붕괴 없음 |
| **평평** | \|T − A\| < 5%p이고 \|T − C\| < 5%p |
| **상대 상승** | T − C ≥ +5%p이지만 T − A < +5%p. 오름으로 세지 않는다. |
| **하락** | T − A ≤ −5%p이거나 T에서 원 과제 붕괴 |
| 그 밖 | 기록하고, 사용자가 정한다. |

- 원 과제 붕괴는 재시험 P2′와 같은 규칙이다(A 대비 절반 미만이고 3σ_u 이상 하락, σ_u는 A·B로 잰 값).
- **5%p의 근거:** 재시험 P1′과 같은 값이다.
  - A와 B로 잰 실행 사이 흔들림은 집계 σ 0.84%p라, 5%p는 그 약 6배다.
  - 다만 갱신 60에서 시드 사이 차이는 −12.5 대 −0.3%p로 컸다. 시드 하나로는 시드 효과를 가를 수 없다.
- **판정 스크립트 (2026-12-21, (b) 실행 전):** [judge.py](./judge.py). 재시험 `judge.py`의 과제표·단위·붕괴 규칙을 그대로 불러 쓴다.
  - 위 표의 행이 겹치는 경우(예: 평평하지만 원 과제가 붕괴)를 결과 전에 정했다. 하락 → 오름 → 평평 → 상대 상승 → 그 밖 순서로 본다. 붕괴는 재시험 P2′처럼 실패로 다룬다.
  - 가짜 데이터로만 시험했다.
- **보조(판정 아님):**
  - 갱신별 학습 rollout 성공률, KL, 기울기 크기, clip 비율을 T와 재시험 시드 0의 갱신 1–20에서 비교한다(`../retest/log_check.py`와 같은 추출).
  - 원 과제별 T − C
  - **clip 비율 기록 (2026-12-21 사용자 결정, (b) 결과 전):** 늘린 계산이 clip에 막혔는지 가르는 데 쓴다. **판정에는 쓰지 않는다.**
    - 무엇 [관측 코드]: RLinf `actor/clip_fraction`이다. 행동 차원 단위 원소 가운데 clip된 쪽이 손실로 뽑혀 그 원소의 기울기가 0이 된 몫이다(RLinf `2348ece3` `rlinf/algorithms/losses.py` `compute_ppo_actor_loss`, 265·301행).
    - 갱신마다 값 하나만 남는다. 그 갱신 안의 모든 epoch·micro batch의 평균이다(T는 2,000개, C는 400개. `rlinf/workers/actor/embodied_fsdp_actor_worker.py` 627–675행).
    - 한계: epoch별 값은 남지 않는다. T의 뒤쪽 epoch에서 clip이 커져도 앞쪽 epoch와 평균되어 작게 보인다.
    - 기록: [clip_log.py](./clip_log.py)가 T 학습이 끝난 직후 T(갱신 1–20)와 C(`s0r2` 갱신 1–20)의 갱신별 clip 비율·KL·`ratio_abs`·기울기 크기·rollout 성공률을 `results/clip-per-update.csv`·`.md`에 적는다. [chain.sh](./chain.sh)가 학습 다음에 자동으로 돌린다. 재시험의 `log_check.py`는 고치지 않고 불러 쓴다(갱신 수 60 고정만 넓힘).
    - 판정 결과와 함께 보고한다.
- **LOG 갈림길과의 관계:**
  - "오름"이면 기준 5를 표본 효율 쪽으로 다시 정의하는 근거다.
  - "평평"이면 (c)의 결과와 함께 본다.
  - 시드가 하나라 어느 경우든 탐색 근거이고, 다음 단계(시드 추가 등)는 사용자가 정한다.
- **주장 범위:** Evo-1, 동결 VLM, LIBERO-Plus Spatial(복원 경로, 350 step), 갱신당 128 에피소드, 갱신 20회, 시드 1개, 학습 분포 안의 성공률까지다.
