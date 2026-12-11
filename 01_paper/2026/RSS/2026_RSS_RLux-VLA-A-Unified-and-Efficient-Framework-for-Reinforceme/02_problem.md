# RLinf-VLA: A Unified and Efficient Framework for Reinforcement Learning of Vision-Language-Action Models

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-07, arXiv v3 본문 §III–§VI, 표 I–III, 부록 VII–X를 확인해 맨 아래 "본문 확인" 절에 적었다. 그 위 서술은 2026-10 초록 기반 기록이다. [본문](https://arxiv.org/html/2510.06710v3)
> Source audit: 공식 abstract/project 수준; 실제 정독 및 코드 실행은 미확인.

## Problem in One Sentence

VLA RL 구현이 model·algorithm·simulator마다 분리되어 공정한 비교와 효율적인 scaling이 어려운 문제다.

## Bottleneck and Changed Formulation

VLA/RL/simulator 공통 interface와 rendering·inference·training 자원 할당 구조를 제공한다.

## System and Robotics Loop

Simulator observation/reward → VLA rollout → training worker; resource allocation과 policy interface를 분리한다.

이 interface에서 관측·내부 상태·학습 target·실행 action을 분리해서 읽는다. 정확한 controller 경계와 timing은 아래 질문으로 확인한다.

## Assumptions to Verify — Researcher Interpretation

Model별 action interface, GPU utilization 산정, asynchronous policy lag.

해당 조건을 실제 논문의 가정으로 확정하려면 formulation과 experiment를 대조해야 한다.

## Evaluation Target

RSS abstract는 LIBERO, ManiSkill, RoboTwin simulation에서 training efficiency와 policy 성능을 비교한다.

## Evidence Anchor

[공식 paper/abstract](https://www.roboticsproceedings.org/rss22/p089.html) · [저자 project/code](https://github.com/RLinf/RLinf/blob/main/docs/source-zh/rst_source/resources/release_v0.3.rst). Exact objective, constraints, success definition은 본문 수동 확인 필요.

## 본문 확인 (2026-12-07, arXiv v3)

- **문제**(§I): 두 가지다.
  - 시스템 효율: 시뮬레이터·추론·학습이 GPU를 두고 경쟁한다.
  - 비교: 모델·알고리즘·평가 프로토콜이 제각각이라 공정하게 비교하기 어렵다.

  알고리즘 비교와 실용 팁은 부차 기여다.
- **MDP:** POMDP와 할인 누적 보상으로 정의한다(§III-A 식 1). 보상의 구체적 형태는 적지 않았다. 최적화 목표와 평가 지표는 둘 다 "success_once"다. 한 번이라도 성공 상태에 도달하면 성공으로 센다(§V-C1, §IX-A).
- **평가 비대칭:** SFT 모델은 do_sample=False로, RL 모델은 do_sample=True로 평가하고 세 번씩 평가한다(§IX-A3).
- **설명되지 않은 차이:** LIBERO 출발 정책의 평가 평균은 42.09다(표 I(b), Long은 11.90). 그런데 학습 곡선은 약 73–98%에서 시작한다(§V-A 그림 8(c)). 저자는 이 차이를 설명하지 않는다. [본문](https://arxiv.org/html/2510.06710v3)
