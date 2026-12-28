# t06 smoke — 0단계와 1단계: 과제 하나에서 세 모델이 도는가, 평가 조건이 같은가

[t06 카드](../README.md)의 0단계와 1단계 코드와 기록이다. [1단계](#1단계)는 맨 아래에 있다. 과제는 `G1WholebodyLocomotionPickBetweenTablesTeleop-v0` 하나다. 판정과 전제 확인의 결론은 카드에 있고, 여기에는 환경, 명령, 측정값을 둔다. 성공률은 해석하지 않는다.

## 환경

| 항목 | 판본 |
|---|---|
| 시뮬레이터 | 공식 이미지 `simple:20261027`(`sha256:1b573e9e`…, Isaac Sim 6.2, MuJoCo 3.12) + SIMPLE 브랜치 `isaacsim-6.2-mujoco-3.12` 커밋 `cb29f05` |
| Ψ0·ACT 서버 | `psi:sm120`(`sha256:930b6fd2`…, 공식 `psi0:latest`에 PyTorch 2.7.0 cu128을 넣은 로컬 이미지) + Psi0 커밋 `e449f77` |
| π0.5 서버 | `t06-openpi:0.1`(`Dockerfile.openpi`). 공식 설명과 다른 점 넷은 파일 머리와 주석에 있다. |
| 장비 | RTX 5090 32,607 MiB, 드라이버 580.196.11, RAM 62 GB. 바탕 화면이 GPU 메모리 1.2~1.6 GB를 쓴다. |
| 자료 | 공식 Hugging Face 저장소에서 커밋을 고정해 새로 받았다(`fetch.py`). 판본과 SHA256은 volume `t06-official`의 `manifest.json`, 에셋은 `USC-PSI-Lab/SIMPLE`(2026-12-24 받음, sha `3c794f21`). |

## 가중치 출처

| 모델 | 위치(`USC-PSI-Lab/psi-model`, 커밋 `ebb4129d`) | 출처 | 학습 시연 |
|---|---|---|---|
| Ψ0 | `psi0/simple-checkpoints/…b64.gpus4.2604081126`, step 40000 | 공식(SIMPLE·Ψ0 저자 조직) | [관측] 4월판. 저장된 정규화 값 136개가 4월판과 모두 같고, 지금 판과는 13개가 다르다. |
| ACT | `act/act-g1-simple/…b128.gpus4.2604150549`, step 40000 | 공식 | [관측] 4월판. 위와 같은 값이다. |
| π0.5 | `openpi-05/G1WholebodyLocomotionPickBetweenTablesTeleop-v0/40000` | 공식(원래 openpi 팀의 배포가 아니라 SIMPLE 저자가 미세조정한 것) | [추론] 4월판. 2026-04-12에 올라왔다. 정규화 값이 함께 배포되지 않아 4월판 시연에서 공식 스크립트로 만들어 썼고, 1단계에서 [이 값이 더 잘 맞는 것을 확인했다](#1단계). |

4월판(2026-04-08)과 지금 판(2026-11-12)은 시연 99개의 행동과 상태가 행 단위로 같다. 지금 판은 시연마다 끝에 50행이나 100행이 더 붙었다(`compare_demos.py`). 6월·8월판의 행동과 상태는 4월판과 같다.

## 측정 (L2 장면 0~4, 모델마다 5회, 2026-12-24)

| 모델 | 최대 GPU 메모리(전체) | 시뮬레이터를 켜기 전 | 에피소드당 시간 | 속도 | 화면 렌더링 | 종료 |
|---|---:|---:|---:|---:|---|---|
| Ψ0 | 16,187 MiB | 7,816 MiB | 16~32초 | 38 step/s | 정책이 화면을 쓰는 step만 | 정상 |
| π0.5 | 17,462 MiB | 8,887 MiB | 171~547초 | 3.6 → 2.2 step/s | 매 step | 정상 |
| ACT | 9,622 MiB | 2,423 MiB | 215~445초 | 4.4 → 2.4 step/s | 매 step | 정상 |

- 메모리는 1초 간격 표본이고 바탕 화면이 쓰는 양을 포함한다. 시간은 정책이 움직이기 시작한 뒤부터이며, 시뮬레이터를 켜는 데 매번 약 3분 20초가 더 든다.
- 렌더링 방식은 저자의 실행 스크립트를 따랐다. "쓰는 step만"은 Ψ0에만 구현되어 있다. 그래서 시간 차이는 모델 속도 차이가 아니다.
- 한 번에 여러 에피소드를 돌리면 갈수록 느려진다. 원인은 찾지 않았다. 그래서 시연 재생은 5회씩 나눴다.
- [관측 코드] 평가에서 하위 제어기는 실제 시계로 목표를 보간한다(`sonic_decoupled_wbc_agent.py`, 세 정책의 agent). 38 step/s와 2~4 step/s에서는 같은 행동이 다르게 실행될 수 있다. 모델을 비교하기 전에 조건을 맞춰야 한다. 시연 재생은 시뮬레이션 시계를 써서 영향이 없다. [1단계](#1단계)에서 맞췄다.

## 시연 재생 (지금 판 시연 0~19, 성공 기준 0.4)

**20회 중 18회 성공**(95% Wilson 구간 70~97%). 최대 GPU 메모리는 8,959 MiB, 5회 묶음마다 22~28분이다.

- 성공 판정 [관측 코드]: 상자가 바구니에 닿고, 두 중심이 x·y로 12 cm 안에 있고, 손이 상자에서 떨어진 상태가 제어 10 step(0.2초) 이어진다. 기준값은 0.4지만 `env.step`이 보상을 두 번 계산해 step마다 0.04씩 쌓인다(2026-12-25 정정: 처음에는 0.4초로 적었다). 상자가 바구니 안에 들어갔는지는 따로 보지 않는다.
- 실패한 시연은 7번과 18번이다. 영상에서 7번은 상자가 바구니 테두리에 걸친 채 손에 닿아 있고, 18번은 놓을 때 바닥으로 떨어진다. 둘 다 마지막 놓기에서 갈렸다.
- 시연마다 한 번씩만 재생했다. 다시 재생해도 같은 결과인지는 0번(두 번 모두 589 step에서 성공)만 확인했다.

## L2 장면

- `inspect_scenes.py`: L0·L1은 시연 0~9와 목표 물체·상자 위치가 같다. L2와 hard는 각각 새 위치 10개다. 과거 배포판까지 합치면 이 과제의 새 위치는 30개다.
- `make_l2_scenes.py`: 저자의 배치 함수를 시드를 정해 불러 L2 장면 60개를 만들었다. 모두 서로 다르고, 다시 불러와도 위치가 같다. 저자의 생성기(`dr_decoupled_wbc`)는 이미지에 `meshcat_shapes`가 없어 시작하지 못했다(`results/20261224-scenes-gen12`).
- 만든 장면을 시뮬레이터에서 정책으로 돌려 보지는 않았다.

## 명령

```sh
# 1. 받기(네트워크만): volume t06-official
docker run --rm --mount type=volume,src=t06-official,dst=/official --mount type=bind,src=$PWD,dst=/smoke,readonly \
  --entrypoint /workspace/.venv-psi/bin/python psi:sm120 -I /smoke/fetch.py /official
# 2. 소스, 에셋, processor, π0.5 정규화 값
bash prepare.sh <SIMPLE cb29f05> <Psi0 e449f77>
# 3. π0.5 이미지(빌드 폴더는 Psi0 e449f77의 사본)
docker build -f Dockerfile.openpi -t t06-openpi:0.1 <Psi0 e449f77>
# 4. 한 번에 하나씩
setsid bash chain.sh main "psi0 run5 dr-level-2 0 5" "pi05 run5 dr-level-2 0 5" "act run5 dr-level-2 0 5" "replay demo00 2026-11-12 0 5"
```

실행마다 `results/<날짜>-<종류>-<이름>/`에 `run_meta.json`, `mem.csv`, 로그가 남는다. 영상은 Git에 넣지 않는다.

<a id="1단계"></a>

## 1단계 (2026-12-24 ~ 2026-12-25)

환경은 0단계와 같다. 기준과 판정은 [카드](../README.md#1단계-결과-2026-12-26)에 있다. 저자 코드는 읽기 전용으로 두고 `sim_eval.py`가 밖에서 세 가지를 바꾼다.

1. **시계:** 세 정책의 agent가 `time.monotonic()` 대신 MuJoCo 시간을 읽는다. 제어 한 step은 0.02초(물리 0.005초 × 4)이고, 저자의 재생 agent와 같은 비율이다. 실제 시간에 맞추려고 쉬는 부분은 뺐다.
2. **렌더링:** Ψ0에만 있던 "행동이 다 떨어졌을 때만 렌더링" 규칙을 π0.5와 ACT에도 준다. 정책이 화면을 읽는 간격은 Ψ0 24 step, π0.5 30 step, ACT 100 step이다.
3. **렌더 반복 수:** 건너뛴 뒤의 화면을 건너뛴 step 수만큼(최소 32회) 반복해 그린다. 저자 기본값은 1회다.

| 확인 | 결과 | 파일 |
|---|---|---|
| 시연 20개 재생 | 빠르게 약 38 step/s, 느리게 약 3.6 step/s. 성공 18회씩, 궤적 20개 모두 일치 | `results/stage1/replay20.json` |
| π0.5 정규화 값 비교 | 제3자 저장소의 값 = 4월판 값 = 0단계에서 쓴 값 | `results/stage1/pi05_stats.json` |
| 공식 π0.5 가중치로 시연 행동 예측 | 4월판 0.248, 4월판을 openpi 방식으로 다시 계산한 값 0.295, 지금 판 0.341(행동 표준편차 단위) | `results/stage1/pi05_fit.json` |
| 점수 재현 150회 | 카드의 표. 우리 기록과 저자 코드의 성공 표시가 150회 모두 같다 | `results/stage1/scores.json` |
| 같은 장면의 첫 화면 비교 | 30개 장면 × 5조건, 다른 것 없음 | 위와 같음 |
| 후보 과제 조사 | 카드의 표 | `results/stage1/candidates.json` |

- 1단계 전체 27회 실행에 GPU 5.8시간. 최대 GPU 메모리는 Ψ0 16.8 GB, π0.5 16.7 GB, ACT 9.5 GB다. 속도는 Ψ0 34, π0.5 43, ACT 52 step/s다(중앙값).
- **화면 이상 하나:** 시연 9번의 느린 재생에서 유리 탁자가 화면에 나오지 않았다. 원래 시연 영상, 0단계 재생, 빠른 재생에는 나온다. 원인은 찾지 않았다. 시연 재생은 화면을 쓰지 않아 판정에는 영향이 없고, 점수 실행의 첫 화면 150장에는 이런 일이 없다.
- `try`가 붙은 실행은 시험이라 점수에 넣지 않는다. `chain_s1check_failed_env*.txt`는 π0.5 확인 스크립트의 환경 설정이 틀려 시작하지 못한 기록이다.

```sh
setsid -f bash stage1.sh          # 정규화 확인, 재생, 판정, 점수 재현을 차례로. 판정에 실패하면 멈춘다
docker run --rm --network none --mount type=bind,src=$PWD,dst=/smoke,readonly --mount type=volume,src=t06-runs,dst=/runs,readonly \
  --mount type=bind,src=<출력 폴더>,dst=/o --entrypoint /workspace/.venv-psi/bin/python psi:sm120 -I /smoke/summarize_scores.py /smoke/results /runs /o/scores.json
```

<a id="시작-위치"></a>

## 시작 위치와 후보 과제 (2026-12-26)

계획과 판정은 [카드](../README.md#시작-위치)에 있다. 위치는 정책이 움직이기 시작할 때 로봇 골반의 x·y다.

| 놓는 방식과 위치 (시연 0~2번) | 4월판 설정과의 차이 | 지금 판 설정과의 차이 | 4월판 시연 영상 첫 화면과의 어긋남(중앙값) |
|---|---:|---:|---:|
| 지금 방식, 지금 판 위치(`20261225-demo-fast00`) | −6.13 cm | −0.06 cm | 0.4~0.7픽셀(시연 0~19번 모두 0.4~0.9) |
| 옛 방식, 4월판 위치(`20261226-demo-oldspawn`) | −6.14 cm | −0.07 cm | 0.6~0.8픽셀 |
| 지금 방식, 4월판 위치(`20261226-demo-tryapr`, 0~1번) | −0.06 cm | +6.01 cm | 11.6픽셀, 0.5픽셀 |

- 옛 방식은 `22c06f2` 전의 다리·허리 초기값(모두 0)과 발 높이 맞춤 없음을 지금 코드에서 되살린 것이다(`sim_eval.py --old-spawn`). 옛 코드 전체를 돌린 것은 아니다.
- 마지막 줄의 시연 1번은 탁자가 물결무늬 유리라 특징점이 배경에 몰린다. 상위 10% 어긋남은 4.1픽셀이다(지금 위치에서는 1.1픽셀).
- `oldspawn`의 시연 3개는 모두 실패로 끝났다. 4월판 시연에는 끝에 붙은 50~100행이 없어 성공 판정 전에 행동이 끝난다. 재생 성공률로 읽지 않는다.
- **종료 코드 주의:** 시뮬레이터는 중간에 죽어도 0으로 끝난다(`20261226-demo-oldspawn_failed`, `20261226-demo-tryfaucet`). 그래서 `run.sh`가 끝난 에피소드 수를 세고, 모자라면 92로 끝낸다. 1단계 실행은 에피소드 수를 모두 확인했다.
- 후보 과제의 방 데이터(HSSD)는 처음 쓸 때 저자 코드가 내려받는다. 미리 받아 두었다.

<a id="시작-위치-결과"></a>

**결과.** 판정은 [카드](../README.md#시작-위치)에 있다. 장면별 값은 `results/stage1b/start.json`이다.

| 반복(서버 시드) | 지금 시작 위치 | 약 6 cm 앞 |
|---|---:|---:|
| 1 (42) | 23/30 | 9/30 |
| 2 (43) | 21/30 | 14/30 |
| 3 (44) | 17/30 | 13/30 |

- 판정에 쓰지 않는 묶음 부트스트랩 95% 구간은 −45.2~−10.7%p다. 3회의 결과가 갈린 장면은 지금 위치 17개, 앞쪽 16개다.
- 정책이 시작할 때의 로봇 위치는 180회 모두 계획한 위치와 0.5 cm 안이다. 성공 여부는 240회 모두 저자 코드의 기록과 같다.
- **상자가 미리 넘어진 장면**(`object_start.py`, `results/stage1b/object_start.json`): 상자는 기록 2~4번째 step(0.1초 안)부터 움직인다. 정책은 122번째 step에 시작한다. 시연 1번은 같은 위치에 옛 방식으로 놓으면(`20261226-demo-oldspawn`) 넘어지지 않고, 지금 방식으로 놓으면(`20261226-demo-tryapr`) 넘어진다. 나머지 장면은 옛 방식으로 확인하지 않았다.
- **첫 화면**(`results/stage1b/first_images.json`): 수치 표시에 걸린 화면은 없다. Ψ0는 3회 중앙값과의 차이가 1.0 이하, 재생은 시연 영상과의 차이가 수도꼭지 10.3~24.9, 상자 안기 6.5~13.1, 쓰레기통 4.0~9.4다. 240장을 모두 눈으로 봤고, 수도꼭지와 쓰레기통은 화면 위쪽 끝의 물체를 시연 영상과 나란히 놓고 봤다.
- GPU 사용은 Ψ0 3.7시간, 재생 0.7시간이다.

**두 번째 모델 조사**(2026-12-26, 파일 목록과 정규화 값만 확인, 실행 안 함) [외부]

- 공식 저장소(USC-PSI-Lab/psi-model)에는 세 과제의 Ψ0만 있다. ACT, π0.5, DP, GR00T 등 다른 모델은 없다.
- [ErvinZzz/simple-baselines-finetuned](https://huggingface.co/ErvinZzz/simple-baselines-finetuned)(`00dd4b77`, 라이선스 other)에는 OpenTrashCan만 있다. `pi05/OTC`(7.47 GB)의 정규화 값 444개가 공식 OpenTrashCan 시연과 모두 같다. `gr00t16/OTC`는 `config.json`이 없다. Psi0 저장소의 openpi 설정에는 이 과제가 없어 π0.5를 돌리려면 항목을 더해야 한다.
- 같은 저자의 평가 영상([ErvinZzz/bsp-model](https://huggingface.co/ErvinZzz/bsp-model), `adaa62d9`)을 파일 이름으로 세면 OpenTrashCan에서 π0.5는 9/30, Ψ0는 24/30이다. 평가 조건은 확인하지 않았다.
- OpenFaucet과 PickAndPlaceAndHugContainer는 Hugging Face와 웹 검색에서 Ψ0 계열 말고 찾지 못했다.

```sh
docker run ... psi:sm120 -I /smoke/fetch.py /official G1WholebodyOpenFaucetTeleop-v0 G1WholebodyPickAndPlaceAndHugContainerTeleop-v0 G1WholebodyOpenTrashCanTeleop-v0
docker run ... psi:sm120 -I /smoke/nearest_starts.py /official /o/starts_april.json
setsid -f bash stage1b.sh         # 시작 위치 18회, 후보 과제 재생 3회
docker run ... psi:sm120 -I /smoke/object_start.py /runs /o/object_start.json <실행 이름들>   # 먼저 돌린다
python3 -I summarize_start.py results results/stage1b/start.json
docker run ... psi:sm120 -I /smoke/first_images.py /runs /official /o <실행 이름들>
```

<a id="2단계"></a>

## 2단계: 어디서 막히는가

계획과 판정 기준은 [카드](../README.md#2단계)에 있다.

| 파일 | 하는 일 |
|---|---|
| `stage2b.sh`, `stage2.sh` | 짧은 확인과 본 실행의 목록. `chain.sh`로 하나씩 돌린다. |
| `export_models.py` | 장면마다 MuJoCo 모델을 저장한다(`/runs/_models`, GPU 없음). |
| `features.py` | 저장된 모델과 자세 기록으로 골반·손바닥·물체·뚜껑의 위치, 손의 굽힘, 접촉을 다시 계산하고 저자의 성공 판정과 비교한다(`/runs/_feat`). |
| `stages.py` | 단계 판정. 조건의 수치는 이 파일의 `conditions()`에 있다. `--near`는 거리 기준에 곱하는 배율이다. |
| `stage_table.py` | 360회의 단계 표와 거리를 바꾼 표, 판정(`results/stage2/stage_table.txt`, `stages.json`) |
| `video_check.py` | 성공 여부와 판정을 가린 영상 한 장 요약을 만든다. `pick`은 두 번째 비교의 20개를 고른다. |
| `stage2c.sh`, `same_request.sh`, `same_request.py` | 같은 난수의 첫 명령 비교. 첫 요청을 저장하는 실행 2회, 새로 켠 서버에 다시 넣기, 비교(`results/stage2/same_request.txt`) |
| `serve_seed.py`, `serve_pi05.py` | 저자의 서버를 그대로 켜되, 에피소드 첫 요청에 실린 시드로 난수를 새로 시작한다. |

**돌리기 전에 확인한 것** (2026-12-26)

- 다시 계산한 성공 여부는 시연 40회 모두 저자의 기록과 같고, 두 탁자 실행 180회 중 6회가 다르다(4회는 저자만 성공, 2회는 다시 계산한 쪽만 성공). 자세로 접촉을 다시 계산하면 경계에서 조금 달라지기 때문으로 보인다 [추론]. 성공 여부와 마지막 단계는 저자의 기록을 쓴다. 앞 세 단계의 접촉은 다시 계산한 값이라 0.1~0.5초 이어질 때만 인정한다.
- 같은 시드로 같은 요청을 보내면 Ψ0와 π0.5 서버 모두 비트 단위로 같은 행동을 낸다. 시드가 다르면 다르다.
- π0.5는 잡음을 컴파일된 코드 안에서 뽑는다. 시드를 고정할 수 있게 같은 분포의 잡음을 밖에서 뽑아 저자의 인자(`Policy.infer(noise=...)`)로 넘긴다.
- π0.5의 첫 호출: `Normalize._normalize_quantile`의 `q99[ill_mask] = 1.0`이 정규화 값을 덮어쓴다. 시연에서 변하지 않는 상태 값(32개 중 31번, 직전 골반 높이 명령)이 첫 호출에서는 0, 그 뒤에는 약 −1로 들어간다. 학습에서는 데이터 프로세스마다 첫 샘플만 앞의 값이다. 그래서 첫 답을 버린다. 두 과제가 같다.
- 쓰레기통의 π0.5(제3자)는 저자 설정에 항목이 없어 두 탁자 항목을 이름과 정규화 값 위치만 바꿔 쓴다.

**본 실행 뒤** (2026-12-27, 결과는 [카드](../README.md#2단계-결과))

- 순서: `stage2.sh`(270회, 10:12~15:19) → 눈으로 적은 값 저장(`video_check2_labels.json`, 15:21) → `features.py` → `stage_table.py` → `video_check2.json`. 다시 계산한 성공 여부는 새 270회 모두 저자의 기록과 같다. 성공한 시점은 한 실행에서 247 step까지 다르며, 저자의 기록을 쓴다.
- 요약 그림에는 step 번호가 보여서, 영상이 일찍 끝나면 성공이라는 것을 짐작할 수 있다. 그래서 실패만의 일치 수를 따로 적었다.
- `sim_eval.py`는 본 실행이 끝난 뒤, 첫 요청과 답을 저장하는 부분만 더했다(`request_epNNN.json`). 새로 돌린 2회에만 쓰였다.

```
docker run ... psi:sm120 -I /smoke/stage_table.py /runs/_feat /o/stages.json
setsid -f bash stage2c.sh
A=20261227-psi0-first-L1a B=20261227-psi0-first-L1b bash same_request.sh
docker run ... psi:sm120 -I /smoke/same_request.py show /runs/_traj/$A/request_ep001.json /runs/_traj/$B/request_ep001.json /runs/_same
```

<a id="3단계"></a>

## 3단계 (2026-12-28)

계획과 판정은 [카드](../README.md#3단계)에 있다.

| 파일 | 하는 일 |
|---|---|
| `place_end.py` | 2단계의 놓기 실패 19회가 어떻게 끝났는지, 시간 제한이 시연보다 짧은지(`results/stage3/place_end.txt`, `.json`) |
| `make_new_scenes.py` | 저자의 L2 배치 함수로 새 장면 90개를 만든다(`results/stage3/scenes.json`). 같은 시드면 같은 장면이 나온다. |
| `check_new_scenes.py` | 정책이 시작하기 직전의 물체 상태와 첫 화면. 넘어지거나 안 보이는 장면을 빼고 60개를 고른다. |
| `stage3.sh` | 본 실행 18개(180회)와 집계. 세션과 떨어져 돈다. |
| `stage3_after.sh`, `stage3_table.py` | 자세 기록 → 단계 → 표와 판정 → 알림(`results/stage3/main_*`) |
| `stage3d.sh`, `render_same.py` | 본 실행 뒤, 렌더링 설정을 바꿔 같은 장면의 첫 화면이 비트까지 같은지 본다(`results/stage3/same_log.txt`, `same_image.txt`). 본 실행의 코드는 쓰기만 하고 바꾸지 않는다. |

- `sim_eval.py`에 두 가지를 더했다. `--configs`는 평가 장면 대신 새 장면 목록을 쓰고, `--settle-only`는 정책 없이 첫 화면까지만 돌린다.
- 새 장면을 돌리기 전에 기존 L2 장면 10개를 새 목록의 형식으로 바꿔 시험했다. 정책이 시작할 때까지의 물리 상태 122 step이 2단계 실행(`20261226-psi0-L2now1`)과 비트까지 같고, 첫 화면의 차이는 평균 0.3~1.2/255로 실행마다 나는 차이의 범위다. `stage3_table.py`는 2단계의 L2 30회에서 같은 값(잡기 7, 놓기 5)을 낸다.
- 본 실행은 2026-12-28 10:12~14:03에 돌았다. 18개 모두 exit 0, 에피소드 10개, 같은 커밋(`faaba60c`)과 카드다. 실행당 약 12.7분, GPU 최대 17.1 GB, RAM 최대 32.3 GiB. 결과는 [카드](../README.md#3단계-결과)에 있다.
- 첫 화면 확인은 14:04~15:05에 돌았다(실행 12개). `/rtx/post/aa/op`는 그릴 때 저자 설정(DLSS, `simple/engines/isaacsim.py:266`)으로 돌아가 밖에서 바꾸지 못했다.

```sh
docker run ... --entrypoint uv simple:20261027 run --no-sync python /smoke/make_new_scenes.py /official /o/scenes.json 90
docker run ... --entrypoint uv simple:20261027 run --no-sync python /smoke/export_models.py /runs/_models/G1WholebodyLocomotionPickBetweenTablesTeleop-v0/dr-level-2-new G1WholebodyLocomotionPickBetweenTablesTeleop-v0 /smoke/results/stage3/scenes.json 90
bash run.sh settle new dr-level-2@new 0 90 sim on-query gap
setsid -f bash stage3.sh
setsid -f bash stage3d.sh
```
