# RLinf-VLA: A Unified and Efficient Framework for Reinforcement Learning of Vision-Language-Action Models

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-07, arXiv v3 본문 §III–§VI, 표 I–III, 부록 VII–X를 확인해 맨 아래 "본문 확인" 절에 적었다. 그 위 서술은 2026-10 초록 기반 기록이다. [본문](https://arxiv.org/html/2510.06710v3)
> Source audit: 공식 abstract/project 수준; 실제 정독 및 코드 실행은 미확인.

## Paper-supported conclusion

### What the Source Supports

VLA/RL/simulator 공통 interface와 rendering·inference·training 자원 할당 구조를 제공한다.

RSS abstract는 LIBERO, ManiSkill, RoboTwin simulation에서 training efficiency와 policy 성능을 비교한다.

근거: [공식 paper/abstract](https://www.roboticsproceedings.org/rss22/p089.html) · [저자 project/code](https://github.com/RLinf/RLinf/blob/main/docs/source-zh/rst_source/resources/release_v0.3.rst). 이는 논문의 abstract/project 주장 범위이며 독립 재현 결과가 아니다.

### Evidence Boundary

Exact assumptions·negative results·transfer limits는 본문 확인 필요. 특히 Model별 action interface, GPU utilization 산정, asynchronous policy lag은 아직 확정하지 않았다.

## Researcher interpretation

### Reusable Lesson in the Robotics Loop

Current trend / system. 여러 VLA·RL 알고리즘·시뮬레이터를 비교할 공통 interface와 resource allocation을 제공한다. SimpleVLA-RL 및 ConRFT 실험을 설계할 때 algorithm 효과와 시스템 throughput을 분리하는 데 유용하다. 공식 RSS title은 RLinf-VLA다.

### Dependency and Evolution

OFT/π0 + SimpleVLA-RL → RLinf-VLA; USER는 real-world system 비교.

이 연결은 개념적 읽기·비교 경로다. 직접 citation 또는 검증된 derivation 관계라는 뜻은 아니다.

### Minimal Reproduction

동일 policy/algorithm/task에서 scheduling만 바꾸고 samples/sec·wall-clock time·고정 step 성공률을 보고한다.

실행 전 source의 data split, checkpoint, reward·reset 접근과 metric 정의를 고정한다. 아직 실행한 실험은 없다.

### Research Gap and Falsifiable Question

GPU·environment step budget을 고정하면 resource scheduling의 이득이 algorithm 성능 차이와 분리되는가?

**Reject / revise:** 위 matched comparison에서 목표 성능이나 검증하려는 이득이 재현되지 않으면 가설을 기각한다. 추가 data·privileged input·compute 차이로만 설명되면 방법 효과의 주장을 수정한다.

## 본문 확인 (2026-12-07, arXiv v3)

### 논문이 뒷받침하는 것

- ManiSkill에서는 PPO가 GRPO보다 높고 안정적이었다(§V-A, 표 I(a), ID 기준).
  - OpenVLA: 53.91 → GRPO 84.38, PPO 96.09.
  - OpenVLA-OFT: 28.13 → GRPO 94.14, PPO 97.66.
- 성공률 필터가 없는 GRPO는 OpenVLA·ManiSkill에서 약 400 step 부근에 무너졌다. OFT에서는 필터 효과가 약했다(§V-C).
- valid action mask와 길이 정규화의 이득은 과제마다 달랐다(§V-C).
- 저자가 적은 한계: 따로 한계 절은 없다. 본문에 흩어진 서술은 다음과 같다.
  - off-policy RL을 VLA에 안정적으로 쓰는 것은 열린 문제다(§IV-B3).
  - 실물 실험은 규모가 작다. 서랍 닫기 한 과제에서 SFT와 RL이 모두 8/10이었다(§V-D).

### 연구자 해석 [추론]

- 학습 시드 수를 적지 않았다. 과제별 결과는 RoboTwin 6과제(표 I(c))에만 있다.
- LIBERO 130과제를 한 정책으로 학습했지만 suite 단위로만 보고한다. 그래서 집계 아래에서 과제가 무너졌는지는 알 수 없다. [BS-001](../../../research/blindspots/BS-001.md) §4의 비판과 같은 공백이다.
- LIBERO에서는 GRPO만 돌렸다. 그러니 LIBERO의 PPO·GRPO 비교 근거로는 쓸 수 없다.
