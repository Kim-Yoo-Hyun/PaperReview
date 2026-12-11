# πRL: Online RL Fine-tuning for Flow-based Vision-Language-Action Models

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-07, arXiv v3 본문 §4–§6과 부록 B–J를 확인해 맨 아래 "본문 확인" 절에 적었다. 그 위 서술은 2026-11 초록 기반 기록이다. [본문](https://arxiv.org/html/2510.25889v3)
> Source audit: 공식 abstract/project 수준; 실제 정독 및 코드 실행은 미확인.

## Paper-supported conclusion

### What the Source Supports

Flow-Noise의 학습 가능한 noise 과정과 Flow-SDE의 ODE–SDE 변환을 대안으로 제시한다.

여러 benchmark에서 ID/OOD 개선을 보고한다. 접촉 강성 학습 효과를 직접 입증한 것은 아니다.

근거: [공식 paper/abstract](https://arxiv.org/abs/2510.25889) · [저자 project/code](https://github.com/RLinf/RLinf). 이는 논문의 abstract/project 주장 범위이며 독립 재현 결과가 아니다.

### Evidence Boundary

Exact assumptions·negative results·transfer limits는 본문 확인 필요. 특히 Flow-Noise/Flow-SDE 구분, likelihood 집계, normalizer와 update budget은 아직 확정하지 않았다.

## Researcher interpretation

### Reusable Lesson in the Robotics Loop

현재 π₀ Flow-SDE/PPO backend의 likelihood·탐색 정의를 이해할 직접 prerequisite다.

### Dependency and Evolution

π₀/π₀.₅와 PPO·flow RL을 연결한다. RLinf-VLA 시스템 논문과 identity가 다른 방법 논문이다..

이 연결은 개념적 읽기·비교 경로다. 직접 citation 또는 검증된 derivation 관계라는 뜻은 아니다.

### Minimal Reproduction

같은 source/초기화에서 action dimension별 log-prob·entropy·학습 비용을 확인한다.

실행 전 source의 data split, checkpoint, reward·reset 접근과 metric 정의를 고정한다. 아직 실행한 실험은 없다.

### Research Gap and Falsifiable Question

추가 gain 차원의 정책 비율·탐색 비용을 motion-only 기준과 공정하게 맞출 수 있는가?

**Reject / revise:** 위 matched comparison에서 목표 성능이나 검증하려는 이득이 재현되지 않으면 가설을 기각한다. 추가 data·privileged input·compute 차이로만 설명되면 방법 효과의 주장을 수정한다.

## 본문 확인 (2026-12-07, arXiv v3)

### 논문이 뒷받침하는 것

- 3.3B flow VLA의 action expert(300M)만 PPO로 갱신해도, LIBERO suite 집계가 few-shot SFT에서 크게 오른다(표 3). 모두 run 하나의 값이다.
- LIBERO에서는 critic이 있는 PPO가 critic 없는 GRPO보다 높았다. 차이는 Goal·Long에서 컸다(표 9).
- 저자 해석: RL의 이득은 행동 수준의 다듬기에 머물고, 과제 간 일반화를 넓히지는 않는다(§5.2.2).

### 연구자 해석 [추론]

- [BS-001](../../../research/blindspots/BS-001.md)의 크기 비교: πRL의 "3.3B"는 전체 크기이고, RL로 갱신한 것은 300M action expert다. pr-1261의 SmolVLA는 action expert·LoRA·value head 101.1M을 갱신하고 350.2M을 동결했다. 두 결과의 차이를 모델 크기로 읽으면, 갱신 파라미터는 약 3배, 동결 VLM은 약 9배 차이다.
- 통계 공백: 시드·분산·과제별 결과가 없다. 그래서 집계 개선 아래에서 과제가 무너졌는지(T3-D1 판정)는 이 논문으로 정할 수 없다.
- critic의 역할: 3B π 계열에서는 critic이 있는 쪽이 더 높았다. 따라서 critic 없는 방법의 1B 이하 양성 사례를 critic 편향(H5)의 반증으로 읽을 때는 이 결과와 함께 본다.
