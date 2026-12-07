# Problem — Uncertainty-Gated Exploration Noise Suppresses Task Collapse in Online RL Fine-Tuning of a Flow-Matching Vision-Language-Action Policy

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-05, arXiv v1 §3–§8, 표 1, 부록 E·E.1·G. [서지와 저자](https://arxiv.org/abs/2609.28838) · [본문](https://arxiv.org/html/2609.28838v1)

## 문제와 검증 범위

사전학습한 flow-matching VLA를 온라인 RL로 계속 갱신하면 평균 성공률은 유지되는 듯 보여도 개별 과제의 능력이 무너진다. 저자들은 이를 task collapse(과제 성공률이 그 과제의 BC 성공률 절반 아래로 떨어짐)로 정의하고, 탐색 노이즈 정책 한 변수만 바꿔 측정한다.

LIBERO-10의 7과제(1,2,3,5,6,7,9)를 과제당 30회(210 episode, horizon 480)로 20 iteration마다 평가하고, arm마다 시드 3개를 돌렸다. 마지막 다섯 스캔을 합친 성공률은 제어기 0.585·0.564·0.589(무너진 과제 0/7), 고정 노이즈 0.316·0.472·0.510(4/7·1/7·0/7), 학습 노이즈 0.317·0.169·0.262(4/7·6/7·5/7)이고, BC 기준값은 0.648이다. 어느 arm도 BC를 넘지 못했다. bfloat16에서는 세 iteration 동안 action expert 원소의 96.02%가 비트 단위로 그대로였다. 시드 1개의 fp32 master copy 시험에서는 같은 학습률에서 제어기 0.283(3/7), 고정 노이즈 0.086(7/7)으로 더 크게 무너졌다. [원문 및 평가 절](https://arxiv.org/html/2609.28838v1)
