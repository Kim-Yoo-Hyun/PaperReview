# Uncertainty-Gated Exploration Noise Suppresses Task Collapse in Online RL Fine-Tuning of a Flow-Matching Vision-Language-Action Policy

> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-05, arXiv v1 §3–§8, 표 1, 부록 E·E.1·G. [서지와 저자](https://arxiv.org/abs/2609.28838) · [본문](https://arxiv.org/html/2609.28838v1)

- Year/Venue: 2026 / arXiv
- Authors: Mehmet Turan Yardımcı, Yunus Emre Çoğurcu
- Primary track: VLA and generalist robot policies
- Tier: REFERENCE
- Tags: Vision-Language-Action, online-RL, flow-matching, task-collapse, small-VLA
- Official paper: https://arxiv.org/abs/2609.28838
- Code/Project: 논문 전용 공개 구현은 익명 보충 자료로만 언급됨(공개 저장소 미확인).

## 연구 질문과 기여

사전학습한 flow-matching VLA를 온라인 RL로 계속 갱신하면 평균 성공률은 유지되는 듯 보여도 개별 과제의 능력이 무너진다. 저자들은 이를 task collapse(과제 성공률이 그 과제의 BC 성공률 절반 아래로 떨어짐)로 정의하고, 탐색 노이즈 정책 한 변수만 바꿔 측정한다.

LIBERO-10에서 BC로 미세조정한 SmolVLA(450M)를 Flow-SDE 표본화(denoising 10단계마다 가우시안 노이즈 σ)와 PPO로 갱신한다. 세 arm은 고정 σ=0.25, ReinFlow식 학습 노이즈([0.10, 0.24]), 그리고 RND 신규성과 critic 값·앙상블 분산으로 σ를 {0.12, 0.30, 0.36, 0.42} 중에서 고르는 불확실성 게이트 제어기다. 학습 대상은 action expert 전체(98.2M+1.6M), VLM의 LoRA(0.8M), value head(0.4M)이고 350.2M은 동결한다. 참조 레시피를 따라 bfloat16 in-place로 갱신하며 fp32 master copy는 없다. actor 학습률 5×10^-6, critic 10^-4, 14개 환경, outer iteration 200회×2044 표본×optimizer step 4회다.

## 평가 범위

LIBERO-10의 7과제(1,2,3,5,6,7,9)를 과제당 30회(210 episode, horizon 480)로 20 iteration마다 평가하고, arm마다 시드 3개를 돌렸다. 마지막 다섯 스캔을 합친 성공률은 제어기 0.585·0.564·0.589(무너진 과제 0/7), 고정 노이즈 0.316·0.472·0.510(4/7·1/7·0/7), 학습 노이즈 0.317·0.169·0.262(4/7·6/7·5/7)이고, BC 기준값은 0.648이다. 어느 arm도 BC를 넘지 못했다. bfloat16에서는 세 iteration 동안 action expert 원소의 96.02%가 비트 단위로 그대로였다. 시드 1개의 fp32 master copy 시험에서는 같은 학습률에서 제어기 0.283(3/7), 고정 노이즈 0.086(7/7)으로 더 크게 무너졌다. [원문 및 평가 절](https://arxiv.org/html/2609.28838v1)

## 선정 근거

목표 트리 T3-D1(VLM 기반 1B 이하 VLA를 자기 경험 RL로 BC 위로 올린다)의 직접 실패 근거다. 0.45B VLM 기반 flow VLA가 사람 개입 없는 온라인 RL에서 BC를 넘지 못하고 과제가 무너진 측정이며, 블라인드 스팟 BS-001의 핵심 근거로 등록한다.
