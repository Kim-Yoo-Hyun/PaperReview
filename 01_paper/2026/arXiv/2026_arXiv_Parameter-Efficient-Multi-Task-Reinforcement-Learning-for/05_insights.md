# Insights — Parameter-Efficient Multi-Task Reinforcement Learning for Vision-Language-Action Models

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-07, arXiv v1 §3·§5–§7, 표 1–3, 그림 2–3(절 번호는 논문 번호). 부록·한계 절은 없다. [서지와 저자](https://arxiv.org/abs/2611.39685) · [본문](https://arxiv.org/html/2611.39685v1)

## Paper-supported conclusion

π0.5는 VL prefix를 동결하고 action expert의 선형 projection 126개를 Flow-SDE PPO로 갱신한다. OpenVLA-OFT는 critic 없는 GRPO로 300 iteration 갱신한다(§5.1). 비교 대상은 Full RL(FP32 master), LoRA r=64, GSE, 제안법 PE-RL이다. PE-RL은 사전학습 가중치의 주 입력 방향으로 0-잔차 초기화한 rank-4 어댑터 하나와, 정책 step을 목표 구간에 맞추는 폐루프 학습률 조절로 이루어지며, 전체 파라미터의 0.5% 미만을 갱신한다(표 1·2). [원문 및 평가 절](https://arxiv.org/html/2611.39685v1)

## Researcher interpretation

BS-001(T3-D1)의 H2·H6 근거다. 3B급 flow VLA의 다과제 PPO에서 세 가지를 측정한다. 단일 갱신의 기울기는 표본 잡음에 지배된다. 신호는 갱신을 거듭해야 쌓인다. 과대한 step은 정책 공간의 확산을 키운다. 같은 논문에 기본 bf16 혼합정밀이 실제로 움직이는 파라미터를 timestep 모듈로 제한한다는 측정도 있다. rank를 64배 바꿔도 결과가 거의 같아, 용량 간섭(H1)에는 불리한 정황이다. 다만 과제별 붕괴는 재지 않았다.

## 최소 비교 실험

같은 출발 정책과 표본 예산에서 학습률만 바꿔 갱신당 과제별 정책 KL을 맞춘다. 그다음 과제별 성공률과 붕괴 수가 parameterization보다 정책 step에 따라 갈리는지 본다.
