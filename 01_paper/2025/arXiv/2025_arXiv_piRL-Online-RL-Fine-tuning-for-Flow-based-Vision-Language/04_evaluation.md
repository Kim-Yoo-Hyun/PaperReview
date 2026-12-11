# πRL: Online RL Fine-tuning for Flow-based Vision-Language-Action Models

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-07, arXiv v3 본문 §4–§6과 부록 B–J를 확인해 맨 아래 "본문 확인" 절에 적었다. 그 위 서술은 2026-11 초록 기반 기록이다. [본문](https://arxiv.org/html/2510.25889v3)
> Source audit: 공식 abstract/project 수준; 실제 정독 및 코드 실행은 미확인.

## Evaluation in One Sentence

여러 benchmark에서 ID/OOD 개선을 보고한다. 접촉 강성 학습 효과를 직접 입증한 것은 아니다.

## Evaluation Type and Scope

Abstract/project에 명시된 평가 범위만 기록한다. 아래의 확인 필요 항목과 연구자가 제안한 실험을 paper-reported result로 합치지 않는다.

## Dataset / Benchmark Role

여러 benchmark에서 ID/OOD 개선을 보고한다. 접촉 강성 학습 효과를 직접 입증한 것은 아니다.

Resource 이름은 위 source가 evaluation 용도로 명시한 경우만 사용한다. 정확한 training/evaluation role, split, size와 데이터 중복은 not recorded — 이번 abstract/project 조사에서 확인하지 못한 항목이며, 논문 자체의 미보고를 뜻하지 않는다.

## Metrics and Success Definition

not recorded — 이번 abstract/project 조사에서 확인하지 못한 항목이며, 논문 자체의 미보고를 뜻하지 않는다.

## Baselines and Fairness

not recorded — 이번 abstract/project 조사에서 확인하지 못한 항목이며, 논문 자체의 미보고를 뜻하지 않는다. Baseline identity, 같은 observation/action, demonstration/interaction, reward access와 compute 조건을 본문에서 대조한다.

## Ablations and Sensitivity

not recorded — 이번 abstract/project 조사에서 확인하지 못한 항목이며, 논문 자체의 미보고를 뜻하지 않는다.

## Generalization and Failure Cases

not recorded — 이번 abstract/project 조사에서 확인하지 못한 항목이며, 논문 자체의 미보고를 뜻하지 않는다. 특히 Flow-Noise/Flow-SDE 구분, likelihood 집계, normalizer와 update budget을 점검한다.

## Statistics, Efficiency, and Reproducibility

Trials/seeds, confidence interval, checkpoint/commit, reset/timeout, hardware와 control latency는 not recorded — 이번 abstract/project 조사에서 확인하지 못한 항목이며, 논문 자체의 미보고를 뜻하지 않는다.

## Proposed Evaluation — Researcher Interpretation

같은 source/초기화에서 action dimension별 log-prob·entropy·학습 비용을 확인한다.

이 실험은 실행하지 않았으며, 수치나 결론을 미리 부여하지 않는다.

## Evidence Anchor

[공식 paper/abstract](https://arxiv.org/abs/2510.25889) · [저자 project/code](https://github.com/RLinf/RLinf). Main table·appendix·negative result는 본문 수동 확인 필요.

## 본문 확인 (2026-12-07, arXiv v3)

- **LIBERO 표 3**(성공률 %, Spatial/Object/Goal/Long/평균):

  | 모델 | SFT | Flow-SDE | Flow-Noise |
  |---|---|---|---|
  | π0 | 65.3/64.4/49.8/51.2/57.6 | 98.4/99.4/96.2/90.2/96.1 | 99.0/99.2/98.2/93.8/97.6 |
  | π0.5 | 84.6/95.4/84.6/43.9/77.1 | 99.6/100/98.8/93.0/97.9 | 99.6/100/99.6/94.0/98.3 |

  비교 기준인 전체 자료 SFT는 π0 94.2, π0.5 96.9다.
- **GRPO 대 PPO**(Flow-SDE, 부록 F.1 표 9):
  - π0: GRPO 97.8/97.8/83.2/81.4(평균 90.0), PPO 평균 96.0.
  - π0.5: GRPO 97.4/99.8/91.2/77.6(평균 91.5), PPO 평균 97.9.
  - group 크기는 적지 않았다.
- **통계:** 학습 시드 수·분산·신뢰구간은 보고하지 않았다(본문에서 seed·std를 검색하면 0건). 표의 값은 run 하나씩이다. LIBERO는 suite당 500 episode로 평가했다.
- **과제별 결과:** LIBERO는 suite 단위만 보고한다. 과제별 표는 단일 과제로 학습한 SIMPLER(표 8)에만 있다. 그래서 suite 집계 아래에서 개별 과제가 떨어졌는지는 알 수 없다.
- **ablation**(표 2, π0 Flow-SDE, LIBERO-Spatial, RL 100 step 뒤 train/eval):
  - 노이즈 a: 0.2 → 59.5/73.1, 0.5 → 93.5/94.5, 0.8 → 95.3/98.1. a=0.2에서는 train 성공률이 SFT(62.3)보다 낮고, clip fraction이 커져 불안정했다(§5.4 그림 9).
  - denoising K: 1/2/4/8 → 73.8/88.5, 90.8/97.0, 93.5/94.5, 84.3/86.7.
  - chunk: 5/10/20 → 93.5/94.5, 93.3/95.5, 87.5/89.2.
- **불안정 보고:**
  - π0.5 LIBERO-Long에서 KL 지표가 계속 커졌고, cosine 학습률 감소로 완화했다(부록 G 그림 14).
  - ManiSkill 평가는 critic warm-up 동안 먼저 떨어진 뒤 올랐다(부록 G 그림 15).
  - VLM LoRA는 LIBERO-Long에서 이득이 뚜렷하지 않았다. 저자는 더 보수적인 최적화가 필요하다고 적었다(부록 F.2 그림 13).
- **실물:** Franka zero-shot에서 SFT는 실패했고 RL은 40%였다(부록 E.2). 시행 수는 적지 않았다. [본문](https://arxiv.org/html/2510.25889v3)
