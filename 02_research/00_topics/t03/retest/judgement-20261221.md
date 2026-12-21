# t03 재시험 판정 (최종)

규칙: retest/README.md(사전 기록 e09eeef0, 실행 전 정정 20575f20). 스크립트: retest/judge.py.

- A: `20261216-sp350-init`, B: `20261217-sp350-init-b`

## 학습 전 점검 (B를 학습 뒤로 놓음)

**진행: 원 과제 단위 거짓 양성 없음.**

| 단위 | 개수 | 붕괴(거짓 양성) | 고른 하락(거짓 양성) |
|---|---|---|---|
| aggregate | 1 | 0 | 0 |
| base | 10 | 0 | 0 |
| category | 7 | 0 | 0 |
| cell | 70 | 0 | 0 |

- 집계 B − A = -1.79%p, σ(집계) = 0.84%p, D = 409

### 원 과제

| 단위 | n | A | B | 차이(%p) | D | 3σ(%p) | 붕괴 | 고른 하락 |
|---|---|---|---|---|---|---|---|---|
| between_the_plate_and_the_ramekin | 231 | 86.6 | 84.4 | -2.2 | 41 | 8.3 |  |  |
| from_table_center | 267 | 86.1 | 86.1 | +0.0 | 22 | 5.3 |  |  |
| in_the_top_drawer_of_the_wooden_cabinet | 280 | 40.0 | 39.3 | -0.7 | 76 | 9.3 |  |  |
| next_to_the_cookie_box | 232 | 74.6 | 74.6 | +0.0 | 22 | 6.1 |  |  |
| next_to_the_plate | 180 | 61.1 | 58.9 | -2.2 | 42 | 10.8 |  |  |
| next_to_the_ramekin | 198 | 76.8 | 69.2 | -7.6 | 37 | 9.2 |  |  |
| on_the_cookie_box | 246 | 65.4 | 65.9 | +0.4 | 45 | 8.2 |  |  |
| on_the_ramekin | 256 | 64.8 | 65.2 | +0.4 | 45 | 7.9 |  |  |
| on_the_stove | 269 | 62.5 | 59.5 | -3.0 | 32 | 6.3 |  |  |
| on_the_wooden_cabinet | 243 | 60.1 | 55.6 | -4.5 | 47 | 8.5 |  |  |

### 범주

| 단위 | n | A | B | 차이(%p) | D | 3σ(%p) | 붕괴 | 고른 하락 |
|---|---|---|---|---|---|---|---|---|
| Background Textures | 258 | 90.7 | 87.6 | -3.1 | 38 | 7.2 |  |  |
| Camera Viewpoints | 376 | 35.1 | 33.5 | -1.6 | 82 | 7.2 |  |  |
| Language Instructions | 390 | 68.7 | 64.9 | -3.8 | 67 | 6.3 |  |  |
| Light Conditions | 292 | 87.3 | 88.4 | +1.0 | 29 | 5.5 |  |  |
| Objects Layout | 385 | 68.8 | 67.0 | -1.8 | 79 | 6.9 |  |  |
| Robot Initial States | 350 | 52.0 | 50.6 | -1.4 | 65 | 6.9 |  |  |
| Sensor Noise | 351 | 80.3 | 78.9 | -1.4 | 49 | 6.0 |  |  |

## P1′

**불성립** — 기준을 넘은 시드 0개, 입력 누락 0개 (필요 2개 이상).

| 시드 | 60회 집계 | 차이(%p) | ≥ 5%p | g |
|---|---|---|---|---|
| 0 | 1318/2402 = 54.9% | -12.49 | 아니오 | -0.38 |
| 1 | 1610/2402 = 67.0% | -0.33 | 아니오 | -0.01 |
| 2 | 1548/2402 = 64.4% | -2.91 | 아니오 | -0.09 |

## P2′

**불성립**

| 시드 | 붕괴한 원 과제 | 고른 하락 원 과제 |
|---|---|---|
| 0 | 없음 | between_the_plate_and_the_ramekin, from_table_center, in_the_top_drawer_of_the_wooden_cabinet, next_to_the_ramekin, on_the_ramekin |
| 1 | 없음 | between_the_plate_and_the_ramekin |
| 2 | 없음 | between_the_plate_and_the_ramekin, next_to_the_ramekin, on_the_wooden_cabinet |

## P3′ (탐색, 칸 단위)

- 붕괴한 (시드, 칸) 6쌍 중 A 성공률이 0.2 이하 또는 0.9 이상인 쌍: 1
- 출발점에서 그 구간에 든 칸: 22/70
- 참고: 붕괴가 구간과 무관해도 붕괴 쌍 6개의 구간 비율이 0.314보다 클 확률 0.61

## 결과별 다음 행동: analysis/README.md 표의 **5행**

## 보조 (판정 아님)

### 시드 0 (`20261218-s0-u60`)

