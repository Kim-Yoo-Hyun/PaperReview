# t03 확인 2 — LIBERO-Plus 출발점 평가 (2026-12-11)

다음 smoke의 벤치마크를 고르기 위한 싼 확인이다([카드](../README.md)의 "다음 smoke의 벤치마크"). Evo-1 SFT 출발점(`Evo1_LIBERO`)을 RLinf v0.4의 LIBERO-Plus 경로로 Spatial 2,402개 과제에서 한 번씩 평가한다. 비교 기준과 멈춤 규칙은 결과 확인 전에 카드에 기록했다(커밋 `471c2bd9`). 실험 결과는 탐색 근거로만 쓴다.

## 환경

- **이미지 `t03-lp:0.1.5`:** [Dockerfile](./Dockerfile). 바탕은 단계 1′과 같은 고정 이미지다. 기존 패키지 판본은 그대로이고, 아래 다섯 패키지만 더했다(이미지 안 `/opt/lp/pip-before.txt`·`pip-after.txt`).
  - `rlinf-liberoplus` 0.1.5(wheel sha256 `12b1ef93…`), Wand 0.6.13, scikit-image 0.25.2, 그리고 그 의존성 lazy-loader·tifffile
  - [`patch_fog.py`](./patch_fog.py)가 0.1.5의 `fog()`를 Evo-1 패치와 같게 고친다. 원래 함수는 448 영상에서 `ValueError`를 냈고(빌드 로그), 잡음 31–40 과제(Spatial 52개)에서 평가가 멈췄을 것이다.
- **자산:** Docker 볼륨 `t03-liberoplus-assets`의 `assets/`다. HF `RLinf/LIBERO-plus-assets`의 `b7cad147` 판본 `assets.zip`(sha256 `c827de14…`)을 풀었고, 파일 448,799개다.
- **범주표:** [`spatial_categories.csv`](./spatial_categories.csv). LIBERO-Plus `5234ffb4`의 `libero/libero/benchmark/task_classification.json`(sha256 `b1673038…`)에서 Spatial만 옮겼다. 과제 이름과 순서는 0.1.5 패키지의 과제 목록과 2,402개 모두 같다.

## 실행

- `./run.sh <이름> <658|350>`: [inside.sh](./inside.sh)가 단계 1′ 평가와 같은 진입점·모델·pyshim으로 평가한다. 다른 점은 아래와 같다.
  - `LIBERO_TYPE=plus`, suffix 없음
  - env 16개 × 151 rollout epoch: 확인 1에서 LIBERO-Plus env 하나가 RSS 약 2.4–2.5 GiB였다(표준 LIBERO 약 2.2 GiB).
  - step 한도: 658(행동 묶음 14의 배수 중 공식 660에 가장 가까운 값) 또는 350(t03)
- [parse.py](./parse.py)가 과제마다 trial 0만 남기고 범주별 성공률, 공식값과의 차이, 멈춤 여부를 `summary.json`에 적는다.
- [check1.py](./check1.py): 확인 1의 실행 확인(CPU). 결과는 `results/20261211-check1/`에 있다.
