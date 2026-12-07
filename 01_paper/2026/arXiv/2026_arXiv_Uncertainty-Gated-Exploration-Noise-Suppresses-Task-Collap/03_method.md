# Method — Uncertainty-Gated Exploration Noise Suppresses Task Collapse in Online RL Fine-Tuning of a Flow-Matching Vision-Language-Action Policy

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-05, arXiv v1 §3–§8, 표 1, 부록 E·E.1·G. [서지와 저자](https://arxiv.org/abs/2609.28838) · [본문](https://arxiv.org/html/2609.28838v1)

## 관측과 출력

입력은 카메라 2대 영상, 고유감각, 언어 지시다. 출력은 50 step×32차원(패딩) 행동 chunk이고, 앞 5 step×7차원을 open loop로 실행하며 그 log-density가 PPO 비율에 들어간다. 평가도 SDE 표본화(σ_eval=0.25)로 한다.

## 학습·실행 방법

LIBERO-10에서 BC로 미세조정한 SmolVLA(450M)를 Flow-SDE 표본화(denoising 10단계마다 가우시안 노이즈 σ)와 PPO로 갱신한다. 세 arm은 고정 σ=0.25, ReinFlow식 학습 노이즈([0.10, 0.24]), 그리고 RND 신규성과 critic 값·앙상블 분산으로 σ를 {0.12, 0.30, 0.36, 0.42} 중에서 고르는 불확실성 게이트 제어기다. 학습 대상은 action expert 전체(98.2M+1.6M), VLM의 LoRA(0.8M), value head(0.4M)이고 350.2M은 동결한다. 참조 레시피를 따라 bfloat16 in-place로 갱신하며 fp32 master copy는 없다. actor 학습률 5×10^-6, critic 10^-4, 14개 환경, outer iteration 200회×2044 표본×optimizer step 4회다.

- 출발 정책: LIBERO-10에서 BC로 미세조정한 SmolVLA(450M). [pr-0915 · 원문](https://arxiv.org/html/2609.28838v1)
- Flow-SDE 표본화와 비교 기준 예산(π0 Flow-Noise, LIBERO)을 이 연구가 인용. [pr-1171 · 원문](https://arxiv.org/html/2609.28838v1)
- 학습 노이즈 arm이 따른 ReinFlow 방식. [pr-1116 · 원문](https://arxiv.org/html/2609.28838v1)
