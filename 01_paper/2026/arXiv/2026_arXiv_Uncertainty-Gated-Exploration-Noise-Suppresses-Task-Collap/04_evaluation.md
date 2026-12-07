# Evaluation — Uncertainty-Gated Exploration Noise Suppresses Task Collapse in Online RL Fine-Tuning of a Flow-Matching Vision-Language-Action Policy

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-05, arXiv v1 §3–§8, 표 1, 부록 E·E.1·G. [서지와 저자](https://arxiv.org/abs/2609.28838) · [본문](https://arxiv.org/html/2609.28838v1)

## 평가 조건

LIBERO-10의 7과제(1,2,3,5,6,7,9)를 과제당 30회(210 episode, horizon 480)로 20 iteration마다 평가하고, arm마다 시드 3개를 돌렸다. 마지막 다섯 스캔을 합친 성공률은 제어기 0.585·0.564·0.589(무너진 과제 0/7), 고정 노이즈 0.316·0.472·0.510(4/7·1/7·0/7), 학습 노이즈 0.317·0.169·0.262(4/7·6/7·5/7)이고, BC 기준값은 0.648이다. 어느 arm도 BC를 넘지 못했다. bfloat16에서는 세 iteration 동안 action expert 원소의 96.02%가 비트 단위로 그대로였다. 시드 1개의 fp32 master copy 시험에서는 같은 학습률에서 제어기 0.283(3/7), 고정 노이즈 0.086(7/7)으로 더 크게 무너졌다. [원문 및 평가 절](https://arxiv.org/html/2609.28838v1)

## 해석할 때 확인할 조건

시드가 arm당 3개라 시드 수준 Fisher 검정의 최소 p가 0.100이다. 한 정책, 한 suite, 한 예산의 결과다. 저자는 개선이 없는 이유로 희소 보상과 환경 14개, 작은 정책의 취약성, LIBERO-10의 난도, bfloat16을 나란히 들지만 이 설계로는 분리할 수 없다고 적었다. fp32 시험은 학습률을 고정해 적정 fp32 학습률은 정하지 않았다.

## 저자가 밝힌 한계

어느 arm도 BC 기준값을 넘지 못했다. 한 VLA 정책, 동시에 학습한 LIBERO 7과제만 검증했다. bfloat16 in-place 갱신에서 fp32 적정 학습률은 정하지 않았다. 학습 노이즈 계열은 한 구성만 돌렸다(Flow-Noise 변형은 실행하지 않음). [원문](https://arxiv.org/html/2609.28838v1)
