# RLinf-VLA: A Unified and Efficient Framework for Reinforcement Learning of Vision-Language-Action Models

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-07, arXiv v3 본문 §III–§VI, 표 I–III, 부록 VII–X를 확인해 맨 아래 "본문 확인" 절에 적었다. 그 위 서술은 2026-10 초록 기반 기록이다. [본문](https://arxiv.org/html/2510.06710v3)
> Source audit: 공식 abstract/project 수준; 실제 정독 및 코드 실행은 미확인.

## Method in One Sentence

VLA/RL/simulator 공통 interface와 rendering·inference·training 자원 할당 구조를 제공한다.

## Observation–State–Action Interface

Simulator observation/reward → VLA rollout → training worker; resource allocation과 policy interface를 분리한다.

## Pipeline and Optimization Boundary

위 pipeline은 abstract/project에서 확인한 module 연결이다. Exact loss/control law, gradient estimator, optimizer와 hyperparameter는 아직 확인하지 않았다.

## Training vs Inference

학습·추론 구분을 위해 확인할 항목: Model별 action interface, GPU utilization 산정, asynchronous policy lag.

Source가 명시한 evaluation 범위: RSS abstract는 LIBERO, ManiSkill, RoboTwin simulation에서 training efficiency와 policy 성능을 비교한다.

## Temporal and Runtime Contract

Action horizon, denoising/rollout horizon, memory 길이, policy inference rate와 실제 controller rate의 수치 및 관계는 본문에서 별도로 확인한다.

## Method-Specific Comparison — Researcher Interpretation

동일 policy/algorithm/task에서 scheduling만 바꾸고 samples/sec·wall-clock time·고정 step 성공률을 보고한다.

위 비교는 제안한 실험이며 논문이 수행한 ablation을 뜻하지 않는다.

## Evidence Anchor

[공식 paper/abstract](https://www.roboticsproceedings.org/rss22/p089.html) · [저자 project/code](https://github.com/RLinf/RLinf/blob/main/docs/source-zh/rst_source/resources/release_v0.3.rst). 수식·세부 구현·코드 실행은 미검증이다.

## 본문 확인 (2026-12-07, arXiv v3)

- **대상 모델:** OpenVLA(단일 행동)와 OpenVLA-OFT(chunk 8 또는 25)다. π 계열과 MLP는 부록의 확장성 시연에만 나온다(§X-A, 그림 16). 파라미터 수와 정밀도는 적지 않았다.
- **갱신 범위:** LoRA다. 표 III에서 ManiSkill·RoboTwin은 True이고 LIBERO 칸은 비어 있다. LoRA 없이 GRPO를 학습률 10^-4로 돌리면 성공률이 0으로 무너졌고, 10^-5에서는 안정적이었다(§X-C).
- **어드밴티지 단위:** chunk 단위와 action 단위가 있다. chunk 단위는 chunk 전체를 한 macro-action으로 보고 보상을 합해 어드밴티지를 공유한다. log-prob는 chunk·action·token 단위다(§IV-C1, 표 II).
- **PPO critic:** actor와 파라미터를 공유하고, VLA의 언어 모델 부분에 가벼운 value head를 붙인다(RL4VLA 방식). 출력은 action 단위면 C차원, chunk 단위면 스칼라다. 저자는 action 단위가 일관되게 낫다고 적었다(§IV-C2). GAE는 γ 0.99, λ 0.95다(표 III).
- **GRPO**(§IV-C3, §VII-C, §VIII-C2, 표 III):
  - 그룹: 같은 초기 상태에서 궤적 G=8개를 모은다.
  - 어드밴티지: 궤적 총보상을 그룹 안에서 표준화해, 모든 시점에 같은 값을 준다(식 10).
  - 필터: 그룹 안 궤적이 모두 성공이거나 모두 실패면 그 그룹을 버린다.
  - 손실: 궤적마다 성공 시점까지의 길이로 나눈 뒤 그룹 평균을 낸다(식 12). 성공 뒤 시점은 손실에서 뺀다(valid action mask).
  - clip: (0.2, 0.28).
- **LIBERO 설정**(표 III):
  - 5개 suite 130과제를 GRPO로 한 모델에 함께 학습한다.
  - 병렬 환경 64, rollout epoch 64, group 8, chunk 8, 전역 배치 16384, 학습률 2×10^-5.
  - 성능 실험의 GPU 수·시간·총 step은 적지 않았다. GPU는 효율 실험에서만 밝혔다(H100 80GB 8·16·32장, §IX-B3).
- **ManiSkill 설정**(표 III): 25과제다. PPO는 환경 128·group 1, GRPO는 환경 256·group 8이고, 전역 배치는 640이다. [본문](https://arxiv.org/html/2510.06710v3)
