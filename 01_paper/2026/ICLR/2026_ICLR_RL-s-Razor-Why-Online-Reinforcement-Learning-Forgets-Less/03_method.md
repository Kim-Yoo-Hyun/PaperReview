# RL's Razor: Why Online Reinforcement Learning Forgets Less

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-07, arXiv v1 본문과 LaTeX 원문(§3–§7, 표 1, 부록 A–C)을 확인해 맨 아래 "본문 확인" 절에 적었다. ICLR 게재본과는 대조하지 않았다. 그 위 서술은 2026-11 초록 기반 기록이다. [본문](https://arxiv.org/html/2509.04259v1)
> Source audit: 공식 abstract/project 수준; 실제 정독 및 코드 실행은 미확인.

## Method in One Sentence

같은 신규 과제 성능에서 RL과 SFT의 망각·정책 KL을 비교하고 on-policy RL의 작은 분포 변화 편향을 분석한다.

## Observation–State–Action Interface

기존 정책 → RL/SFT 후학습 정책 → 신규·기존 과제 행동 평가.

## Pipeline and Optimization Boundary

위 pipeline은 abstract/project에서 확인한 module 연결이다. Exact loss/control law, gradient estimator, optimizer와 hyperparameter는 아직 확인하지 않았다.

## Training vs Inference

학습·추론 구분을 위해 확인할 항목: KL 방향·평가 관측 분포·기존 능력 정의·단순 학습률/모방 대안.

Source가 명시한 evaluation 범위: 언어 모델과 로봇 foundation model에서 적응 성능과 기존 능력 보존을 평가한다.

## Temporal and Runtime Contract

Action horizon, denoising/rollout horizon, memory 길이, policy inference rate와 실제 controller rate의 수치 및 관계는 본문에서 별도로 확인한다.

## Method-Specific Comparison — Researcher Interpretation

같은 초기 정책·적응 성능·비용에서 목표별 행동 변화와 관측별 KL의 관계를 비교한다.

위 비교는 제안한 실험이며 논문이 수행한 ablation을 뜻하지 않는다.

## Evidence Anchor

[공식 paper/abstract](https://proceedings.iclr.cc/paper_files/paper/2026/hash/618c95f4557c15b253fb0e6f548ea0c0-Abstract-Conference.html) · [저자 project/code](https://jyopari.github.io/posts/rl_razor). 수식·세부 구현·코드 실행은 미검증이다.

## 본문 확인 (2026-12-07, arXiv v1)

- **예측 변수:** 새 과제 입력 분포에서 잰 forward KL, E_{x∼τ}[KL(π0‖π)]이다(§1, §4). LLM에서는 "approximate KL"이라고만 적었고, 추정 방식(토큰 단위인지 시퀀스 단위인지, 표본 수)은 밝히지 않았다.
- **비교 방법:** 하이퍼파라미터 sweep으로 모델을 여럿 만든다. 그중 새 과제 정확도–망각 Pareto 전선에서 2점 안에 드는 모델만 남긴다(§3.1, 부록 B.1). §5.1은 on-policy 1–0 Reinforce와 offline SimPO를 더한다.
- **이론**(§5.2 정리 5.2, 부록 A 명제 A.4):
  - 내용: 정책 기울기는 과제를 푸는 정책 가운데 KL(π‖π0)이 가장 작은 쪽으로 수렴한다.
  - 가정: 이진 보상, 유한 출력 집합의 단일 단계 문제, 볼록(또는 e-flat 지수족) 정책 집합.
  - 저자 단서: 신경망 정책 집합은 일반적으로 e-flat이 아니다(부록 A).
  - [추론] 이론이 최소화하는 것은 KL(π‖π0)이고, 경험적 예측 변수는 KL(π0‖π)다. 본문은 두 방향의 차이를 다루지 않는다.
- **로봇 RL 알고리즘:** 부록 B.2는 보상 정규화 기준선을 둔 REINFORCE라고 적는다(KL 정규화 없음, 격자점마다 반복당 궤적 5개). 반면 §3.1은 모든 RL을 GRPO라고 적는다. 본문만으로는 어느 쪽인지 가릴 수 없다. [본문](https://arxiv.org/html/2509.04259v1)
