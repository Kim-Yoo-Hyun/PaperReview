# (c) 4절 판정: **공식 경로에도 있고, 정책 둘에서 확인**

규칙: nullspace/README.md 4절. 입력: 20261223-eval-evo1-N, 20261223-eval-evo1-U, 20261223-eval-smolvla-N, 20261223-eval-smolvla-U

| 정책 (경로) | N | U | U − N | U만 / N만 성공 | p | 판정 |
|---|---|---|---|---|---|---|
| Evo-1 (공식 클라이언트) | 190/350 (54.3%) | 322/350 (92.0%) | +37.71%p | 149 / 17 | 1.6e-27 | 기전 확인 |
| SmolVLA (LeRobot 설정) | 203/350 (58.0%) | 269/350 (76.9%) | +18.86%p | 88 / 22 | 1.55e-10 | 기전 확인 |

- 공개된 값 49.14% 재현: 예 (N − 공개 값 +5.15%p, 기준 ±7.5%p)
- evo1 N, 정책 시작 때 복원 자세에서 벗어난 정도(중앙값): 관절 0.255 rad, 손끝 17.0°, 1.23 cm
- smolvla N, 정책 시작 때 복원 자세에서 벗어난 정도(중앙값): 관절 0.255 rad, 손끝 17.0°, 1.23 cm

| 원 과제 | n | Evo-1 N | Evo-1 U | SmolVLA N | SmolVLA U |
|---|---|---|---|---|---|
| between_the_plate_and_the_ramekin | 32 | 21 | 22 | 31 | 32 |
| from_table_center | 35 | 28 | 35 | 31 | 35 |
| in_the_top_drawer_of_the_wooden_cabinet | 40 | 14 | 40 | 16 | 0 |
| next_to_the_cookie_box | 27 | 19 | 25 | 14 | 27 |
| next_to_the_plate | 37 | 30 | 32 | 25 | 37 |
| next_to_the_ramekin | 38 | 17 | 38 | 17 | 38 |
| on_the_cookie_box | 24 | 19 | 24 | 19 | 24 |
| on_the_ramekin | 32 | 11 | 24 | 3 | 1 |
| on_the_stove | 43 | 17 | 43 | 15 | 33 |
| on_the_wooden_cabinet | 42 | 14 | 39 | 32 | 42 |
