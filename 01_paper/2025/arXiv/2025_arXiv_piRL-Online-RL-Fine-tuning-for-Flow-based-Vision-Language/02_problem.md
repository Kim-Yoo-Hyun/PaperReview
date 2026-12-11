# πRL: Online RL Fine-tuning for Flow-based Vision-Language-Action Models

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-07, arXiv v3 본문 §4–§6과 부록 B–J를 확인해 맨 아래 "본문 확인" 절에 적었다. 그 위 서술은 2026-11 초록 기반 기록이다. [본문](https://arxiv.org/html/2510.25889v3)
> Source audit: 공식 abstract/project 수준; 실제 정독 및 코드 실행은 미확인.

## Problem in One Sentence

Flow VLA의 action log-likelihood를 직접 계산하기 어려워 RL 후학습이 까다롭다.

## Bottleneck and Changed Formulation

Flow-Noise의 학습 가능한 noise 과정과 Flow-SDE의 ODE–SDE 변환을 대안으로 제시한다.

## System and Robotics Loop

Flow denoising과 environment interaction의 확률적 정책 인터페이스.

이 interface에서 관측·내부 상태·학습 target·실행 action을 분리해서 읽는다. 정확한 controller 경계와 timing은 아래 질문으로 확인한다.

## Assumptions to Verify — Researcher Interpretation

Flow-Noise/Flow-SDE 구분, likelihood 집계, normalizer와 update budget.

해당 조건을 실제 논문의 가정으로 확정하려면 formulation과 experiment를 대조해야 한다.

## Evaluation Target

여러 benchmark에서 ID/OOD 개선을 보고한다. 접촉 강성 학습 효과를 직접 입증한 것은 아니다.

## Evidence Anchor

[공식 paper/abstract](https://arxiv.org/abs/2510.25889) · [저자 project/code](https://github.com/RLinf/RLinf). Exact objective, constraints, success definition은 본문 수동 확인 필요.

## 본문 확인 (2026-12-07, arXiv v3)

- 문제: flow VLA의 행동 log-likelihood를 다루기 어렵다는 점을 두 방식으로 푼다. Flow-Noise는 학습 가능한 noise 네트워크로 denoising 단계마다 가우시안 전이를 만들고, denoising 열 전체의 결합 log-likelihood를 쓰는 one-layer MDP다(§4.1 식 4–5, noise 네트워크는 미세조정 뒤 버린다). Flow-SDE는 ODE를 같은 marginal의 SDE(σ_τ = a√(τ/(1−τ)))로 바꾸고 denoising과 환경 상호작용을 묶은 two-layer MDP다. 매 step에서 무작위 τ 하나만 SDE로 돌린다(§4.2 식 8–12, §4.2.3).
- 출발 조건: LIBERO에서는 few-shot SFT에서 출발한다. π0는 Spatial·Object·Goal에 1,692개 중 58개, Long에 208개 궤적으로 SFT했다. π0.5는 40개 궤적으로 네 suite 공용 checkpoint 하나를 만들었다(부록 C.1).
- 평가 단위: suite마다 500 초기 상태(10과제×50)의 성공률이다(부록 C.1).
- 저자가 적은 한계: 온라인 RL의 표본 효율이 낮아 실물은 sim-to-real에 의존한다(§6). ODE→SDE 변환에서 성능이 떨어진다(부록 I). [본문](https://arxiv.org/html/2510.25889v3)
