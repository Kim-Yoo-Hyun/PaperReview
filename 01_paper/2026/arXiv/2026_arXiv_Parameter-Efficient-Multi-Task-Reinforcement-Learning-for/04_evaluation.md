# Evaluation — Parameter-Efficient Multi-Task Reinforcement Learning for Vision-Language-Action Models

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-07, arXiv v1 §3·§5–§7, 표 1–3, 그림 2–3(절 번호는 논문 번호). 부록·한계 절은 없다. [서지와 저자](https://arxiv.org/abs/2611.39685) · [본문](https://arxiv.org/html/2611.39685v1)

## 평가 조건

MT50(Peak/Late Mean/Worst-10 %): SFT 50.0/—/1.0, Full RL 74.0/70.5/15.7, LoRA r=64 63.2/61.3/4.5, PE-RL 76.0/70.6/19.5. LIBERO-90: SFT 80.1/—/33.0, Full RL 96.0/95.3/75.7, LoRA 92.1/91.2/61.3, PE-RL 96.4/95.8/78.0(표 1·2). 같은 정책 step δ*를 만드는 학습률은 구조마다 최대 65배 다르다. step을 맞추면 rank를 64배 바꿔도 Late Mean 차이가 0.8%p 안이다(§3.2–3.3, 그림 2, 표 3). 단일 iteration 기울기는 표본 잡음이 지배한다. split-half 기울기 잡음 규모 B_simple ≳ 3×10^4 chunk로 rollout batch 5,120의 거의 열 배이고, PPO 갱신 한 번 뒤 advantage와 확률비 변화의 상관은 자기 batch에서 0.24–0.28로 advantage를 섞은 sham 갱신과 같으며 held-out rollout에서는 −0.004–0.003으로 사라진다. 여러 갱신에 걸쳐 공유 신호만 쌓인다(§6.1, 그림 3). 기본 혼합정밀에서는 projection 원소의 91–97%(MetaWorld·ManiSkill·CALVIN)가 SFT와 비트 단위로 같다. FP32 master를 두면 갱신 밀도가 93%로 회복된다. 이식 시험에서 기본 BF16 Full RL(71.2%)은 timestep 모듈만 이식해도 71.1%였고, FP32 master Full RL(74.0%)은 projection만 이식하면 67.9%였다(§6.2). [원문 및 평가 절](https://arxiv.org/html/2611.39685v1)

## 해석할 때 확인할 조건

시드 수와 과제별 결과를 보고하지 않는다. Peak의 최대 선택 분산은 약 3%p, Late Mean의 run 간 폭은 약 1.5–2%p라고만 적었다. 그래서 50·90과제를 동시에 학습할 때 개별 과제가 무너졌는지는 이 논문으로 알 수 없다. 과제별로는 Worst-10과, step을 맞춘 조건 사이의 과제별 성공 벡터 상관(ρ=0.93–0.98)만 있다. GPU·벽시계·병렬 환경 수도 보고하지 않는다.

## 저자가 밝힌 한계

따로 한계 절은 없다. 결론에서 두 가지를 적었다. 물리 로봇에서는 환경 상호작용이 많이 든다. rollout은 여전히 동결한 전체 정책을 실행한다(§7). [원문](https://arxiv.org/html/2611.39685v1)
