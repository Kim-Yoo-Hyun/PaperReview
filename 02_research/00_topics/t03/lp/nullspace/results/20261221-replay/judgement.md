# (c) CPU 재생 판정: **기전 있음 (CPU)**

규칙: nullspace/README.md 1절(사전 기록 bf83d329). Robot 350개, 대조 10개.

| 행동 열 | 값 (중앙값) | Robot | 대조 | Robot / 대조 |
|---|---|---|---|---|
| S | `gap_target_rad` | 0.231 | 0.0365 | 6.33 |
| S | `dq_settle_rad` | 0.2415 | 0.03235 | 7.47 |
| S | `dq_max_rad` | 0.3148 | 0.03785 | 8.32 |
| S | `dee_max_cm` | 3.841 | 0.702 | 5.47 |
| S | `dee_end_cm` | 3.597 | 0.6125 | 5.87 |
| Z | `gap_target_rad` | 0.231 | 0.0365 | 6.33 |
| Z | `dq_settle_rad` | 0.2415 | 0.03235 | 7.47 |
| Z | `dq_max_rad` | 0.248 | 0.0328 | 7.56 |
| Z | `dee_max_cm` | 3.668 | 0.4885 | 7.51 |
| Z | `dee_end_cm` | 3.481 | 0.4845 | 7.18 |

- S: Spearman(`gap_target_rad`, `dee_max_cm`) = 0.596, Robot `dee_max_cm` 사분위 [2.606, 3.841, 5.376], 1 cm 이상 96.29%, 맞춘 뒤 어긋남 최대 0.0, 반복 차이 최대 {'dq': 0.001798961379884223, 'dee': 0.017318321003071697}

- Z: Spearman(`gap_target_rad`, `dee_max_cm`) = 0.618, Robot `dee_max_cm` 사분위 [2.425, 3.668, 5.041], 1 cm 이상 94.57%, 맞춘 뒤 어긋남 최대 0.0, 반복 차이 최대 {'dq': 0.0, 'dee': 0.0}
