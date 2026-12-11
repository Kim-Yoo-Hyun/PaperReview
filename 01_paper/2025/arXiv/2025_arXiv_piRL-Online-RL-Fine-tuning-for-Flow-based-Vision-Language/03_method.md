# πRL: Online RL Fine-tuning for Flow-based Vision-Language-Action Models

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-07, arXiv v3 본문 §4–§6과 부록 B–J를 확인해 맨 아래 "본문 확인" 절에 적었다. 그 위 서술은 2026-11 초록 기반 기록이다. [본문](https://arxiv.org/html/2510.25889v3)
> Source audit: 공식 abstract/project 수준; 실제 정독 및 코드 실행은 미확인.

## Method in One Sentence

Flow-Noise의 학습 가능한 noise 과정과 Flow-SDE의 ODE–SDE 변환을 대안으로 제시한다.

## Observation–State–Action Interface

Flow denoising과 environment interaction의 확률적 정책 인터페이스.

## Pipeline and Optimization Boundary

위 pipeline은 abstract/project에서 확인한 module 연결이다. Exact loss/control law, gradient estimator, optimizer와 hyperparameter는 아직 확인하지 않았다.

## Training vs Inference

학습·추론 구분을 위해 확인할 항목: Flow-Noise/Flow-SDE 구분, likelihood 집계, normalizer와 update budget.

Source가 명시한 evaluation 범위: 여러 benchmark에서 ID/OOD 개선을 보고한다. 접촉 강성 학습 효과를 직접 입증한 것은 아니다.

## Temporal and Runtime Contract

Action horizon, denoising/rollout horizon, memory 길이, policy inference rate와 실제 controller rate의 수치 및 관계는 본문에서 별도로 확인한다.

## Method-Specific Comparison — Researcher Interpretation

같은 source/초기화에서 action dimension별 log-prob·entropy·학습 비용을 확인한다.

위 비교는 제안한 실험이며 논문이 수행한 ablation을 뜻하지 않는다.

## Evidence Anchor

[공식 paper/abstract](https://arxiv.org/abs/2510.25889) · [저자 project/code](https://github.com/RLinf/RLinf). 수식·세부 구현·코드 실행은 미검증이다.

## 본문 확인 (2026-12-07, arXiv v3)

- 갱신 범위: SFT는 3.3B 전체를 학습한다. RL은 VLM을 동결하고 300M action expert만 전체 갱신한다(LoRA 아님). 저자는 GPU 메모리와 "RL은 행동 일반화에 더 기여한다"는 RL4VLA의 결과를 이유로 든다(부록 B.2). VLM LoRA는 ablation에만 썼다(부록 F.2).
- 정밀도: 보고하지 않았다(본문에서 bf16·precision·float를 검색).
- critic: actor와 공유한다. π0.5는 VLM 출력에 붙인다. π0는 action expert에 붙이고 denoising 경로에 걸쳐 평균한다(§4.3.2 식 16, 그림 4).
- 알고리즘: 주 결과는 모두 PPO다(GAE, chunk 단위 보상). GRPO는 LIBERO Flow-SDE 비교에만 썼다(부록 F.1 표 9).
- LIBERO 하이퍼파라미터(부록 J 표 11):
  - 규모: 병렬 환경 64, 전역 배치 2048, rollout epoch 8, train epoch 500.
  - 학습률: actor 5×10^-6, critic 10^-4.
  - PPO: clip 0.2, γ 0.99, λ 0.95. 엔트로피 0.005는 Flow-Noise만 쓴다.
  - denoising 단계 K: π0 4, π0.5 3–5.
  - 행동 길이: 예측 horizon은 π0 50, π0.5 10이다. 실행 chunk는 5이고 Long만 10이다.
  - 노이즈: Flow-SDE a=0.5, π0.5 Object·Goal만 0.3이다.
- 연산: H100 80GB 8장에 환경·rollout·actor를 함께 두고 순차 실행한다(부록 B.2). 벽시계·GPU 시간은 보고하지 않았다.
- 학습 단위 [추론]: 본문에 명시는 없다. 다만 suite마다 하이퍼파라미터가 다르고(표 11) π0 Long은 SFT도 따로라, RL은 suite별로 따로 돌렸다고 본다. 그러면 run 하나가 10과제를 함께 학습한다. [본문](https://arxiv.org/html/2510.25889v3)