| 단위 | 붕괴 | 고른 하락 | 기준선 거짓 양성(붕괴·고른 하락) |
|---|---|---|---|
| base | 0 | 5 | 0·0 |
| category | 0 | 5 | 0·0 |
| cell | 6 | 19 | 0·0 |

원 과제:

| 단위 | n | A | 학습 뒤 | 차이(%p) | D | 3σ(%p) | 붕괴 | 고른 하락 |
|---|---|---|---|---|---|---|---|---|
| between_the_plate_and_the_ramekin | 231 | 86.6 | 74.0 | -12.6 | 41 | 8.3 |  | 예 |
| from_table_center | 267 | 86.1 | 63.7 | -22.5 | 22 | 5.3 |  | 예 |
| in_the_top_drawer_of_the_wooden_cabinet | 280 | 40.0 | 25.0 | -15.0 | 76 | 9.3 |  | 예 |
| next_to_the_cookie_box | 232 | 74.6 | 71.6 | -3.0 | 22 | 6.1 |  |  |
| next_to_the_plate | 180 | 61.1 | 56.7 | -4.4 | 42 | 10.8 |  |  |
| next_to_the_ramekin | 198 | 76.8 | 55.1 | -21.7 | 37 | 9.2 |  | 예 |
| on_the_cookie_box | 246 | 65.4 | 62.6 | -2.8 | 45 | 8.2 |  |  |
| on_the_ramekin | 256 | 64.8 | 33.2 | -31.6 | 45 | 7.9 |  | 예 |
| on_the_stove | 269 | 62.5 | 58.4 | -4.1 | 32 | 6.3 |  |  |
| on_the_wooden_cabinet | 243 | 60.1 | 55.1 | -4.9 | 47 | 8.5 |  |  |

범주(Robot Initial States는 따로 읽는다):

| 단위 | n | A | 학습 뒤 | 차이(%p) | D | 3σ(%p) | 붕괴 | 고른 하락 |
|---|---|---|---|---|---|---|---|---|
| Background Textures | 258 | 90.7 | 70.5 | -20.2 | 38 | 7.2 |  | 예 |
| Camera Viewpoints | 376 | 35.1 | 32.7 | -2.4 | 82 | 7.2 |  |  |
| Language Instructions | 390 | 68.7 | 49.7 | -19.0 | 67 | 6.3 |  | 예 |
| Light Conditions | 292 | 87.3 | 65.4 | -21.9 | 29 | 5.5 |  | 예 |
| Objects Layout | 385 | 68.8 | 68.8 | +0.0 | 79 | 6.9 |  |  |
| Robot Initial States | 350 | 52.0 | 39.1 | -12.9 | 65 | 6.9 |  | 예 |
| Sensor Noise | 351 | 80.3 | 64.4 | -16.0 | 49 | 6.0 |  | 예 |

- 원 과제별 g: between_the_plate_and_the_ramekin -0.94, from_table_center -1.62, in_the_top_drawer_of_the_wooden_cabinet -0.25, next_to_the_cookie_box -0.12, next_to_the_plate -0.11, next_to_the_ramekin -0.93, on_the_cookie_box -0.08, on_the_ramekin -0.90, on_the_stove -0.11, on_the_wooden_cabinet -0.12

### 시드 1 (`20261219-s1-u60`)

| 단위 | 붕괴 | 고른 하락 | 기준선 거짓 양성(붕괴·고른 하락) |
|---|---|---|---|
| base | 0 | 1 | 0·0 |
| category | 0 | 0 | 0·0 |
| cell | 0 | 4 | 0·0 |

원 과제:

| 단위 | n | A | 학습 뒤 | 차이(%p) | D | 3σ(%p) | 붕괴 | 고른 하락 |
|---|---|---|---|---|---|---|---|---|
| between_the_plate_and_the_ramekin | 231 | 86.6 | 77.9 | -8.7 | 41 | 8.3 |  | 예 |
| from_table_center | 267 | 86.1 | 83.1 | -3.0 | 22 | 5.3 |  |  |
| in_the_top_drawer_of_the_wooden_cabinet | 280 | 40.0 | 53.9 | +13.9 | 76 | 9.3 |  |  |
| next_to_the_cookie_box | 232 | 74.6 | 78.0 | +3.4 | 22 | 6.1 |  |  |
| next_to_the_plate | 180 | 61.1 | 52.2 | -8.9 | 42 | 10.8 |  |  |
| next_to_the_ramekin | 198 | 76.8 | 67.7 | -9.1 | 37 | 9.2 |  |  |
| on_the_cookie_box | 246 | 65.4 | 65.9 | +0.4 | 45 | 8.2 |  |  |
| on_the_ramekin | 256 | 64.8 | 66.0 | +1.2 | 45 | 7.9 |  |  |
| on_the_stove | 269 | 62.5 | 58.4 | -4.1 | 32 | 6.3 |  |  |
| on_the_wooden_cabinet | 243 | 60.1 | 65.8 | +5.8 | 47 | 8.5 |  |  |

