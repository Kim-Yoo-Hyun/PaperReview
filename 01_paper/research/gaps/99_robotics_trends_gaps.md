# 로보틱스 분야 전반(2024~2026 동향 조사) gap 신호

짝 문서(분야 정리): [99_robotics_trends.md](../../synthesis/99_robotics_trends.md)

맨 위 신호 표가 이 문서의 기준이다. 형식과 채우는 시점은 [research/와 synthesis/의 역할](../README.md#research-vs-synthesis) 4번에 있다.

## 신호

| 신호 | 출처 | 후속 연구 확인 | 상태 |
|---|---|---|---|
| 휴머노이드 전신 정책이 시각·고유수용감각만으로는 가려진 신체 접촉(등을 두드림·테이블 닦기)에 반응하지 못한다(원장 태그 '전신제어 × 촉각' 교집합 0) | [옮긴 서술](#verified-gap-analysis) 태그 교차 집계 | 2026-12-05 · `abs:"humanoid" AND abs:"vision-language-action" AND abs:"loco-manipulation"`(arXiv cs.RO, 2025-06~) · 28건 중 [외부] arXiv:2609.35450(Uni-VLaT): 실물 5과제 평균 75%, 촉각 없는 기준 대비 +43점(초록). `abs:"dexterous" AND abs:"tactile" AND abs:"grasp" ...`(2026-06-15~) 9건 중 [외부] arXiv:2611.18976은 제목만 확인 / 2026-12-05 재확인: `abs:humanoid AND (abs:"loco-manipulation" OR abs:"locomanipulation") AND (abs:policy OR abs:VLA)`(arXiv cs.RO, 2026-10-20~, 32건)·OpenReview CoRL 2026 `humanoid loco-manipulation` · [외부] arXiv:2611.18976(TMA)은 G1 손가락 촉각 이력으로 운동을 적응해 둥근 손잡이 4종을 zero-shot으로 돌림(초록). 손 촉각이지 가려진 신체 접촉 반응은 아님. CoRL 2026 TactileStep(발바닥 촉각)·WT-UMI(전신 촉각 계획)는 제목만 확인 | 보류(미등록 후속 arXiv:2609.35450 정독 필요) |
| 다리형 매니퓰레이터의 고장 내성 전신 제어가 실기에서 단일 구동기 고장과 순차적 이동·조작으로만 검증돼, 걸으면서 조작하는 중의 고장에서 넘어짐·작업 실패를 막는지 확인되지 않는다 | [옮긴 서술](#4-휴머노이드와-이동-조작) · [99_robotics_trends.md](../../synthesis/99_robotics_trends.md#본문에서-확인한-비교-경계) FT-WBC 행 · [외부] arXiv:2606.24466 | 2026-12-05 · `abs:"humanoid" AND abs:"fault" AND abs:"whole-body control"`(arXiv cs.RO, 2026~) 0건, `abs:"humanoid" AND (abs:"actuator fault" OR abs:"joint failure" OR abs:"motor failure" OR abs:"fault-tolerant") AND (abs:"loco-manipulation" OR abs:"whole-body")`(2026-06~) 0건 / 2026-12-05 재확인: `(abs:humanoid OR abs:legged OR abs:quadruped) AND (abs:"fault-tolerant" OR abs:"actuator failure" OR abs:"joint failure" OR abs:"motor failure" OR abs:"joint locking") AND (abs:manipulation OR abs:"loco-manipulation" OR abs:"whole-body")`(arXiv cs.RO, 2026-10-01~) · 0건 | 미해결 |
| 휴머노이드 이동 조작 시연 생성이 수동 skill 분절·작업 순서·성공 조건 설계에 묶여 새 과제로 파생 시연을 늘리지 못한다 | [pr-1240](../../2026/CoRL/2026_CoRL_HumanoidMimicGen-Data-Generation-for-Loco-Manipulation-via/05_insights.md) · [99_robotics_trends.md](../../synthesis/99_robotics_trends.md#본문에서-확인한-비교-경계) HumanoidMimicGen 행(§6.1·7) | 2026-12-05 · `abs:"humanoid" AND (abs:"data generation" OR abs:"demonstration generation" OR abs:"synthetic demonstrations") AND abs:"loco-manipulation"`(arXiv cs.RO, 2026~) · 7건. [외부] arXiv:2611.36260(HuScale): 재사용 원자 skill을 keyframe keypoint로 보정해 과제 수준 시연을 생성, 사람 동작 시연 없이 RTX 4090 1장에서 시간당 683 궤적(초록). keyframe은 사람 또는 언어 모델이 지정 / 2026-12-05 재확인: `abs:humanoid AND (abs:"loco-manipulation" OR abs:"locomanipulation") AND (abs:policy OR abs:VLA)`(arXiv cs.RO, 2026-10-20~, 32건)·OpenReview CoRL 2026·NeurIPS 2026 · [외부] arXiv:2606.01458(LEGS, CoRL 2026): 절차적 동작 primitive 생성기로 원격조작 없이 라벨된 시연을 합성(초록). [외부] arXiv:2606.08278(SIMPLE, CoRL 2026): 모션 계획 자동 궤적 생성. [외부] NeurIPS 2026 ManipSynth([OpenReview](https://openreview.net/forum?id=mQGMIJEWTN)): 희소 전신 동작·물체 중심 grasp anchor 조합으로 사람 시연 없이 합성(초록). 작업 순서·성공 조건 설계를 누가 하는지는 초록에 없음 | 보류(미등록 후속 arXiv:2611.36260·2606.01458 정독 필요) |
| 사람→휴머노이드 재표적화가 체형 파라미터를 버려도 조작자의 움직임 특성이 남는다: 재표적화한 G1 궤적으로 조작자 재식별 Top-1 97.2%, 학습에 없던 조작자도 성별 83.4%(조작자 522명·142K 시퀀스, 과제와 재표적화 구현이 바뀌어도 유지). 원격조작 자료가 조작자 불변이라는 가정이 깨진다 | [외부] NeurIPS 2026 poster "Who Moved the Robot?" [OpenReview](https://openreview.net/forum?id=BL9nPUqhvi) 초록 | 2026-12-05 · OpenReview NeurIPS 2026 `humanoid whole-body control` · 학습한 정책의 성능·일반화에 미치는 영향은 저자도 열린 질문으로 둠. 측정한 후속 미발견 | 미해결 |
| 가중치·기울기에 접근하지 않는 관리형 SFT API로만 적응한 폐쇄형 로봇 기반 모델(Gemini Robotics On-Device)은 같은 시연으로 학습한 공개 VLA보다 높아도 민첩하고 접촉 많은 휴머노이드 과제에서 배포 수준 숙련에 못 미친다(초록에 수치 없음) | [외부] arXiv:2607.29172(CLIFT, CoRL 2026) 초록 | 2026-12-05 · OpenReview CoRL 2026 `humanoid loco-manipulation` · 같은 논문이 배포 보상→지도 자료 반복으로 2회 만에 거의 완벽을 보고. 가중치 RL과 같은 예산으로 비교했는지는 초록에 없음 | 보류(출처 arXiv:2607.29172 정독 필요) |
| 같은 경로를 짝지어 달린 휴머노이드 전신 내비게이션에서 카메라 피드백은 경로 유지를 돕지만 이미지 외관만 바꿔도 성능이 떨어진다(장면 특유 단서 의존, 초록에 수치 없음) | [외부] arXiv:2611.37799(HumiAct) 초록 | 2026-12-05 · `abs:humanoid AND (abs:"vision-language-action" OR abs:VLA) AND (abs:"whole-body controller" OR abs:"whole-body control" OR abs:WBC)`(arXiv cs.RO, 2026-10-15~, 11건) · 같은 논문이 교차 기체 궤적의 latent action guidance로 외관 민감도를 줄였다고 보고. 독립 재현 미발견 | 보류(출처 arXiv:2611.37799 정독 필요) |

## 옮긴 절 목록

2026-12-05에 짝 문서의 열린 질문·한계·공백 절을 원문 그대로 옮겼다. 연구자 해석(`CURATION-HYPOTHESIS`)이며 재개 승인이 아니다. 그 안의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#moved-verdicts-2026-12-05)로 다시 옮기고 절 머리에 링크를 남겼다. 서술 안의 TODO·주제 index·후보 번호 참조는 고정 커밋 `1c58a04`의 [TODO](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/TODO.md)와 [연구 주제 목록](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/work/research_topics/README.md) 기준이다.

| 절 | 옮겨 온 곳 |
|---|---|
| [검증 원장에서 찾은 연구 공백](#검증-원장에서-찾은-연구-공백) | 99_robotics_trends.md |
| [실물 장비를 기준으로 다시 찾은 연구 공백](#실물-장비를-기준으로-다시-찾은-연구-공백) | 99_robotics_trends.md |
| [1. 접촉 조작과 촉각](#1-접촉-조작과-촉각) | 99_robotics_trends.md |
| [2. 시연 수집과 실세계 학습](#2-시연-수집과-실세계-학습) | 99_robotics_trends.md |
| [3. 시뮬레이션, 시스템 식별과 실기 전이](#3-시뮬레이션-시스템-식별과-실기-전이) | 99_robotics_trends.md |
| [4. 휴머노이드와 이동 조작](#4-휴머노이드와-이동-조작) | 99_robotics_trends.md |
| [5. 상태 추정, 지도와 관측 선택](#5-상태-추정-지도와-관측-선택) | 99_robotics_trends.md |
| [6. 계획, 제어와 안전](#6-계획-제어와-안전) | 99_robotics_trends.md |
| [7. 지상 현장 로봇](#7-지상-현장-로봇) | 99_robotics_trends.md |
| [8. 다중 로봇과 통신 제약](#8-다중-로봇과-통신-제약) | 99_robotics_trends.md |
| [9. 변형체 조작](#9-변형체-조작) | 99_robotics_trends.md |
| [10. 하드웨어, 소프트 로봇과 공동 설계](#10-하드웨어-소프트-로봇과-공동-설계) | 99_robotics_trends.md |
| [11. 사람과 로봇의 협업, 보조와 의료](#11-사람과-로봇의-협업-보조와-의료) | 99_robotics_trends.md |
| [12. 공중·수중 및 특수 플랫폼](#12-공중수중-및-특수-플랫폼) | 99_robotics_trends.md |

## 로보틱스 연구 동향(99_robotics_trends.md)에서 옮긴 서술

<a id="verified-gap-analysis"></a>

### 검증 원장에서 찾은 연구 공백

2026-11-19 기준. 아래는 실험실 장비를 구체화하기 전에 제안했던 다섯 질문의 조사 근거다. 장비 조건을 반영한 [당시 재판정·새 검색](#lab-gap-screen)과 [당시 후보](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/README.md#robotics-gap-candidates)를 함께 참조한다. 당시 원장 1,250편 중 본문 확인 표시는 991편, 초록 확인은 259편이다. 본문 표시는 확인한 절의 범위를 포함한다. 현재 후보의 진행 여부는 [연구 주제](../../../02_research/00_topics/README.md), 최신 등록 현황은 [원장](../../work/sources/papers.json)에서 확인한다.

#### 태그 교차 집계

아래 표의 공백 분석 표본은 11월 19일 당시 첫 정규화 배치와 등록 배치의 합집합 **73편**이다. `registry_id` 중복은 없고 64편이 당시 본문 확인 991편과 겹친다. 모두 레코드 단위로 `부분확인`이어서 개별 축에서 확인한 값으로 집계했다. 다른 필드를 사용하는 CORE 심화 17편과는 12편이 겹친다. [첫 배치](../../work/sources/batches/core_next_01.yaml) · [등록 배치 A](../../work/sources/batches/gapfill_2026_11.yaml) · [CORE 심화](../../work/sources/batches/tier1_vla_humanoid.yaml) · [현재 태그 범위](../../work/REGISTRY.md#taxonomy-batches)

| 표준 태그 조합 | 본문 확인 64편 중 교집합 / 두 축 확인 | 73편 전체 중 교집합 / 두 축 확인 | 73편 중 두 축 중 하나 이상 미확인 |
|---|---:|---:|---:|
| 조작 × IL | 28 / 53 | 31 / 59 | 14 |
| 조작 × RL | 13 / 53 | 15 / 59 | 14 |
| 조작 × 모델기반 | 7 / 53 | 7 / 59 | 14 |
| 조작 × 고전제어 | 1 / 53 | 1 / 59 | 14 |
| 내비게이션 × 고전제어 | 0 / 53 | 0 / 59 | 14 |
| 조작 × 촉각 | 9 / 58 | 9 / 65 | 8 |
| 전신제어 × 촉각 | 0 / 58 | 0 / 65 | 8 |
| 내비게이션 × 실제로봇 데이터 | 0 / 48 | 1 / 55 | 18 |
| 사족보행 × 고유수용감각 | 2 / 51 | 3 / 57 | 16 |

두 축의 리스트 어디에도 `unknown`이 없는 행을 분모에 두고, 지정한 두 값이 각각 자기 축에 있는 논문 ID를 한 번 세었다. 한 논문이 여러 조합에 포함될 수 있다. 데이터 출처의 `실제로봇`은 `혼합`을 포함하지 않으며 실물에서 평가했는지와도 다르다.

| 원래 영문 태그 정확 교집합 | 본문 확인 991편 | 전체 1,250편 | [해석] 희소한 이유와 원문 대조 결과 |
|---|---:|---:|---|
| `motion planning` × `collision avoidance` | 1 | 1 | 일반 충돌 검사는 확립된 문제다. CHOMP·STOMP에도 충돌 비용이 있지만 태그는 다르다. 검증할 부분은 **시간 매개화 뒤 실행 경로**까지 검사했을 때의 계획기 선택이다. |
| `SLAM` × `multi-robot` | 0 | 0 | S3E 자체가 다중 로봇 SLAM 자료인데 원장 태그가 `Robotics` 하나다. 수집·태그 누락이 명확하다. 통신 재개 뒤 유효한 루프 폐쇄를 얼마나 빨리 복구하는지는 별도 질문이다. |
| `tactile sensing` × `pose tracking` | 1 | 1 | ViTaSCOPE는 `in-hand pose estimation`을 쓴다. 접촉 상실 구간의 정답 자세와 조작 가능한 물체 대칭을 함께 제공하는 실측 자료의 비용도 크다. |
| `policy evaluation` × `real-to-sim` | 1 | 1 | PolaRiS는 `policy-evaluation`을 쓴다. 실제 시행 분배와 정책 순위 연구가 이미 있어, 집계만 보면 선점 위험을 크게 과소평가한다. |
| `quadruped locomotion` × `slip detection` | 0 | 0 | 적응 보행과 미끄럼 감지는 각각 선행이 있다. 독립적인 발 미끄럼 정답·개입 시점·넘어짐 결과를 같은 실기 자료로 얻기 어렵다. |

영문 표는 각 논문의 `tags`에 두 문자열이 모두 있는지를 대소문자·공백·하이픈 그대로 검사했다. **희소성은 탐색 단서**다. 다섯 조합 모두 해당 분야를 이미 연구한 반례가 있다. 아래에서 '열려 있다'는 판단은 구체적인 비교 조건에만 적용한다. 실기 자료를 갖추는 비용이 결과 활용 가치를 넘으면, 미연구 영역이어도 주제로 삼을 이유가 약하다.

#### 저자가 반복해서 밝힌 한계와 현재 논쟁

73편 중 저자 보고 한계가 YAML에 적힌 것은 33편, `unknown`은 40편이다. 한계의 출현 빈도로 분야 전체를 순위화하기에는 누락이 많다. 아래에는 원문에서 직접 확인한 한계·향후 과제를 쌍으로 묶었고, 그로부터 도출한 검증 질문은 마지막 열에 두었다.

| 반복된 문제 | 원문에서 확인한 경계 | 논쟁과 이를 가를 비교 [해석] |
|---|---|---|
| 저장한 경로와 실행 경로의 차이 | TrajOpt는 연속 구간의 swept volume을 근사한다. MoveIt의 시간 매개화 문서는 허용 오차 안에서 경로가 변해 추가 충돌 검사가 필요할 수 있다고 명시한다. PrismPlan은 공통 백엔드에서 최초 해와 경로 품질의 우위가 서로 다르다고 보고한다. [TrajOpt p.7](https://rll.berkeley.edu/trajopt/ijrr/2013-IJRR-TRAJOPT.pdf#page=7) · [MoveIt](https://moveit.picknik.ai/main/doc/examples/time_parameterization/time_parameterization_tutorial.html) · [PrismPlan §7](https://arxiv.org/pdf/2610.23884#page=17) | 빠른 해를 찾는 계획기와 실행 조건을 통과하는 해를 빨리 찾는 계획기가 같은가. 같은 장면·시간 예산에서 검증 비용까지 포함한 순위와 제외한 순위를 짝지어 비교한다. |
| 제한된 통신에서의 지도 복구 | S3E는 시스템 확장과 통신·연산 제약을 한계로, MR-COGraphs는 제약 환경에서의 자율 탐색을 후속 과제로 제시한다. SKiD-SLAM은 임의의 이상치와 네트워크 조건에서의 강건성 보장이 없음을 명시한다. [S3E p.7](https://arxiv.org/pdf/2210.13723#page=7) · [MR-COGraphs p.8](https://arxiv.org/pdf/2412.18381#page=8) · [SKiD-SLAM §X](https://arxiv.org/pdf/2610.38141#page=25) | 평균 대역폭·최종 궤적 오차가 같아도 긴 단절 직후의 잘못된 병합이 임무까지 남는 시간이 다를 수 있다. 연결이 회복된 순간부터의 오차·복구시간을 별도 측정한다. |
| 가림 뒤 느리거나 불확실한 상태 복원 | UniTac2Pose는 초기 자세 추정이 추적보다 느리다고 밝힌다. ViTaSCOPE는 촉각 전단 측정의 잡음·순응성과 추론 속도를 한계로 든다. AURORA도 가림·약한 텍스처에서의 자세 오차를 명시한다. [UniTac2Pose p.9](https://raw.githubusercontent.com/mlresearch/v305/main/assets/wu25d/wu25d.pdf#page=9) · [ViTaSCOPE p.10](https://arxiv.org/pdf/2506.12239#page=10) · [AURORA §5](https://arxiv.org/pdf/2609.08493#page=9) | 관측을 계속 융합하는 편이 유리한가, 언제 추정을 포기하고 다시 초기화해야 하는가. 프레임 평균 오차와 잘못된 자세를 신뢰한 시간을 구별한다. |
| 시뮬레이션에서 맞은 순위의 적용 범위 | SIMPLER는 강체·고정 카메라 등 환경 가정을 밝힌다. YUBI-Real2Sim은 보지 않은 장면에서 재구성 품질로 정책 순위의 신뢰성을 판정하는 일반 규칙을 아직 확립하지 못했다고 보고한다. PolaRiS는 짝지은 실물·시뮬레이션 환경에서 순위를 검증했다. [SIMPLER pp.10–11](https://arxiv.org/pdf/2405.05941#page=10) · [YUBI-Real2Sim](https://arxiv.org/abs/2610.17521) · [PolaRiS §5](https://arxiv.org/pdf/2512.16881#page=10) | 장면별 순위가 달라지는 조건에서 전체 평균 하나로 배포 정책을 고를 수 있는가. 실물 시행의 불확실성과 시뮬레이터의 체계적 순위 오류를 분리한다. |
| 지형에 닿아야 위험을 알게 되는 보행 | RMA는 맹목 보행에서 갑작스러운 계단 하강·복수 다리 방해에 실패할 수 있다고 적었다. DreamWaQ는 다리가 먼저 장애물에 닿아야 적응하는 한계를 명시한다. LUNA 실기에서는 침하·미끄럼과 조명에 따른 인지 실패가 동시에 관찰됐다. [RMA p.9](https://arxiv.org/pdf/2107.04034#page=9) · [DreamWaQ p.6](https://arxiv.org/pdf/2301.10602#page=6) · [LUNA 현장 보고](https://arxiv.org/abs/2610.12276) | 정책 내부 적응만으로 충분한가, 별도 감속 판단이 도움이 되는가. 동일 보행 정책·센서·오경보 예산에서 실패 전 확보한 시간과 잘못 정지한 비용을 함께 비교한다. |

#### 최근 3개월의 선점 조사

arXiv Atom API를 2026-11-19에 검색했다. 최초 제출일 범위는 2026-08-19부터 검색 시점까지이고 수정본은 arXiv ID로 묶었다. 각 질의에 `submittedDate:[202608190000 TO 202611192359]`를 AND로 결합했다. 아래 각 행의 두 줄은 별도 질의다. 각 용어는 초록 필드(`abs:`)의 인용구로 검색했다. 응답 상한은 질의당 80건이었고 잘린 질의는 없었다. [arXiv API](https://info.arxiv.org/help/api/user-manual.html)

| 후보 | 초록 검색식 두 개 | 응답 건수 → 분야 내 고유 제목 | 주요 대조 원고 |
|---|---|---:|---|
| 계획 | (motion planning OR trajectory optimization) AND (collision checking OR continuous collision OR collision detection OR motion validation)<br>(motion planning OR robot motion planner) AND (benchmarking OR collision-free trajectories) AND (manipulator OR robot arm OR manipulation) | 11+7 → 18 | [PrismPlan, 9/26](https://arxiv.org/abs/2610.23884) · [좁은 단계 충돌 검사 순서, 9/24](https://arxiv.org/abs/2609.30599) |
| 공동 SLAM | (collaborative SLAM OR multi-robot SLAM OR multi-robot mapping OR distributed SLAM) AND (communication OR bandwidth OR loop closure)<br>(loop closure OR place recognition) AND (communication OR bandwidth) | 2+6 → 8 | [SKiD-SLAM, 10/28](https://arxiv.org/abs/2610.38141) · [분산 불변 EKF SLAM, 10/22](https://arxiv.org/abs/2610.31221) |
| 촉각 | (tactile OR visuotactile) AND (pose estimation OR pose tracking OR object tracking) AND (contact OR in-hand)<br>(in-hand OR in hand) AND (loss of contact OR relocalization OR occlusion OR re-initialization) | 3+61 → 63 | [AURORA, 9/8](https://arxiv.org/abs/2609.08493) · [OccluDex, 9/30](https://arxiv.org/abs/2609.39017) |
| 정책 평가 | (robot OR robotic) AND (policy ranking OR policy rankings OR sim-real correlation OR simulation-real correlation OR real-world policy evaluation)<br>(policy evaluation OR policy selection OR ranking consistency) AND (manipulation OR robot policies) | 7+31 → 36 | [AnyRank, 10/10](https://arxiv.org/abs/2610.14603) · [YUBI-Real2Sim, 10/13](https://arxiv.org/abs/2610.17521) · [RoboFQE, 10/13](https://arxiv.org/abs/2610.18699) |
| 보행 | (quadruped OR quadrupedal OR legged locomotion) AND (slip OR slippery OR friction)<br>(legged OR quadruped) AND (fall prediction OR failure prediction OR safe stopping OR fall prevention) | 9+0 → 9 | [토양 마찰 추정, 9/29](https://arxiv.org/abs/2609.36582) · [LUNA, 10/8](https://arxiv.org/abs/2610.12276) |

검색된 고유 ID는 총 134개다. 통신 일반·사람 손 추적 등의 부적합 결과도 포함된 검색 분모다. 가까운 원고는 제목·초록으로 선별하고, 갈림점은 원문이나 공식 문서에 연결했다. 최근 3개월에 낸 원고가 적다는 이유만으로 통신·보행의 선점 위험을 낮추지 않았다. 이전부터 존재하는 경쟁 방법도 후보별 비교에 넣었다.

<a id="lab-gap-screen"></a>

### 실물 장비를 기준으로 다시 찾은 연구 공백

2026-11-19 KST. 학교의 RTX 5090·로봇팔·Unitree G1과 6개월~1년의 연구 기간을 반영했다. 과거 검색의 다섯 주제와 새 질문을 모두 직접 선행에 대조했다. 아래는 이 날짜에 공개된 문헌을 대상으로 한 탐색이다. [새 후보별 가장 가까운 연구·파일럿·중단 조건](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/README.md#robotics-gap-candidates)

다섯 제안의 투자 판정은 연구 후보 기록이라 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#trend-candidates)로 옮겼다. 아래는 그 판정의 문헌 근거다.

#### 검증 원장에서 얼마나 보이는가

`papers.json` 1,250편 중 `provenance.content_evidence == FULL_TEXT_CHECKED`인 991편의 기존 `tags`만 사용했다. 아래 영문 표기는 소문자화하고 공백·하이픈·밑줄을 공백 하나로 바꾼 뒤 태그 전체와 비교한 값이다. 한 칸의 여러 표기는 OR이며 논문별로 한 번 센다. A·B 열은 각 집합의 크기다. 같은 연구가 제목 또는 본문에서 확인되는데도 교집합이 0인 사례가 아래에 있다. 정규화 배치 1의 별도 축으로 집계한 통계는 [검증 표본](#verified-gap-analysis)에 있다. [원장](../../work/sources/papers.json)

| 제안 | 태그 A | 태그 B | A | B | A ∩ B |
|---|---|---|---:|---:|---:|
| 시행 간 영향 | reset / reset distribution / reset free learning | evaluation / benchmark / policy evaluation | 2 | 47 | 0 |
| 조립 복구 | assembly / precision assembly | recovery / failure detection / failure diagnosis / failure recovery | 8 | 10 | 0 |
| 제한된 시연 | imitation learning | constraint / constraints / constrained learning / active learning / active exploration | 62 | 3 | 0 |
| 당김 해제 | whole body control / whole body | force control / force feedback | 25 | 5 | 0 |
| 하중 운반 | humanoid / locomotion / whole body control | payload / system identification / sloshing | 53 | 0 | 0 |

[해석] 0이 나온 가장 명백한 이유는 수집과 색인이다. AutoEval의 공식 본문이 리셋을, REASSEMBLE의 본문이 접촉 조립을, Brace Yourself의 본문이 전신 힘 제어를 직접 다룬다. 특히 마지막 행은 하중 관련 B 태그가 한 건도 없어 교집합에 정보가 없다. 문헌에 남는 질문은 서로 다른 입력이나 행동을 공정하게 비교할 수 있는지에서 찾았다. [AutoEval](https://proceedings.mlr.press/v305/zhou25a.html) · [REASSEMBLE](https://www.roboticsproceedings.org/rss21/p059.html) · [Brace Yourself](https://arxiv.org/html/2609.25486)

#### 최근 3개월의 경쟁 연구와 확인 범위

arXiv 최초 제출 2026-08-19~2026-11-19를 기준으로 제목·초록의 동의어를 검색하고, 관련 원고의 최초 제출일을 초록 페이지에서 대조했다. 아래 질의어를 arXiv와 웹 검색에 조합했고, PMLR·RSS·저자 원문·출판사 페이지로 과거 직접 선행까지 추적했다. 좁은 Atom 초록 질의는 리셋·내부 하중에서 0건, 조립에서 2건이었고 시연·전신 힘 질의는 시간 초과·요청 제한으로 건수를 확보하지 못했다. 제목·웹 검색이 앞의 0건과 누락을 보완했다. 아래 수록 원고는 직접 대조한 예이며 기간 전체의 전수 목록은 아니다. [arXiv API 검색 규약](https://info.arxiv.org/help/api/user-manual.html)

| 후보와 검색어 | 기간 내 확인한 가까운 arXiv | 무엇이 이미 해결됐고 무엇을 검증할 것인가 |
|---|---|---|
| 시행 간 영향 · `robot policy evaluation reset carryover`, `previous trial initial conditions robot manipulation`, `autonomous manipulation evaluation reset` | [HALTER, 09-16](https://arxiv.org/abs/2609.19413) · [AnyRank, 10-10](https://arxiv.org/abs/2610.14603) · [Practice Is Not Free, 11-15](https://arxiv.org/abs/2611.19979) | HALTER §III-D는 장면 그래프로 리셋을 검증하고 Practice §5는 시행 간 독립 가정의 한계를 직접 언급한다. 정책 순위 추정·자동 리셋·시행 비용은 선행이 있다. 물리적 완전 복원으로 이전 정책의 영향을 없앴을 때 선택이 바뀌는지 확인한 결과는 이 원문들에서 찾지 못했다. |
| 조립 복구 · `peg insertion failure recovery grasp slip movable fixture`, `assembly exception strategy active probing`, `dual control active estimation peg insertion` | [VFAL, 09-12](https://arxiv.org/abs/2609.14133) · [Task-aware DMPs, 09-19](https://arxiv.org/abs/2609.23151) | VFAL §V는 먼저 파지돼 있는 부품을 가정하고, DMP §V는 정렬 실패 후 나선 탐색을 수행한다. 고전 연구는 오류에 맞는 복구를 고르며 최근 저널은 탐촉으로 위치 추정과 삽입을 함께 개선했다. 독립 근거가 필요한 부분은 고장이 구별되지 않는 조건에서 비용을 지불해 두 기준 좌표 중 하나를 관측한 뒤 복구 동작을 바꾸는 효과다. [ICRA의 복구 전략](https://hcr.ijs.si/resources/papers/icra20.pdf) · [IEEE T-ASE의 이중 제어](https://doi.org/10.1109/TASE.2026.3679278) |
| 제한된 시연 · `active imitation learning projected demonstrations choose constraints`, `constraint-consistent learning from demonstration`, `performance guided data collection robot demonstrations` | [Touch2Robot, 09-21](https://arxiv.org/abs/2609.24660) · [Mulligan, 10-05](https://arxiv.org/abs/2610.05882) | 촉각 피드백을 보면서 시연을 수집하거나, 성능을 보고 추가 시연 위치를 고르는 방법이 있다. Mulligan §5는 초기 상태의 매개변수화·배치 가능성을 가정한다. 상태에 더해 어느 제약 방향을 바꿀지 선택하는 비용 대비 이득이 필요하다. [Mulligan §5](https://arxiv.org/html/2610.05882#S5) |
| 당김 해제 · `humanoid sudden loss of hand contact pulling latch`, `humanoid bracing force control load release balance` | [실물 문 열기, 09-01](https://arxiv.org/abs/2609.01518) · [Brace Yourself, 09-21](https://arxiv.org/abs/2609.25486) · [Ctrl-F, 11-03](https://arxiv.org/abs/2611.05507) | 문을 열고 지지하고 힘을 추종하는 기능은 이미 존재한다. Ctrl-F §5는 보지 않은 동작으로의 전이를 한계로 든다. 해제 전 작업량과 시간을 맞춘 과도 응답에서 단순 제어를 이겨야 한다. |
| 하중 운반 · `humanoid dynamic payload identification object transport`, `internal payload sloshing input shaping robot arm`, `quadruped compliant payload interactions` | [HOTICE, 09-21](https://arxiv.org/abs/2609.25363) · [Feeling Through the Load, 10-06](https://arxiv.org/abs/2610.08637) | 전신 장애물 회피 운반과 외부에서 하중에 가한 힘에 대한 순응이 연구됐다. 같은 기간 저널에는 보이지 않는 내부 하중을 다룬 조작 연구도 있다. 팔에서 얻은 식별값의 기종 간 전이로 절감되는 보정 시행 수가 남는 조건이다. [10월 저널](https://link.springer.com/article/10.1007/s44443-026-01376-0) |

**논쟁과 해석 경계.** 실물 평가는 리셋 장면이 시각적으로 같으면 충분한지, 기계적 상태까지 맞춰야 정책을 공정하게 비교할 수 있는지가 쟁점이다. 접촉 조작은 원인을 구별하기 전에 범용 순응 제어로 해결할 수 있는 범위가 얼마나 넓은지에 달려 있다. 시연·운반은 더 복잡한 학습기를 쓰기 전에 원래 명령 기록·고전 식별만으로 같은 이득을 얻는지가 쟁점이다. 이는 문헌에서 도출한 경쟁 가설이고 효과 크기는 미측정이다. 원장과 공개 검색은 미발표 연구, 구현의 공정성, 실험실 하드웨어 접근 조건까지 판정할 수 없다.

## 분야별 공백과 후속 연구에서 옮긴 서술

### 1. 접촉 조작과 촉각

**공백과 후속 연구.** 시각 없이 촉각으로 파지한 연구에서는 초기 접촉 뒤 안정한 접촉점으로 옮기지 못하거나 들어올리는 중 놓치는 실패가 남았다. 단일 삽입 또는 들어올리기에서 센서와 제어기를 교차 비교한다. 같은 속도·이득·action에서 촉각을 추가하고, 같은 입력에서 순응 제어기를 바꾼다. 초기 위치·마찰을 나눠 미끄러짐 이후 회복률, 최대 힘, 완료 시간을 비교한다. 촉각이 도움이 되는 접촉 단계와 저비용 전류 관측이 충분한 단계를 가르는 것이 기여 후보다. [Blind Dexterous Grasping, §5 및 부록 D](https://arxiv.org/html/2606.11767)

### 2. 시연 수집과 실세계 학습

**공백과 후속 연구.** 사람의 시간이 같은 경우, 정상 시연 추가와 위험 상태에서 짧게 교정하는 방법 중 어느 쪽이 새 초기 상태에서 더 유용한가? 실패 직전 과제 하나를 고르고 개입 시점, 시연 시간, 리셋 횟수, 로봇 점유 시간을 분리한다. WARP-RM은 역재생을 진행 역행의 감독 신호로 쓰며, 저자도 실제 실패나 복구와의 차이를 한계로 둔다. 정상 시연을 더 모으는 기준과 실제 실패를 복구한 자료를 비교할 근거가 있다. [WARP-RM, §5](https://arxiv.org/html/2606.28320)

### 3. 시뮬레이션, 시스템 식별과 실기 전이

**공백과 후속 연구.** 실기 측정 예산이 작을 때 오차를 어느 순서로 보정해야 시뮬레이션에서 좋은 정책을 올바르게 고를 수 있는가? 비교 단위를 영상 유사도에서 **보지 않은 과제의 정책 순위와 실패 사건**으로 옮긴다. 외관·물성·지연 중 두 가지를 교차 개입하고, 지연만 보정하는 단순 기준과 domain randomization을 같은 정책·데이터에서 비교한다. 실기에서 순위 역전이 지속되면 파라미터 재조정으로 해결되는 경우와 누락된 물리 상태가 필요한 경우를 나눠 볼 수 있다. [RE3SIM, §IV](https://arxiv.org/html/2502.08645) · [기존 시스템 식별 비교](./05_safety_gaps.md#gap-sysid-2026)

### 4. 휴머노이드와 이동 조작

**공백과 후속 연구.** FT-WBC 실기 검증에서 고장은 단일 구동기에 한정되고 이동과 조작은 주로 순차적이었다. TARC의 가변 제어 주기도 실기 시험이 짧아 에너지 절약을 직접 측정할 수 없었다. 작은 이동 조작 플랫폼으로 운반 중 정지·재개 또는 이동에서 적재로 넘어가는 전환을 하나 고른다. 같은 계산량에서 고정 주기, 사건 기반 주기, 단순 속도 제한을 비교한다. 완주율, 재개 시간, 처리량, 전력·열 제한을 함께 보되 계산 호출 감소를 전력 절약으로 환산하지 않는다. [FT-WBC, §4.3·6](https://arxiv.org/html/2606.24466) · [TARC, CoRL 2026 공식 항목](https://openreview.net/forum?id=WvR13cRtRf) · [TARC, §7](https://arxiv.org/html/2510.23176)

### 5. 상태 추정, 지도와 관측 선택

**공백과 후속 연구.** 위치 드리프트, 물체 가림, 오래된 점유 정보는 같은 평균 오차에서도 서로 다른 행동을 요구한다. 같은 지도·planner에서 업데이트 지연과 위치 오차를 각각 바꿔, 관측 시각·미관측 여부를 분리할 때 위험 구간의 감속이 달라지는지 확인한다. 고정 여유, unknown-space 회피, 지도 나이만 쓰는 단순 기준으로 충분하다면 추가 학습보다 진단 결과가 중심이다. 공개 로그는 후보 사건을 선정하는 데 쓰고, 다른 행동의 결과는 로봇이 반응할 수 있는 환경에서 평가한다. [관련 3D 지도 공백](./07_perception_gaps.md#gap-geometry-2026)

### 6. 계획, 제어와 안전

**공백과 후속 연구.** 안전 조건이 발동한 뒤 정지에서 다시 움직이기까지의 교착과 반복 intervention을 비교할 여지가 있다. 반복 재계획, threshold 기반 감속·정지, CERT-Replan 및 기존 반응형 계획의 예측기와 실행 시간을 맞춘다. 상대 반응과 관측 지연을 독립적으로 바꿔 충돌 여유, 도착률, 교착·재개 시간을 본다. 보장 사건과 시간 범위를 명시하고 횟수가 적은 pilot에서 드문 사고율을 추정하지 않는다.

### 7. 지상 현장 로봇

**공백과 후속 연구.** 보는 모양이 비슷해도 비가 온 뒤나 하중이 바뀌면 통과 가능성이 달라진다. 같은 경로에서 노면 접지와 하중을 분리해 변동시키고, 지도 기반 선제 감속과 바퀴 슬립 뒤 반응하는 제어의 시간·안정성 차이를 본다. 최소 trial은 차량 한 대와 구간 두 곳으로 줄일 수 있다. 현장 평가는 주행 거리당 중단, 통과 시간, 개입이 필요했던 상황을 기록한다.

### 8. 다중 로봇과 통신 제약

**공백과 후속 연구.** 지도 압축·병합과 분산 위치 추정은 이미 활발하다. 조건을 **부분 연결 상태에서 임무 할당의 회복**으로 좁혀, 재접속 시 지도·발견 사건·약속한 역할 변경 중 어떤 정보를 먼저 보내야 하는지 본다. 같은 통신 예산과 사람 개입 시간을 맞추고, 중복 구역 방문과 임무 완료 시간으로 비교한다. 로봇별 위치 추정과 주행 정책을 먼저 고정하면 네트워크 손실과 협업 결정을 구분할 수 있다. [Robots as Tokens, §7의 교착 사례](https://arxiv.org/html/2606.15550)

### 9. 변형체 조작

**공백과 후속 연구.** 이미 물성 추정, 능동 관측, 반복 보정 각각의 직접 선행이 있다. 같은 겉모양에서 재질과 고정 조건이 구별되지 않아 **실제로 다른 행동을 선택해야 하는 경우**를 먼저 찾는다. 간단한 변위 관측, 능동 탐색, 횟수를 맞춘 ILC와 정답 물성을 받는 비교를 둔다. 정답 정보까지 있어도 성공·손상·시도 횟수가 같다면 선택한 과제는 추정 비교에 부적합하다. [기존 물성·고정 조건 심사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/DEFORMABLE_IDENTIFICATION_REVIEW_2026-10-24.md)

### 10. 하드웨어, 소프트 로봇과 공동 설계

**공백과 후속 연구.** 고정 예산에서 기구적인 순응성과 능동 제어 중 무엇이 교란을 더 잘 흡수하는가? 교체 가능한 손가락 패드 두 종류와 동일 controller, 또는 동일 패드와 gain 두 조건을 교차 비교한다. 부품 마모·반복 조립 뒤 보정 비용, 손상률과 학습에 없던 물체에서의 성능을 기록한다. 이 설계는 신규 손 전체를 제작하지 않고도 일부 기구 변수의 효과를 볼 수 있다.

### 11. 사람과 로봇의 협업, 보조와 의료

**공백과 후속 연구.** 능력 부족과 도움을 받고 싶은 선호는 서로 다르며 훈련 중에도 바뀐다. 동일 작업에서 명시적 요청, 고정 임계값, 온라인 적응을 비교한다. 과도한 도움·늦은 도움·자력으로 완료한 단계·사용자 부담을 분리한다. 좁은 비의료 협업 과제에서 도움 시점의 영향을 먼저 확인하고, 한 번 측정한 능력으로 장기간 반응을 추정하는 문제가 실제 차이를 만드는지 살핀다.

### 12. 공중·수중 및 특수 플랫폼

**공백과 후속 연구.** 기체를 움직여 관측을 얻는 데 필요한 비용과 접촉 중 안정성을 같은 과제에서 비교할 가치가 있다. 모의 환경의 검사·채집처럼 명료한 작업을 고르고, 한 방향 관측·추가 관측·작업 중 포즈를 유지하는 제어를 같은 시간에서 비교한다. 센싱 복구 시간, 에너지당 유효 작업과 하중 변화 뒤의 재개 성공을 지표로 삼는다. 같은 기구 구성의 소규모 실험에서 반복되는 차이를 먼저 확인한다.
