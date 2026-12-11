# Parameter-Efficient Multi-Task Reinforcement Learning for Vision-Language-Action Models

> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-07, arXiv v1 §3·§5–§7, 표 1–3, 그림 2–3(절 번호는 논문 번호). 부록·한계 절은 없다. [서지와 저자](https://arxiv.org/abs/2611.39685) · [본문](https://arxiv.org/html/2611.39685v1)

- Year/Venue: 2026 / arXiv
- Authors: Xueyang Guo, Yihan Zhou, Jiayu Qu, Hongrui Zhu, Mingcong Li, Xu Yang, Jiale Chen, Yilin Mo
- Primary track: VLA and generalist robot policies
- Tier: REFERENCE
- Tags: VLA, online-RL, multi-task-RL, parameter-efficient, flow-matching
- Official paper: https://arxiv.org/abs/2611.39685
- Code/Project: not identified

## 연구 질문과 기여

동결한 백본 위에 어댑터를 두고 VLA를 다과제 온라인 RL로 후학습할 때, 어댑터 구조 사이의 성능 차이가 용량에서 오는지 아니면 갱신 한 번의 정책 이동량(step)에서 오는지를 같은 조건에서 가른다. 설정은 π0.5의 MetaWorld MT50(50과제 동시)과 OpenVLA-OFT 7.54B의 LIBERO-90(90과제 동시)이다(§1·§3·§5.1).

π0.5는 VL prefix를 동결하고 action expert의 선형 projection 126개를 Flow-SDE PPO로 갱신한다. OpenVLA-OFT는 critic 없는 GRPO로 300 iteration 갱신한다(§5.1). 비교 대상은 Full RL(FP32 master), LoRA r=64, GSE, 제안법 PE-RL이다. PE-RL은 사전학습 가중치의 주 입력 방향으로 0-잔차 초기화한 rank-4 어댑터 하나와, 정책 step을 목표 구간에 맞추는 폐루프 학습률 조절로 이루어지며, 전체 파라미터의 0.5% 미만을 갱신한다(표 1·2).

## 평가 범위

MT50(Peak/Late Mean/Worst-10 %): SFT 50.0/—/1.0, Full RL 74.0/70.5/15.7, LoRA r=64 63.2/61.3/4.5, PE-RL 76.0/70.6/19.5. LIBERO-90: SFT 80.1/—/33.0, Full RL 96.0/95.3/75.7, LoRA 92.1/91.2/61.3, PE-RL 96.4/95.8/78.0(표 1·2). 같은 정책 step δ*를 만드는 학습률은 구조마다 최대 65배 다르다. step을 맞추면 rank를 64배 바꿔도 Late Mean 차이가 0.8%p 안이다(§3.2–3.3, 그림 2, 표 3). 단일 iteration 기울기는 표본 잡음이 지배한다. split-half 기울기 잡음 규모 B_simple ≳ 3×10^4 chunk로 rollout batch 5,120의 거의 열 배이고, PPO 갱신 한 번 뒤 advantage와 확률비 변화의 상관은 자기 batch에서 0.24–0.28로 advantage를 섞은 sham 갱신과 같으며 held-out rollout에서는 −0.004–0.003으로 사라진다. 여러 갱신에 걸쳐 공유 신호만 쌓인다(§6.1, 그림 3). 기본 혼합정밀에서는 projection 원소의 91–97%(MetaWorld·ManiSkill·CALVIN)가 SFT와 비트 단위로 같다. FP32 master를 두면 갱신 밀도가 93%로 회복된다. 이식 시험에서 기본 BF16 Full RL(71.2%)은 timestep 모듈만 이식해도 71.1%였고, FP32 master Full RL(74.0%)은 projection만 이식하면 67.9%였다(§6.2). [원문 및 평가 절](https://arxiv.org/html/2611.39685v1)

## 선정 근거

BS-001(T3-D1)의 H2·H6 근거다. 3B급 flow VLA의 다과제 PPO에서 세 가지를 측정한다. 단일 갱신의 기울기는 표본 잡음에 지배된다. 신호는 갱신을 거듭해야 쌓인다. 과대한 step은 정책 공간의 확산을 키운다. 같은 논문에 기본 bf16 혼합정밀이 실제로 움직이는 파라미터를 timestep 모듈로 제한한다는 측정도 있다. rank를 64배 바꿔도 결과가 거의 같아, 용량 간섭(H1)에는 불리한 정황이다. 다만 과제별 붕괴는 재지 않았다.
