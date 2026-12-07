# Insights — Uncertainty-Gated Exploration Noise Suppresses Task Collapse in Online RL Fine-Tuning of a Flow-Matching Vision-Language-Action Policy

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-05, arXiv v1 §3–§8, 표 1, 부록 E·E.1·G. [서지와 저자](https://arxiv.org/abs/2609.28838) · [본문](https://arxiv.org/html/2609.28838v1)

## Paper-supported conclusion

LIBERO-10에서 BC로 미세조정한 SmolVLA(450M)를 Flow-SDE 표본화(denoising 10단계마다 가우시안 노이즈 σ)와 PPO로 갱신한다. 세 arm은 고정 σ=0.25, ReinFlow식 학습 노이즈([0.10, 0.24]), 그리고 RND 신규성과 critic 값·앙상블 분산으로 σ를 {0.12, 0.30, 0.36, 0.42} 중에서 고르는 불확실성 게이트 제어기다. 학습 대상은 action expert 전체(98.2M+1.6M), VLM의 LoRA(0.8M), value head(0.4M)이고 350.2M은 동결한다. 참조 레시피를 따라 bfloat16 in-place로 갱신하며 fp32 master copy는 없다. actor 학습률 5×10^-6, critic 10^-4, 14개 환경, outer iteration 200회×2044 표본×optimizer step 4회다. [원문 및 평가 절](https://arxiv.org/html/2609.28838v1)

## Researcher interpretation

목표 트리 T3-D1(VLM 기반 1B 이하 VLA를 자기 경험 RL로 BC 위로 올린다)의 직접 실패 근거다. 0.45B VLM 기반 flow VLA가 사람 개입 없는 온라인 RL에서 BC를 넘지 못하고 과제가 무너진 측정이며, 블라인드 스팟 BS-001의 핵심 근거로 등록한다.

- 출발 정책: LIBERO-10에서 BC로 미세조정한 SmolVLA(450M). [pr-0915 · 원문](https://arxiv.org/html/2609.28838v1)
- Flow-SDE 표본화와 비교 기준 예산(π0 Flow-Noise, LIBERO)을 이 연구가 인용. [pr-1171 · 원문](https://arxiv.org/html/2609.28838v1)
- 학습 노이즈 arm이 따른 ReinFlow 방식. [pr-1116 · 원문](https://arxiv.org/html/2609.28838v1)

## 최소 비교 실험

같은 레시피(Flow-SDE PPO, bfloat16, LIBERO-10, 같은 출발 성공률)에서 모델 크기만 바꾸거나, 다과제 대신 단일 과제로 갱신해 과제 붕괴가 크기·과제 간 간섭 중 어디에서 오는지 가른다.
