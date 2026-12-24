# t06 smoke — 0단계: 과제 하나에서 세 모델이 RTX 5090 한 장으로 도는가

[t06 카드](../README.md)의 0단계 코드와 기록이다. 과제는 `G1WholebodyLocomotionPickBetweenTablesTeleop-v0` 하나다. 판정과 전제 확인의 결론은 카드에 있고, 여기에는 환경, 명령, 측정값을 둔다. 성공률은 해석하지 않는다.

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
| π0.5 | `openpi-05/G1WholebodyLocomotionPickBetweenTablesTeleop-v0/40000` | 공식(원래 openpi 팀의 배포가 아니라 SIMPLE 저자가 미세조정한 것) | [추론] 4월판. 2026-04-12에 올라왔다. 정규화 값이 함께 배포되지 않아 직접 대조하지 못했고, 4월판 시연에서 공식 스크립트로 만들어 썼다. |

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
- [관측 코드] 평가에서 하위 제어기는 실제 시계로 목표를 보간한다(`sonic_decoupled_wbc_agent.py`, 세 정책의 agent). 38 step/s와 2~4 step/s에서는 같은 행동이 다르게 실행될 수 있다. 모델을 비교하기 전에 조건을 맞춰야 한다. 시연 재생은 시뮬레이션 시계를 써서 영향이 없다.

## 시연 재생 (지금 판 시연 0~19, 성공 기준 0.4)

**20회 중 18회 성공**(95% Wilson 구간 70~97%). 최대 GPU 메모리는 8,959 MiB, 5회 묶음마다 22~28분이다.

- 성공 판정 [관측 코드]: 상자가 바구니에 닿고, 두 중심이 x·y로 12 cm 안에 있고, 손이 상자에서 떨어진 상태가 0.4초 이어진다. 상자가 바구니 안에 들어갔는지는 따로 보지 않는다.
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
