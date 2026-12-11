# Method — Parameter-Efficient Multi-Task Reinforcement Learning for Vision-Language-Action Models

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-07, arXiv v1 §3·§5–§7, 표 1–3, 그림 2–3(절 번호는 논문 번호). 부록·한계 절은 없다. [서지와 저자](https://arxiv.org/abs/2611.39685) · [본문](https://arxiv.org/html/2611.39685v1)

## 관측과 출력

관측과 행동은 기반 정책(π0.5, OpenVLA-OFT)의 것을 그대로 쓴다. 바꾸는 것은 갱신 대상 파라미터와, 학습률이 정책 step으로 바뀌는 비율뿐이다. MetaWorld의 rollout batch는 5,120 chunk다. 평가는 모든 과제에 걸친 고정 reset 512 episode이고, MT50이면 과제당 약 10회다(§5.1·§6.1).

## 학습·실행 방법

π0.5는 VL prefix를 동결하고 action expert의 선형 projection 126개를 Flow-SDE PPO로 갱신한다. OpenVLA-OFT는 critic 없는 GRPO로 300 iteration 갱신한다(§5.1). 비교 대상은 Full RL(FP32 master), LoRA r=64, GSE, 제안법 PE-RL이다. PE-RL은 사전학습 가중치의 주 입력 방향으로 0-잔차 초기화한 rank-4 어댑터 하나와, 정책 step을 목표 구간에 맞추는 폐루프 학습률 조절로 이루어지며, 전체 파라미터의 0.5% 미만을 갱신한다(표 1·2).
