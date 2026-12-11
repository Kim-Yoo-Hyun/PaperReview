# RL's Razor: Why Online Reinforcement Learning Forgets Less

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-07, arXiv v1 본문과 LaTeX 원문(§3–§7, 표 1, 부록 A–C)을 확인해 맨 아래 "본문 확인" 절에 적었다. ICLR 게재본과는 대조하지 않았다. 그 위 서술은 2026-11 초록 기반 기록이다. [본문](https://arxiv.org/html/2509.04259v1)
> Source audit: 공식 abstract/project 수준; 실제 정독 및 코드 실행은 미확인.

## Evaluation in One Sentence

언어 모델과 로봇 foundation model에서 적응 성능과 기존 능력 보존을 평가한다.

## Evaluation Type and Scope

Abstract/project에 명시된 평가 범위만 기록한다. 아래의 확인 필요 항목과 연구자가 제안한 실험을 paper-reported result로 합치지 않는다.

## Dataset / Benchmark Role

언어 모델과 로봇 foundation model에서 적응 성능과 기존 능력 보존을 평가한다.

Resource 이름은 위 source가 evaluation 용도로 명시한 경우만 사용한다. 정확한 training/evaluation role, split, size와 데이터 중복은 not recorded — 이번 abstract/project 조사에서 확인하지 못한 항목이며, 논문 자체의 미보고를 뜻하지 않는다.

## Metrics and Success Definition

not recorded — 이번 abstract/project 조사에서 확인하지 못한 항목이며, 논문 자체의 미보고를 뜻하지 않는다.

## Baselines and Fairness

not recorded — 이번 abstract/project 조사에서 확인하지 못한 항목이며, 논문 자체의 미보고를 뜻하지 않는다. Baseline identity, 같은 observation/action, demonstration/interaction, reward access와 compute 조건을 본문에서 대조한다.

## Ablations and Sensitivity

not recorded — 이번 abstract/project 조사에서 확인하지 못한 항목이며, 논문 자체의 미보고를 뜻하지 않는다.

## Generalization and Failure Cases

not recorded — 이번 abstract/project 조사에서 확인하지 못한 항목이며, 논문 자체의 미보고를 뜻하지 않는다. 특히 KL 방향·평가 관측 분포·기존 능력 정의·단순 학습률/모방 대안을 점검한다.

## Statistics, Efficiency, and Reproducibility

Trials/seeds, confidence interval, checkpoint/commit, reset/timeout, hardware와 control latency는 not recorded — 이번 abstract/project 조사에서 확인하지 못한 항목이며, 논문 자체의 미보고를 뜻하지 않는다.

## Proposed Evaluation — Researcher Interpretation

같은 초기 정책·적응 성능·비용에서 목표별 행동 변화와 관측별 KL의 관계를 비교한다.

이 실험은 실행하지 않았으며, 수치나 결론을 미리 부여하지 않는다.

## Evidence Anchor

[공식 paper/abstract](https://proceedings.iclr.cc/paper_files/paper/2026/hash/618c95f4557c15b253fb0e6f548ea0c0-Abstract-Conference.html) · [저자 project/code](https://jyopari.github.io/posts/rl_razor). Main table·appendix·negative result는 본문 수동 확인 필요.

## 본문 확인 (2026-12-07, arXiv v1)

- **예측력**(§6 표 1, ParityMNIST, 2차 다항식 적합 R²):

  | 예측 변수 | R² |
  |---|---|
  | forward KL | 0.96±0.01 |
  | reverse KL | 0.93±0.01 |
  | TV | 0.80 |
  | 분포 L2 | 0.56 |
  | weight L1 | 0.34 |
  | Fisher 가중 L2 | 0.58 |
  | spectral norm | 0.58 |
  | activation L1 | 0.52 |
  | activation L2 | 0.55 |

  희소성과 rank는 N/A다. ±가 무엇인지는 적지 않았다.
- **LLM:** KL–망각 적합은 R²=0.71이다(부록 C 그림 11). 세 과제를 합쳐 적합했는지는 적지 않았다.
- **로봇:** Pareto 그림 한 칸(그림 2 넷째 칸)뿐이다. KL은 재지 않았고, 수치 서술도 없다.
- **파라미터 이동과 망각:** "큰 파라미터 이동이 망각 없이 일어나기도 하고, 작은 이동에도 망각이 일어나기도 했다"(§6). 이 비교 지표들은 ParityMNIST에서만 계산했다.
- **희소 갱신:** RL 갱신이 희소해 보인 것은 bfloat16 때문이었다. float32에서는 희소하지 않았고, 모든 알고리즘의 갱신이 full rank였다(§6).
- **통계:** "seed"라는 낱말이 본문과 LaTeX에 없다. 시드 대신 하이퍼파라미터 sweep을 썼다. LLM은 수십 개 모델, MNIST는 방법당 약 500 run이다. 그림 2, LLM, 로봇 결과에는 오차 막대가 없다(§3.1, 부록 B). [본문](https://arxiv.org/html/2509.04259v1)
