# (c) GPU 평가 판정: **기전 확인**

규칙: nullspace/README.md 2절(사전 기록 bf83d329, 평가 순서 고침 212d363f). 입력: 20261222-eval-N, 20261222-eval-U

- Robot 350개 과제: N 172 (49.1%), U 323 (92.3%)
- U만 성공 b = 164, N만 성공 c = 13, U − N = +43.14%p, 정확 McNemar 양측 p = 1.938e-34

보조(판정 아님):
- N과 A의 Robot 부분: A 182, 엇갈림 78, N − A -2.86%p
- A의 다른 범주 성공률(%): {'Background Textures': 90.7, 'Camera Viewpoints': 35.11, 'Language Instructions': 68.72, 'Light Conditions': 87.33, 'Objects Layout': 68.83, 'Sensor Noise': 80.34}

| 원 과제 | n | N | U | U − N (%p) |
|---|---|---|---|---|
| between_the_plate_and_the_ramekin | 32 | 14 | 31 | +53.1 |
| from_table_center | 35 | 26 | 35 | +25.7 |
| in_the_top_drawer_of_the_wooden_cabinet | 40 | 8 | 32 | +60.0 |
| next_to_the_cookie_box | 27 | 16 | 27 | +40.7 |
| next_to_the_plate | 37 | 31 | 31 | +0.0 |
| next_to_the_ramekin | 38 | 19 | 36 | +44.7 |
| on_the_cookie_box | 24 | 14 | 24 | +41.7 |
| on_the_ramekin | 32 | 19 | 30 | +34.4 |
| on_the_stove | 43 | 16 | 43 | +62.8 |
| on_the_wooden_cabinet | 42 | 9 | 34 | +59.5 |
