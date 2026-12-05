# 이동, 전신 제어와 휴머노이드 gap 신호

짝 문서(분야 정리): [06_mobility.md](../../synthesis/06_mobility.md)

맨 위 신호 표가 이 문서의 기준이다. 형식과 채우는 시점은 [research/와 synthesis/의 역할](../README.md#research-vs-synthesis) 4번에 있다.

## 신호

| 신호 | 출처 | 후속 연구 확인 | 상태 |
|---|---|---|---|

## 옮긴 절 목록

2026-12-05에 짝 문서의 열린 질문·한계·공백 절을 원문 그대로 옮겼다. 연구자 해석(`CURATION-HYPOTHESIS`)이며 재개 승인이 아니다. 그 안의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#moved-verdicts-2026-12-05)로 다시 옮기고 절 머리에 링크를 남겼다. 서술 안의 TODO·주제 index·후보 번호 참조는 고정 커밋 `1c58a04`의 [TODO](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/TODO.md)와 [연구 주제 목록](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/work/research_topics/README.md) 기준이다.

| 절 | 옮겨 온 곳 |
|---|---|
| [접촉을 유지하는 이동 조작의 단일 VLA 강화학습](#접촉을-유지하는-이동-조작의-단일-vla-강화학습) | 06_mobility.md |
| [3D affordance와 whole-body 제어의 분리](#3d-affordance와-whole-body-제어의-분리) | 06_mobility.md |
| [정책 교체와 접근 조건](#정책-교체와-접근-조건) | 06_mobility.md |
| [GAP-THERMAL — 순간적으로 가능한 행동을 장시간 반복할 수 있는가?](#gap-thermal--순간적으로-가능한-행동을-장시간-반복할-수-있는가) | 06_mobility.md |
| [Ψ₀–AMO–SONIC의 비교 경계 — 2026-11-16에서 남은 질문](#ψ₀amosonic의-비교-경계--2026-11-16에서-남은-질문) | 06_mobility.md |

## 06_mobility.md 열린 질문에서 옮긴 서술

<a id="gap-mobile-contact-rl-2026"></a>
### 접촉을 유지하는 이동 조작의 단일 VLA 강화학습

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#mobility--접촉을-유지하는-이동-조작의-단일-vla-강화학습)로 옮겼다.

**2026-11-09 / GAP-MOBILE-CONTACT-RL / 3순위 예비 탐색 / CURATION-HYPOTHESIS.** [선정 범위](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_RL_ADDITIONAL_GAPS_2026-11-09.md#robotics-reorientation), [근거 R17–R20](../../work/sources/vla_rl_additional_gaps_2026-11-09.json). 기존 HANDOFF의 정지 후 정책 교체/도착점 재사용 질문을 재명명한 것이 아니다.

**질문:** 긴 서랍이나 문을 잡은 채 이동할 때, 한 VLA가 base와 arm의 행동을 함께 RL 후학습하여 접촉 상실·관절 한계·충돌을 줄일 수 있는가? Navigation 도착 성공이 아니라 **이동 중 조작 목표의 물리적 실행 가능성**을 측정한다. 처음부터 humanoid 균형까지 포함하지 않고, wheeled mobile manipulator의 한 과제로 좁힐 수 있다.

**강한 선행:** [MoTo, CoRL 2025](https://proceedings.mlr.press/v305/wu25c.html)는 interaction-aware docking과 base/arm의 물리적 trajectory feasibility를, [Mobi-π, CoRL 2025](https://proceedings.mlr.press/v305/yang25b.html)는 기존 조작 정책에 적합한 base pose를 다룬다. [WholeBodyVLA, ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ff7373914a96956f2a7cacbdf3b0b8d8-Abstract-Conference.html)는 latent VLA와 loco-manipulation용 RL 제어를 제시한다. [MobileVLA-R1](https://aigeeksgroup.github.io/MobileVLA-R1/)도 언어 조건부 mobile action과 RL 후학습을 다룬다. “navigation과 manipulation을 연결한다”, “VLA에 base action을 추가한다”는 공백이 아니다.

**남은 탐색:** 고정된 low-level servo 위에서 하나의 학습 정책이 base·arm reference를 출력할 때, 학습된 공동 적응이 coordinated whole-body MPC/IK·행동 모방·residual RL보다 낫게 만드는 접촉 조건은 무엇인가? WholeBodyVLA 등 본문/부록의 contact-maintenance 비교까지 확인하지 못해, 이 질문의 신규성은 접촉 후보보다 더 불확실하다. 사전 학습된 policy의 action space 확장 자체가 큰 구현 과제다.

비교는 task 성공과 함께 grasp/contact 유지, wrench, collision, joint-limit margin, base 이동 거리·소요 시간을 기록한다. Staged docking은 참고선이며 강한 기준선은 **base와 arm을 동시에 조정하는 고전 whole-body 제어**다. 정지 후 수행해도 충분한 task만 골라 통합 모델을 주장하지 않는다. 두 학습 정책을 한 이름으로 감싼 시스템은 사용자가 원하는 단일 행동 정책과 구별한다.

### 3D affordance와 whole-body 제어의 분리

[SAGA](../../2026/RA-L/2026_RA-L_SAGA-Open-World-Mobile-Manipulation-via-Structured-Afforda/01_overview.md)는 언어·point·시연을 3D affordance로 바꿔 quadrupedal manipulator를 조건화하는 비교 기준이다. Abstract/project 기반 해석이며, 여러 지시 형식 지원과 여러 embodiment로의 전이 입증을 구분한다. 같은 관측·skill/action budget에서 직접 목표 위치를 전달하는 단순 방식 이후 남는 이득은 무엇인가? HANDOFF의 상태 복원·정책 교체 효과를 이 논문으로 검증했다고 간주하지 않는다.

<a id="gap-handoff-2026"></a>

### 정책 교체와 접근 조건

복원한 조작 시작 상태와 실제 이동 후 도착 상태에서의 능력을 구별한다. [검토 결과](../../../02_research/00_topics/RESULTS.md#mobile_policy_transfer)

| 문헌 질문 | 비교에서 구별할 것 |
|---|---|
| VLA→저수준 command | 고정 controller의 command rate·delay·unsafe rejection과 controller 교체 효과 |
| Whole-body contact | Motion tracking과 task 성공, 접촉/actuator margin·회복의 실제 사건 분모 |

<a id="gap-thermal-2026"></a>
### GAP-THERMAL — 순간적으로 가능한 행동을 장시간 반복할 수 있는가?

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#mobility--gap-thermal--순간적으로-가능한-행동을-장시간-반복할-수-있는가)로 옮겼다.

- 갱신: 2026-10-23. `CURATION-HYPOTHESIS`; locomotion·whole-body control·actuator/thermal engineering 질문. [확장 조사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/BROAD_RESEARCH_GAP_SCOUT_2026-10-23.md).
- **문제와 중요성:** 짧은 task 성공과 연속 운용의 능력은 다르다. Payload, ambient temperature, 이동/조작의 반복으로 열이 쌓이면 가능한 torque와 task schedule도 달라질 수 있다. 처리량과 회복 시간을 포함한 장시간 능력을 봐야 한다.
- **이미 답한 범위:** [FALCON, L4DC 2026](https://proceedings.mlr.press/v331/zhang26a.html)은 force-adaptive humanoid loco-manipulation을 다룬다. 온도 기반 reward/input은 [thermal-aware quadruped policy](https://arxiv.org/abs/2603.01631), 성능/열 trade-off와 residual policy는 [후속 thermal residual policy](https://arxiv.org/html/2605.27046v3)에 이미 있다. 두 thermal 논문은 확인한 출처 기준 arXiv이며 acceptance를 확정하지 않는다. [Humanoids 2025 liquid-cooling leg](https://ieeexplore.ieee.org/abstract/document/11203109)처럼 hardware 설계도 직접 대안이다.
- **남은 질문 — 연구자 해석:** 고정된 thermal model에서 배운 제한이 다른 payload·ambient·cooling 상태 및 이동/조작 전환에서도 충분한가? Task 하나의 속도를 낮추는 것보다 task sequence·rest·contact allocation을 바꾸는 것이 같은 열 한도에서 유효 처리량을 높이는 조건은 무엇인가? 일반적인 thermal-aware RL이라는 주장은 새롭지 않다.
- **최소 검증:** 초기 온도·배터리·주변 온도·payload·냉각 대기·motor limits를 통제하고 온도·전류·joint command·contact를 같은 시간축에 남긴다. Torque derating, 고정 rest schedule, thermal-aware MPC/기존 RL, 제안된 scheduling을 같은 최대 온도·안전 한도에서 비교한다. 완료 task/hour, downtime, tracking/contact failure, 온도 추정 오차, 한도 초과를 기록한다. 더 느리게 움직인 효과를 제거하지 않고 endurance 향상으로만 보고하지 않는다.
- **가치·반증·자원:** 운용 가치가 있지만 hardware 의존성이 가장 높다. 기존 derating/rest만으로 같은 처리량을 얻으면 새 학습의 필요성을 줄인다. 실제 thermal parameter와 장시간 telemetry 없이 simulator endurance를 실제 지속 시간으로 주장하지 않는다.

<a id="psi0-controller-boundary"></a>

## synthesis 본문에서 옮긴 열린 질문

### Ψ₀–AMO–SONIC의 비교 경계 — 2026-11-16에서 남은 질문

Open question은 controller 변경이 상위 VLA 성능 개선처럼 보이는 조건이며, 동일 feasible command·시간 예산에서 tracking과 task success를 따로 측정해야 한다.