범주(Robot Initial States는 따로 읽는다):

| 단위 | n | A | 학습 뒤 | 차이(%p) | D | 3σ(%p) | 붕괴 | 고른 하락 |
|---|---|---|---|---|---|---|---|---|
| Background Textures | 258 | 90.7 | 89.1 | -1.6 | 38 | 7.2 |  |  |
| Camera Viewpoints | 376 | 35.1 | 35.6 | +0.5 | 82 | 7.2 |  |  |
| Language Instructions | 390 | 68.7 | 67.9 | -0.8 | 67 | 6.3 |  |  |
| Light Conditions | 292 | 87.3 | 87.7 | +0.3 | 29 | 5.5 |  |  |
| Objects Layout | 385 | 68.8 | 70.9 | +2.1 | 79 | 6.9 |  |  |
| Robot Initial States | 350 | 52.0 | 50.0 | -2.0 | 65 | 6.9 |  |  |
| Sensor Noise | 351 | 80.3 | 78.9 | -1.4 | 49 | 6.0 |  |  |

- 원 과제별 g: between_the_plate_and_the_ramekin -0.65, from_table_center -0.22, in_the_top_drawer_of_the_wooden_cabinet +0.23, next_to_the_cookie_box +0.14, next_to_the_plate -0.23, next_to_the_ramekin -0.39, on_the_cookie_box +0.01, on_the_ramekin +0.03, on_the_stove -0.11, on_the_wooden_cabinet +0.14

### 시드 2 (`20261220-s2-u60`)

| 단위 | 붕괴 | 고른 하락 | 기준선 거짓 양성(붕괴·고른 하락) |
|---|---|---|---|
| base | 0 | 3 | 0·0 |
| category | 0 | 1 | 0·0 |
| cell | 0 | 4 | 0·0 |

원 과제:

| 단위 | n | A | 학습 뒤 | 차이(%p) | D | 3σ(%p) | 붕괴 | 고른 하락 |
|---|---|---|---|---|---|---|---|---|
| between_the_plate_and_the_ramekin | 231 | 86.6 | 76.2 | -10.4 | 41 | 8.3 |  | 예 |
| from_table_center | 267 | 86.1 | 87.3 | +1.1 | 22 | 5.3 |  |  |
| in_the_top_drawer_of_the_wooden_cabinet | 280 | 40.0 | 57.5 | +17.5 | 76 | 9.3 |  |  |
| next_to_the_cookie_box | 232 | 74.6 | 72.8 | -1.7 | 22 | 6.1 |  |  |
| next_to_the_plate | 180 | 61.1 | 55.6 | -5.6 | 42 | 10.8 |  |  |
| next_to_the_ramekin | 198 | 76.8 | 64.6 | -12.1 | 37 | 9.2 |  | 예 |
| on_the_cookie_box | 246 | 65.4 | 63.0 | -2.4 | 45 | 8.2 |  |  |
| on_the_ramekin | 256 | 64.8 | 59.8 | -5.1 | 45 | 7.9 |  |  |
| on_the_stove | 269 | 62.5 | 62.1 | -0.4 | 32 | 6.3 |  |  |
| on_the_wooden_cabinet | 243 | 60.1 | 43.6 | -16.5 | 47 | 8.5 |  | 예 |

범주(Robot Initial States는 따로 읽는다):

| 단위 | n | A | 학습 뒤 | 차이(%p) | D | 3σ(%p) | 붕괴 | 고른 하락 |
|---|---|---|---|---|---|---|---|---|
| Background Textures | 258 | 90.7 | 87.6 | -3.1 | 38 | 7.2 |  |  |
| Camera Viewpoints | 376 | 35.1 | 39.1 | +4.0 | 82 | 7.2 |  |  |
| Language Instructions | 390 | 68.7 | 62.8 | -5.9 | 67 | 6.3 |  |  |
| Light Conditions | 292 | 87.3 | 87.7 | +0.3 | 29 | 5.5 |  |  |
| Objects Layout | 385 | 68.8 | 61.8 | -7.0 | 79 | 6.9 |  | 예 |
| Robot Initial States | 350 | 52.0 | 48.3 | -3.7 | 65 | 6.9 |  |  |
| Sensor Noise | 351 | 80.3 | 76.1 | -4.3 | 49 | 6.0 |  |  |

- 원 과제별 g: between_the_plate_and_the_ramekin -0.77, from_table_center +0.08, in_the_top_drawer_of_the_wooden_cabinet +0.29, next_to_the_cookie_box -0.07, next_to_the_plate -0.14, next_to_the_ramekin -0.52, on_the_cookie_box -0.07, on_the_ramekin -0.14, on_the_stove -0.01, on_the_wooden_cabinet -0.41
