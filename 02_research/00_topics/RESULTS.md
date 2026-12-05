# 종료·보류 결과

3층 규칙 이전에 판정했고 토픽 폴더가 없는 후보의 판정과 다시 쓸 수 있는 결과를 모았다. 2026-12-04에 연구 우선순위를 새로 정하기 시작했으며, 아래 판정은 그 이전 기준이다. 현재 토픽·연구 목록은 [연구 작업 공간](../README.md), 다음 작업은 [TODO](../TODO.md)에 있다. 종료·보류 판정은 연구 투자 판단이며, 실험하지 않은 효과는 미검증이다. 새 근거나 명시적인 설계 재검토로 판정을 바꾸면 이유·시점과 이전 결과를 함께 남긴다.

<a id="bimanual-compression-gate"></a>
<a id="drawer-diagnostic"></a>

## 토픽으로 옮긴 두 연구

양팔 VLA 압축(t02)과 서랍의 관측·물리 상태 진단(t01)의 판정 경과·이유·다시 볼 조건은 각 카드에만 둔다. [t02 카드](./t02/README.md) · [t01 카드](./t01/README.md)

## 서랍 실험 전 검토한 세 방향

| 방향 | 실측 결과와 재개 조건 |
|---|---|
| <a id="plug-match"></a>플러그 접촉 이력 | 16개 접촉·80개 궤적에서 현재 관측이 겹치며 성공 행동이 달라지는 주 비교가 0/6쌍이었다. 새 수평 오차에서 현재 영상과 힘 이력 추가가 모두 4/4 완수했다. 계속 밀기와 인출이 서로 필요한 접촉 쌍을 찾으면 재검토한다. |
| <a id="donor-retreat"></a>양팔 공동·독립 탐색 | 고정 후퇴가 새 시연의 재접촉 8건을 모두 피했고, 배치 실패를 막은 시연은 1/8이었다. 고정 후퇴 뒤에도 서로 다른 행동이 필요한 상태가 남을 때 재검토한다. |
| <a id="visual-feedback"></a>시각 피드백 | 선별한 WidowX 시연 2804에서 당근 이동 뒤 최신 영상은 2/2, 직전 영상은 0/2였다. 시연 5608에서는 각각 1/1이었다. 독립 과제에서 같은 비용의 최신 영상·대기 대조를 넘을 수 있는지 확인하는 것이 재개 조건이다. |

세 수치는 해당 과제와 표본에 한정된다. 연구 설계에 관해 확보했던 문헌과 10월 단계별 판정은 아래 표에서 확인한다.

## 문헌·실행에서 확인한 결과

| 대상 | 확인한 결과와 남은 조건 |
|---|---|
| 실행 명령만 남은 시연의 선택적 재수집 | **공개 표본에서 보류.** DROID의 제한 전 목표와 두 공유 제어 자료의 사용자 요청이 남아 있었다. 기어 맞물림 학습본에 빠진 기본 명령은 수집 코드에 기록 경로가 있다. 복원 불가능한 기록과 독립적으로 방향을 바꿀 수 있는 가이드가 같은 작업에서 확인되면 재개한다. [판정·반례·비용 비교 조건](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/demonstration_recollection/%EB%82%B4%EC%9A%A9/README.md) |
| 조립 복구에서 손목 엔코더만으로 두 행동 중 하나 선택 | **이 선택 방식은 보류.** 가정한 0.01 mm 잡음에서 고정 절차보다 성공이 적었다. 실제 손목에서 계측한 잡음이나 다른 기구의 하중 해제 신호가 두 원인을 더 잘 구별할 때 재검토한다. [손목 단독 판정](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/assembly_recovery/%EB%82%B4%EC%9A%A9/README.md#wrist-results) · [상대변위 추가 결과](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/assembly_recovery/%EB%82%B4%EC%9A%A9/README.md#relative-results) |
| 조립 복구에서 손목 왕복 후 선택한 재파지·탐색 | **한 축 오차 범위를 아는 모형에서 판별기 개발·실물 이관 보류.** ±12 mm에서 서보 변화에 따른 선택 오류가 정상 핀 보정으로 줄었다. ±9 mm에서는 즉시 재파지 후 탐색이 양쪽 첫 방향·두 이득·두 예산에서 모두 48/48개를 해결했다. 주 비교에서 고정 절차 1.355초, 진단 후 완벽하게 선택할 때도 최소 1.479초였다. 실제 공정의 허용 경로에서 원인에 따라 고정 복구의 성공·손상이 갈리는 증거가 재개 조건이다. [탐색 폭·판정](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/assembly_recovery/%EB%82%B4%EC%9A%A9/README.md#scan-results) · [서보 응답](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/assembly_recovery/%EB%82%B4%EC%9A%A9/README.md#servo-results) |
| 직전 시행이 남긴 문 기구 상태 | **실물 확대 보류.** 공개 Panda 문 정책은 장면 4개에서 문짝만 닫은 조건과 독립 복원 모두 동률이었다. 0.6초 뒤 손잡이 각도만 순간 정렬한 처치에서만 한 건 실패했다. 실제 닫기 동작과 저렴한 대기 뒤에도 정책 선택이 달라지는 독립 근거가 생기면 재검토한다. [설계·실측·한계](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/reset_carryover/%EB%82%B4%EC%9A%A9/README.md) |
| <a id="cross-embodiment"></a>로봇 간 RL 전이 | **종료.** 기본 정책의 유효 실행 능력을 확보하지 못해 전이 실험을 끝내지 못했다. 성공 시연 선별·return-weighted imitation과 RL의 효과는 미분리다. |
| <a id="execution-latency"></a>실행 지연·적응형 chunk | **종료.** 기존 latency·chunk·replanning 연구 이후 넓은 방법 차별성이 부족했다. 시간 표현과 피드백을 분리하는 문제는 [E2](#e2)에 남겼다. |
| <a id="rp2"></a>실패 복구 선택 / <a id="rp3"></a>기억 만료 | **종료.** 복구는 같은 실패 시점의 대안 행동별 결과, 기억은 실제 memory 사용과 stale 상태의 행동 영향을 분리할 근거가 미확보다. 정책 비교는 미실행이다. |
| <a id="c1"></a>C1 추가 관측 | **진단 보류.** SmolVLA strict load와 243개 명령 실행을 확인했다. 제한 시간 내 과제 수행 능력은 미확인이다. 관측 정책의 순이득과 전체 관측 비용은 미측정이다. |
| <a id="c2"></a>C2 수행 제약 | **현 설계 종료.** Metadata 400개·지시 200개·payload 12쌍·경유 trace 50개를 확인했다. 완전한 pose/reward label·coverage와 native 실행 조건은 미충족이었다. |
| <a id="c3"></a>C3 행동 토큰 동치 | **본격 학습 비추천.** 한 checkpoint의 관측 16개에서 T=1.6 전체 chunk head-score trace 감소가 약 0.496%였고 감소량의 약 99.62%가 마지막 gripper slot에 집중됐다. 정책·reward-weighted gradient 효과는 미측정이다. [저장값 재분석](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/experiments/portable/README.md) |
| <a id="c4"></a>C4 보상 검수 | **방법 종료·진단 보류.** Robometer export의 571 episode와 RoboReward의 54,135 row를 별도로 확인했다. 동일 정책의 RL round·당시 보상 예측·독립 결과를 연결할 기록은 미확보다. |
| <a id="c5"></a>C5 reset 범위 | **방법 종료·진단 보류.** 공개 기록의 retry·human intervention 흔적을 확인했다. 최초 시도부터 실패·구제·reset까지 모두 계수할 기록은 미확보다. |
| <a id="c6"></a>C6 checkpoint 선택 | **방법 종료.** RACE의 checkpoint 집계 57개에는 독립적인 trial 순서·seed·초기 상태가 없었다. 집계로부터 정책 선택의 손실이나 trial 결과를 추정하지 않았다. |
| <a id="d1"></a>D1 관측 보정 | **방법 종료·진단 보류.** 실제 상태 변화에도 보정이 유리할 수 있는 반례를 확인했다. 후보 `pi05_libero`의 state 입력은 해당 action 경로에 연결되지 않았다. 대체 OFT는 local GPU 할당 실패로 정책 평가 0회다. |
| <a id="d2"></a>D2 파지와 운반 | **방법 종료·진단 보류.** ReKep·공동 파지·geometry shield가 이미 후속 운반을 고려한다. 같은 파지 후보, attached geometry, 계산 예산 아래 독립 운반 결과가 있는 비교는 미확보다. |
| <a id="d3"></a>D3 사건 후 지시 변경 | **수정 검토·보류.** 조리 annotation과 raw stem 200/200의 일치는 event–RGB 짝을 보장하지 않는다. P2의 turn-off 0/3은 burner이고 P4는 조리 전 placement다. 동일 물체 사건 전후의 관측·지시 실행 능력·변경 목표 평가가 함께 필요하다. |
| <a id="e1"></a>E1 행동 충돌과 replay | **수정 검토·보류.** RH20T 두 로봇의 공통 task ID 59개를 확인했다. View를 독립 trial로 세지 않는다. Episode/time/command 및 실제 효과를 묶은 평가 자료는 미확보다. |
| <a id="e2"></a>E2 시간 표현과 피드백 | **방법 종료·진단 보류.** 기존 RTR의 두 recipe가 horizon과 servo mode를 함께 바꾼다. 시간 표현·fresh observation·controller의 인과 효과는 미분리다. |
| <a id="semantic-retention"></a>VLM 의미 능력 보존 | **후보 미채택.** VLM2VLA·LAP가 적응·전이를 직접 다룬다. VQA 보존과 로봇 스킬·전이 결과의 연결은 미검증이다. |
| <a id="navigation"></a>반응형 주행 | **방법 종료·진단 보류.** CPU 시뮬레이션 384개 branch, 192개 paired prefix에서 사전 정의한 공동 기준을 통과하지 못했다. Native VLA는 미실행이다. [비교 결과](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/experiments/reactive_nav_pilot/RESULTS.md) |

<a id="trend-candidates"></a>

## 문헌 동향 조사에서 내린 후보 판정

2026-11-19 [로보틱스 연구 동향](../../01_paper/research/gaps/99_robotics_trends_gaps.md#lab-gap-screen)의 실물 장비 기준 재검토에서 내린 판정과 조건별 탐색 질문이다. 판정의 문헌 근거(원장 태그 집계, 최근 3개월 경쟁 연구)는 그 문서에 남아 있다.

### 기존 다섯 제안의 재판정

| 기존 제안 | 이미 알려진 부분과 투자 판단 |
|---|---|
| 실행 궤적으로 계획기 재평가 | MoveIt는 시간 매개화 후 경로 재검사가 필요할 수 있다고 명시하고 PrismPlan은 공통 검사기·시간 예산에서 계획기를 비교한다. 특정 제어기에서 순위가 바뀔 수 있다는 가능성만으로 별도 평가 연구를 시작할 근거가 약하다. [MoveIt](https://moveit.picknik.ai/main/doc/examples/time_parameterization/time_parameterization_tutorial.html) · [PrismPlan](https://arxiv.org/abs/2610.23884) |
| 다중 로봇 재접속 후 루프 폐쇄 전송 | Swarm-SLAM은 제한된 예산에서 유망한 루프 후보를 고르고 SKiD-SLAM은 제한된 통신에서 실기 분산 SLAM을 검증했다. 재접속 시점의 바이트당 이득은 여전히 물을 수 있으나, 같은 현상을 측정할 복수 이동 플랫폼·기록이 현재 자원의 강점은 아니다. [Swarm-SLAM](https://arxiv.org/abs/2301.06230) · [SKiD-SLAM](https://arxiv.org/abs/2610.38141) |
| 손안 자세 추적의 재초기화 | UniTac2Pose가 불확실성을 이용해 추적 드리프트를 찾고 AURORA가 자세 불확실성으로 회전 행동을 고른다. 재초기화 시점 하나의 추가 이득이 작을 수 있고 보유 손의 촉각 구성도 미확인이다. [UniTac2Pose, CoRL](https://proceedings.mlr.press/v305/wu25d.html) · [AURORA](https://arxiv.org/abs/2609.08493) |
| 시뮬레이션으로 실물 정책 순위 판정 | AnyRank는 제한된 시행으로 정책을 순차 비교하고 YUBI-Real2Sim은 보지 않은 장면에서 순위 신뢰성이 달라지는 문제를 다룬다. 배포 장면 비중에 따른 조건부 결론만으로 독립 방법을 추천하기 어렵다. [AnyRank](https://arxiv.org/abs/2610.14603) · [YUBI-Real2Sim](https://arxiv.org/abs/2610.17521) |
| 사족 로봇 미끄럼 뒤 감속 | 미끄럼 감지와 회복을 연결한 실물 사족 연구가 있고 후속 센서도 있다. G1의 이족 회복으로 옮기면 접촉·기저 제어기가 달라져 사족 주장의 검증이 되지 않는다. [IEEE T-IE](https://ieeexplore.ieee.org/document/10769508) · [SlipSense](https://ieeexplore.ieee.org/document/11696041) |

### 석사 연구로 압축한 조건별 질문

| 조건 | 먼저 검증할 질문 | 구분할 기준 | 가치가 낮아지는 결과 |
|---|---|---|---|
| 공개 기록·시뮬레이션부터 사용 | 지도 갱신 시각과 위치 오차를 분리하면 정지·재개 판단이 달라지는가 | 지도 나이·고정 여유·기존 위험 기반 재계획과 같은 비용에서 비교 | 지도 나이만 쓰는 규칙이 모두 설명하거나 기록 재생에서만 차이가 난다. |
| 소형 로봇 팔 접근 가능 | 촉각이 필요한 접촉 단계와 전류·순응 제어로 충분한 단계가 구분되는가 | 속도·제어기·물체·접촉 단계의 요인 비교 | 하나의 센서나 고정 gain으로 항상 같은 성능이 나온다. |
| 반복 실기 계측 가능 | 적은 측정으로 sim-to-real 정책 순위가 뒤집히는 원인을 식별할 수 있는가 | 외관과 지연·gain, 단순 보정과 domain randomization | 보정 예산을 맞추면 단순 지연 보정과 차이가 없다. |
| 시뮬레이션 두 대부터 시작 | 재접속 후 어떤 임무 상태 공유가 중복 작업을 줄이는가 | 지도·발견 사건·역할 변경, 같은 통신 예산 | 주기적 사건 공유만으로 충분하다. |

이 표는 장비를 특정하기 전의 조건별 탐색 질문이다. 학교 로봇팔과 G1의 접근성을 반영한 우선순위 및 기존 실기 전이·지도 제안의 투자 판단은 [현행 후보](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/README.md#robotics-gap-candidates)와 [선행 재검토](../../01_paper/research/gaps/99_robotics_trends_gaps.md#lab-gap-screen)에 정리했다.

## 폐기한 후보

| 대상 | 남길 결과 |
|---|---|
| <a id="action_tokenization"></a>행동 토큰화 | 20 episode·101 window의 오프라인 복원 진단에서 양자화·복원 비교를 확보했다. 실제 정책 선택을 바꾸는 근거는 미확보다. |
| <a id="context_retrieval"></a>시연 검색 | Archive hash와 261개 frame을 확인했다. 시연 성공·독립 평가·정책 성능은 미검증이다. 목표별 검색보다 나은 근거가 부족했다. |
| <a id="object_set"></a>물체 집합 선택 | 수량·선택 평가를 설계했다. 반복 실행·외부 counter 이후에도 남는 행동 실패는 미확인이다. |
| <a id="mobile_policy_transfer"></a>이동 조작 정책 교체 | 단일 scene template를 검토했다. 도착 후 정책 A/B 분기와 성능 비교는 미실행이며 일반성을 확보할 구현 부담이 컸다. |
| <a id="task_allocation"></a>학습 예산 배분 | CPU 제어 검사 24개를 수행했다. 균등 배분·비용 보정 대비 이득과 native 학습 비용은 미측정이다. |
| <a id="hindsight_transfer"></a>Hindsight 목표 선택 | CPU 제어 검사 15개와 대조 설계를 확보했다. 자연 실패에서의 재라벨과 원 목표 전이 효과는 미검증이다. |
| <a id="vla_residual_update"></a>Residual RL 재사용 | CPU 제어 검사 9개를 수행했다. Base model 교체 후 warm-start와 동일 자료 모방 이후의 이득은 미검증이다. |

기존 후보 폴더의 원본 137개(기획·문헌 검토 13묶음과 요약 1묶음)는 정리 전 커밋에서 찾을 수 있다. 당시 C3의 저장 입력과 실행 명령도 같은 방식으로 확인할 수 있다. [C3 Docker 재현 기록](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/experiments/portable/README.md) · [과거 후보별 원문](https://github.com/Kim-Yoo-Hyun/PaperReview/tree/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates) · [폐기 판정과 원자료](https://github.com/Kim-Yoo-Hyun/PaperReview/tree/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_topics/retired) · [당시 실행 기록](https://github.com/Kim-Yoo-Hyun/PaperReview/tree/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/experiments)

<a id="moved-verdicts-2026-12-05"></a>

## gap 문서에서 옮긴 과거 판정

2026-12-05에 research/의 gap 문서와 synthesis/에 섞여 있던 규칙 이전의 후보 판정·재개 조건·진행 기록을 옮기고, 같은 날 절마다 한 행으로 줄였다. 판정과 다시 볼 조건은 원문의 표현을 따르며, 질문 링크는 원래 자리(gap 문서의 옮긴 서술)로 간다. 줄이기 전 원문 전체는 [고정 커밋 `b37f49c`의 판본](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/b37f49c104124f92a9fb34ffae9ab32e802c5db7/02_research/00_topics/RESULTS.md#moved-verdicts-2026-12-05)에 있다. 현재 유효한 판정은 위쪽 결과와 각 토픽 카드를 따른다.

### VLA 정책 (vla)

| 질문 | 판정 | 근거 요지 | 다시 볼 조건 |
|---|---|---|---|
| <a id="vla--단일-vla-내부의-rl가치-표현-공동-학습--gap-unified"></a>[GAP-UNIFIED: 단일 VLA 내부에서 RL·가치 표현을 공동 학습하는가](../../01_paper/research/gaps/04_vla_gaps.md#단일-vla-내부의-rl가치-표현-공동-학습--gap-unified) | CURATION-HYPOTHESIS / 우선 탐색 | N1: 초기화 범위·joint clipping 간접 효과 확인. Goal binding·group별 clipping 설계, feasibility·behavior 미검증. Docker stdlib 제어 검사 15개 통과는 PyTorch gradient·robot behavior 검증 아님 [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/unified_vla_rl/%EB%82%B4%EC%9A%A9/README.md#n1-review) | 실제 CUDA build·goal binding·gradient 경로를 P0 재개에서 확인해야 함. 일반 detach 비교 이상의 기여가 필요. |
| <a id="vla--숨은-시연-정보coverage-연결--gap-cf1cf2"></a>[GAP-CF1/CF2: 숨은 시연 정보와 coverage를 연결할 수 있는가](../../01_paper/research/gaps/04_vla_gaps.md#숨은-시연-정보coverage-연결--gap-cf1cf2) | 일반 deconfounding·cue 대 시연량 비교 NO-GO / 공개 자료 설계 종료(문헌 진단) | GAP-CF2 자료 심사 후 공개 자료 설계 종료. 사후 language annotation·미래 state 차분 action·데이터 통합을 행동 전 시연 정보의 기록으로 해석하지 않음. CIVIL의 비용 기록 코드는 확인했지만 전체 비교 자료 연결은 미확보. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/CAUSAL_DATA_SUFFICIENCY_REVIEW_2026-10-23.md) | 새 증거가 필요. 동일 schema 확인이나 GPU 확보만으로 재개하지 않음. |
| <a id="vla--반응형-navigation의-계획-변경--gap-p4"></a>[GAP-P4: 반응형 navigation의 계획 변경(GAP-PLAN 소유)](../../01_paper/research/gaps/04_vla_gaps.md#반응형-navigation의-계획-변경--gap-p4) | 진단 HOLD / native VLA HOLD | P4에서 Docker 상태 기반384 branch를 비교했으나 위험·보정 악화 joint gate 미통과. image/language 정책 실행이나 VLA 성능의 부정 결과 아님. ABot loop에 reactive pedestrian·physical clock 연결 미확인. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/experiments/reactive_nav_pilot/RESULTS.md) | 이미지/언어가 route 선택을 바꾸는 task와 checkpoint/controller/time/evaluator packet을 따로 확보해야 함. |
| <a id="vla--변형체의-task-conditioned-탐색--gap-de1de2"></a>[GAP-DE1/DE2: 변형체에서 task-conditioned 탐색이 필요한가](../../01_paper/research/gaps/04_vla_gaps.md#변형체의-task-conditioned-탐색--gap-de1de2) | 일반 방법 NO-GO / 탐색 필요성 진단 REVISE/HOLD / 공개 자산 설계 종료·문헌 진단 HOLD | GAP-DE2 심사: Scene의 물성 knob, object segmentation text, 목표 PCD, 공개 dynamics checkpoint를 모은 것만으로 native VLA 비교가 성립하지 않음. native VLA를 실행해 얻은 부정 결과가 아님. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/DEFORMABLE_ASSET_SUFFICIENCY_REVIEW_2026-10-24.md) | Task pair·행동 전 정보·단순 feedback·물리 비용·실제 평가를 잇는 새 근거가 생길 때 재심사. |
| <a id="vla--world-model-후보-선택과의-연결"></a>[World-model 후보 선택과의 연결](../../01_paper/research/gaps/04_vla_gaps.md#world-model-후보-선택과의-연결) | 판정 없음(기록) | 남은 문장은 E2의 chunk timing이나 C4/C6의 과거 판단을 우회하지 않는다는 제약 하나뿐. | — |
| <a id="vla--rl-후학습에서-지시별-행동-구분-능력의-보존-조건--gap-langret"></a>[GAP-LANGRET: RL 후학습에서 지시별 행동 구분 능력의 보존 조건](../../01_paper/research/gaps/04_vla_gaps.md#rl-후학습에서-지시별-행동-구분-능력의-보존-조건--gap-langret) | 독립 방법 주제 분리 보류 / UNIFIED 후속 보존 분석으로 통합 | 11/12 LANGRET-N1/N2 완료. RL’s Razor·TEMPO 등 직접 선행 대조 후 SimpleVLA-RL 최종본 G.2와 코드의 병렬 이산 토큰 경로 선택. token KL을 실행 명령/궤적 KL로 부르지 않음. GAP-RETENTION 일반 방법 보류 유지. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/unified_vla_rl/%EB%82%B4%EC%9A%A9/README.md#langret-n2) | Native 준비/검증 상태는 전용 재현 문서(LANGRET P0 준비)를 따름. |
| <a id="vla--gap-retention--올바른-replay로도-남는-지속학습-문제가-있는가"></a>[GAP-RETENTION: 올바른 replay로도 남는 지속학습 문제가 있는가](../../01_paper/research/gaps/04_vla_gaps.md#gap-retention--올바른-replay로도-남는-지속학습-문제가-있는가) | 방법 주제로는 보류 | 알려진 recipe의 적용 경계 확인에 한정. 여러 순서의 반복 학습이 필요해 네 VLA 질문 중 검증 비용이 큼. E1의 cross-robot 보존이나 초기 RL transfer의 RETIRED 판정을 바꾸지 않음. | GPU가 있어도 즉시 재개하지 않음. 기각: 충분한 ER·normalizer 수정으로 현상이 없어지거나 선행 task/phase scaling 분석과 차이가 없으면 종료. |
| <a id="vla--gap-memory--필요한-기억과-실행-능력-부족을-분리한-평가가-남는가"></a>[GAP-MEMORY: 필요한 기억과 실행 능력 부족을 분리한 평가가 남는가](../../01_paper/research/gaps/04_vla_gaps.md#gap-memory--필요한-기억과-실행-능력-부족을-분리한-평가가-남는가) | 직접 충돌이 강한 보류 | 독립 memory module·새 benchmark로 채택 안 함. N3 source/합성 계약 17/17 PASS는 실제 feature/model 연결·관측 equality 증거 아님(전체 N3 PARTIAL). DATA-TRANSFER가 질문 소유, 채택·수집·학습 HOLD. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/PROXY_OBSERVATION_REPAIR_REVIEW_2026-10-25.md) | 시뮬레이터·checkpoint·타임스탬프·GPU 필요(현재는 source/interface 비교까지). native qualification은 로컬 Docker 자원 대기. |
| <a id="vla--gap-latent--영상에서-배운-행동-표현의-이득은-어떤-물리-조건까지-전달되는가"></a>[GAP-LATENT: 영상에서 배운 행동 표현 이득은 어떤 물리 조건까지 전달되나](../../01_paper/research/gaps/04_vla_gaps.md#gap-latent--영상에서-배운-행동-표현의-이득은-어떤-물리-조건까지-전달되는가) | 일반 supervision/alignment/proxy 주장 NO-GO / 물리 조건 진단 REVISE / HOLD | GAP-L2 검토 완료. 공개 weight 목록은 확인했지만 payload/호환성/runtime은 미검증이며 GPU만으로 해소되지 않음. 문헌·정적 감사는 완료. | 실제 task·관측 가능한 물리 개입·split·checkpoint/정규화 연결과 선행과 갈리는 예측이 필요. E1 정상 정렬 이후 effect 정보 질문으로 수렴하면 기존 gate로 합침. |
| <a id="vla--vla-공백-후보의-추가-대조--2026-10-23-gap-v2"></a>[GAP-V2: VLA 공백 후보의 추가 대조 (2026-10-23)](../../01_paper/research/gaps/04_vla_gaps.md#vla-공백-후보의-추가-대조--2026-10-23-gap-v2) | 판정 없음(기록) | 남은 문장은 기존 GAP-DATA·C1–C6·D1–D3·E1/E2의 판정은 그대로라는 것 하나뿐. | — |
| <a id="vla--gap-data--언어행동-supervision을-언제-어떻게-보완할-것인가"></a>[GAP-DATA: 언어·행동 supervision을 언제 어떻게 보완할 것인가](../../01_paper/research/gaps/04_vla_gaps.md#gap-data--언어행동-supervision을-언제-어떻게-보완할-것인가) | 직접 충돌이 강한 보류 질문 / CURATION-HYPOTHESIS | 갱신 2026-10-23. 현재 새 프로젝트로 채택하지 않음. C2의 실행 경로 제약이나 E1의 로봇 간 action/effect 정렬을 자동 재개하지 않음. GAP-CONTACT는 GAP-R2 직접 비교 후 진단 후보 HOLD로 축소. | — |
| <a id="vla--gap-term--자율-종료-조건에-따른-정책-선택"></a>[GAP-TERM: 자율 종료 조건에 따른 정책 선택](../../01_paper/research/gaps/04_vla_gaps.md#gap-term--자율-종료-조건에-따른-정책-선택) | 독립 후보 NO-GO·진단 HOLD(TERM1); 방법 NO-GO/진단 HOLD | GAP-TERM1에서 당시 독립 후보 NO-GO·진단 HOLD. GAP-SELECT-E1에서 HANDOFF를 먼저 탐색하기로 하고 TERM의 goal/종료/controller 구별만 사용. AUTH4는 고유 이득 미확보로 방법 채택 NO-GO·진단 HOLD. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_TERMINATION_CONTRACT_REVIEW_2026-10-27.md) | 실제 선택 변화·안정성은 자료·실험 필요 미확인(같은 source 감사 반복 안 함). E2-R1은 일관된 task/model/normalizer/evaluator packet 필요. |
| <a id="vla--c1-재탐색--추가-관측을-언제-생략할-수-있는가"></a>[C1: 추가 관측을 언제 생략할 수 있는가](../../01_paper/research/gaps/04_vla_gaps.md#c1-재탐색--추가-관측을-언제-생략할-수-있는가) | C1-E1 DONE; 대안 후보 유지(rollout·학습 HOLD 유지) | 지정 3편과 기존 C1 비교에서 효과·독립 논문 가치·신규성 미확인. 과거 C1의 competence 미확인은 관측 전략의 부정 결과가 아님. GAP-SELECT-E1에서 HANDOFF를 첫 우선 후보로 선정했으나 C1의 효과 반증·가치 없음 판정은 아님. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/C1_OBSERVATION_COST_REVIEW_2026-10-28.md) | 실제 skip 가치·단순 규칙의 충분성은 실험 필요·미확인. 단순 규칙으로 충분하면 RL 도입 중단. Endpoint-policy 호환성만 보이면 HANDOFF에 통합. |
| <a id="vla--지시-실행-가능성과-관측에-따른-행동-선택"></a>[지시 실행 가능성과 관측에 따른 행동 선택](../../01_paper/research/gaps/04_vla_gaps.md#지시-실행-가능성과-관측에-따른-행동-선택) | 현재 설계의 추가 투자 중단 | 기본 완료 능력과 개별 성공 보존이 모든 조건에서 확보되지 않았고, 독립적인 논문 기여의 근거가 부족함. | 이 구분을 충족하는 새 질문과 강한 단순 대조가 있어야 재검토. |
| <a id="vla--기존-후보와-함께-심사한-vla--rl-질문"></a>[기존 후보와 함께 심사한 VLA + RL 질문](../../01_paper/research/gaps/04_vla_gaps.md#기존-후보와-함께-심사한-vla--rl-질문) | VRL 종료; 시각 피드백 독립 방법 개발 보류 | 11월 5일 기존 후보를 VLA·RL 문헌과 함께 검토. 11월 17일 VRL을 종료하고 시각 피드백을 신뢰성 조사의 출발점으로 삼음. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/INTEGRATED_GAP_REVIEW_2026-11-05.md) | — |
| <a id="vla--단일-vla의-rl-이득과-대안-설명--2026-11-08"></a>[단일 VLA의 RL 이득과 대안 설명](../../01_paper/research/gaps/04_vla_gaps.md#단일-vla의-rl-이득과-대안-설명--2026-11-08) | 기존 후보 판정 유지 | 남은 문장은 기존 후보 판정과 사용자 정독 상태를 유지한다는 것뿐이며 근거 문장은 없음. | — |
| <a id="vla--새-직접-선행의-학습-대상과-배포-구조"></a>[새 직접 선행의 학습 대상과 배포 구조](../../01_paper/research/gaps/04_vla_gaps.md#새-직접-선행의-학습-대상과-배포-구조) | 판정 없음(기록) | 등록 당시에는 연구 계약·순위를 바꾸지 않음. 현행 유지·폐기는 주제 index를 따름. | — |
| <a id="vla--같은-목표의-환경별-rl-적응을-단일-정책에-통합할-수-있는가--2026-11-17"></a>[같은 목표의 환경별 RL 적응을 단일 정책에 통합할 수 있는가](../../01_paper/research/gaps/04_vla_gaps.md#같은-목표의-환경별-rl-적응을-단일-정책에-통합할-수-있는가--2026-11-17) | CURATION-HYPOTHESIS / R1 이력, R2 현재 선택에서 제외 | R2 재검색에서는 방법 기여가 더 구체적인 접촉 관계 기반 탐색 분포를 다음 검토 대상으로 선택함. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/NEW_FIELD_SCOUT_2026-11-17.md#relation-exploration) | — |
| <a id="vla--물체-자세3d-추정을-단일-vla의-행동에-연결하는-조건--2026-11-17"></a>[물체 자세·3D 추정을 단일 VLA의 행동에 연결하는 조건](../../01_paper/research/gaps/04_vla_gaps.md#물체-자세3d-추정을-단일-vla의-행동에-연결하는-조건--2026-11-17) | 2번 후보 N1(2026-11-18) | TASK-GEOMETRY는 정책에 중요한 추정 오차를 학습한다는 기존 원리를 새 기여에서 제외. 동일 VLA 입력의 통제된 오류 개입을 먼저 검토하며 frozen 진단·geometry adapter 학습·정책 공동 갱신을 구분. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/task_geometry_estimation/%EB%82%B4%EC%9A%A9/README.md#n1-question) | 실제 효과나 사용자 정독 상태는 승격하지 않음(미확인). |

### 세계 모델과 안전 (safety)

| 질문 | 판정 | 근거 요지 | 다시 볼 조건 |
|---|---|---|---|
| <a id="safety--gap-sysid--파라미터를-더-맞출-것인가-모델의-상태구조를-바꿀-것인가"></a>[GAP-SYSID: 파라미터를 더 맞출지, 모델 상태·구조를 바꿀지](../../01_paper/research/gaps/05_safety_gaps.md#gap-sysid--파라미터를-더-맞출-것인가-모델의-상태구조를-바꿀-것인가) | REVISE / 진단 후보 HOLD | GAP-W2에 본문 3편·SPI-Active 고정 source/config 기록. 공개 경로는 Isaac Gym/CUDA·controller checkpoint 요구, replay/sim2real release 일부 미완료. 반례 실험 미실행. Native VLA 현상·자산 미확보. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/GAP_W2_COMPARATIVE_REVIEW_2026-10-23.md) | 같은 관측·probe 예산에서 두 model family를 구분할 물리 사례 필요. lag/history 보정으로 설명되면 독립 method 중단. dual-control 계보 신규성 감사 남음. |
| <a id="safety--gap-wm--vla-후보-수분포가-바뀐-뒤에도-world-model-선택을-믿을-수-있는가"></a>[GAP-WM: 후보 수·분포 변화 뒤 world-model 선택을 믿을 수 있는가](../../01_paper/research/gaps/05_safety_gaps.md#gap-wm--vla-후보-수분포가-바뀐-뒤에도-world-model-선택을-믿을-수-있는가) | CURATION-HYPOTHESIS; 일반 방법 NO-GO / 조건부 진단 REVISE·HOLD | 공개 code 3개 revision을 정적으로 확인했으나 후보–모델 점수–독립 실제 결과 packet과 native 실행은 미확보. Planner 계보와 frozen VLA의 interface 호환성 확인 전 CEM/gradient를 즉시 구현하지 않음. | 동일 상태의 후보–모델 점수–독립 실제 결과 packet과 단순 대안 이후 남는 예측 필요. dWorldEval·robust MPC·calibration 계보 감사 선행. GPU만으로 재개 안 함. |
| <a id="safety--2026-10-23-외부-문헌으로-좁힌-범위"></a>[2026-10-23 외부 문헌으로 좁힌 범위](../../01_paper/research/gaps/05_safety_gaps.md#2026-10-23-외부-문헌으로-좁힌-범위) | C4/C6 판단 유지 | 신규 registry 등록은 없고 C4/C6의 판단도 유지함. | — |
| <a id="safety--gap-auth--정책의-목표-추정-오류가-보호-대상-설정으로-전파되는가"></a>[GAP-AUTH: 목표 추정 오류가 보호 대상 설정으로 전파되는가](../../01_paper/research/gaps/05_safety_gaps.md#gap-auth--정책의-목표-추정-오류가-보호-대상-설정으로-전파되는가) | 현재 방법 채택 NO-GO·진단 HOLD | YOLOE 20파일·AEGIS 2파일 지정 구간과 checkpoint metadata로 공통 지각 후보를 좁힘. 초기 지시 grounding+identity 고정+최신 geometry 이후 고유 이득 미확보. Packet PARTIAL·native/효과 미검증이며 실험적 반증이 아님. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_CONTACT_AUTHORIZATION_BASELINE_REVIEW_2026-10-27.md) | 자연 instance/RGB-D/time/action/contact packet·validated readout·R-init/I-init/threshold/단순 재평가 이후 예측 새로 확보 시 심사 |
| <a id="safety--vla의-시뮬레이션-rl-업데이트와-접촉동역학-일반화"></a>[VLA의 시뮬레이션 RL 업데이트와 접촉·동역학 일반화](../../01_paper/research/gaps/05_safety_gaps.md#vla의-시뮬레이션-rl-업데이트와-접촉동역학-일반화) | 두 후보 중 두 번째; 예비 질문으로 보존 | 접촉이 중요한 manipulation의 RL 후학습 신뢰성은 행동상 중요성이 크나, 강한 선행 실증 연구가 있고 물리 타당성·여러 checkpoint 학습·실물 확인 부담이 높음. 11/09 행동 학습으로 좁힌 접촉 적응 분기를 먼저 검토. 환경/adapter 확인·실험 미수행. | 대규모 benchmark·새 강건 RL 방법의 개발은 현상 확인 후 결정(작은 진단은 막지 않음). |
| <a id="safety--시각-실패-정보가-실제-복구-결정을-바꾸는가"></a>[시각 실패 정보가 실제 복구 결정을 바꾸는가](../../01_paper/research/gaps/05_safety_gaps.md#시각-실패-정보가-실제-복구-결정을-바꾸는가) | 이전 후보 중 7개 폐기 | 이전 후보 중 7개는 폐기했고(RESULTS.md) 과거 문헌 질문을 자동 실행 계획으로 해석하지 않음. | — |

### 로봇 학습 (learning)

| 질문 | 판정 | 근거 요지 | 다시 볼 조건 |
|---|---|---|---|
| <a id="learning--gap-data-transfer--좋은-학습-데이터의-선택-기준은-모델과-작업이-바뀌어도-유지되는가"></a>[GAP-DATA-TRANSFER: 데이터 선택 기준이 모델·작업 변화에도 유지되나](../../01_paper/research/gaps/02_learning_gaps.md#gap-data-transfer--좋은-학습-데이터의-선택-기준은-모델과-작업이-바뀌어도-유지되는가) | 일반 전이 주장 NO-GO / 조건 예측 후보 HOLD; 진단 REVISE/HOLD, N3 gate NOT_MET | 직접 비교 5편·DataMIL/CUPID/smoothness 대조, 실행 manifest 없음. N3-A DONE(Docker 계약 17/17·patch hash 대조 통과), 전체 N3 PARTIAL: HDF5/모델 adapter·관측 equality·native 효과 미검증. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/PROXY_OBSERVATION_REPAIR_REVIEW_2026-10-25.md) | 새 조건 예측과 ID·split·target evaluator 구성이 구체화되면 작은 pilot 검토. 새 증거 또는 N3-B qualification 이후. GPU 확보만으로 시작 안 함. |
| <a id="learning--gap-causal--편향된-offline-data에서-무엇을-알-수-있고-어떤-추가-정보가-필요한가"></a>[GAP-CAUSAL: 편향된 offline data로 알 수 있는 것과 추가 정보](../../01_paper/research/gaps/02_learning_gaps.md#gap-causal--편향된-offline-data에서-무엇을-알-수-있고-어떤-추가-정보가-필요한가) | 일반 방법/단순 recipe 비교 NO-GO; 현재 공개 자료 설계 종료·문헌 진단 보존(CURATION-HYPOTHESIS 유지) | 현재 공개 자료를 쓰는 설계는 문헌 진단으로 종료. causal learning 분야 전체의 NO-GO가 아님. 초기 RL 전이·C2·E1/E2 판정 유지. | 행동 전 정보·원본 join·수집 비용·평가가 연결된 새 자료 또는 정당화된 식별 설계와 단순 대안 이후의 조건 예측 확보 시 재심사. 같은 metadata 반복·GPU 확보만으로 시작 안 함. |
| <a id="learning--2026-공식-보완-데이터-구성과-배포-경험의-개입-위치"></a>[데이터 구성과 배포 경험의 개입 위치(2026 공식 보완)](../../01_paper/research/gaps/02_learning_gaps.md#2026-공식-보완-데이터-구성과-배포-경험의-개입-위치) | NO-GO / 보류; 초기 전이 연구 RETIRED, DATA-TRANSFER/C6 재개 안 함 | 현재 label·coverage와 runtime 미충족으로 NO-GO, ECT의 직접 충돌 때문에 보류. 일반 robustness/암기 benchmark는 미채택. 기존 RL 전이 후보 판단을 자동 재개하지 않음. 종료 평가 질문은 별도 비교 계약. | 초기 전이 연구는 새 승인·qualification 필요. label·coverage·runtime 미충족. 보류 항목은 C2/E1·RL 전이 재개 근거로 쓰지 않음. |
| <a id="learning--기반-원전으로-최신-vla-rl의-기여를-구분하기"></a>[기반 원전으로 최신 VLA RL의 기여를 구분하기](../../01_paper/research/gaps/02_learning_gaps.md#기반-원전으로-최신-vla-rl의-기여를-구분하기) | 기존 전이 NO-GO/HOLD 해제하지 않음 | 기반 원전 등록은 기존 전이 NO-GO/HOLD를 해제하지 않는다는 한 문장만 옮겨짐. | — |
| <a id="learning--작업-중-변하는-접촉-관계와-vla의-rl-탐색--2026-11-17"></a>[작업 중 변하는 접촉 관계와 VLA의 RL 탐색](../../01_paper/research/gaps/02_learning_gaps.md#작업-중-변하는-접촉-관계와-vla의-rl-탐색--2026-11-17) | 설계 REVISE 후 탐색 계속(CURATION-HYPOTHESIS / N1 선행·N2 입출력 계약 완료) | N2: π₀.₅ state token/quantile inverse·no-grad sampler와 RoboTwin RL 경로의 정지 잡음/궤적 축약을 대조해 actor·controller 효과 분리 명세. P0-PREP은 정적 검사만, launcher daemon 실패(exit3). | 다음은 호환 로컬 NVIDIA의 bounded P0. Docker 검사·native 효과·실행·reading status는 승격하지 않음(미확보). |

### 계획과 제어 (control)

| 질문 | 판정 | 근거 요지 | 다시 볼 조건 |
|---|---|---|---|
| <a id="control--gap-hri--협업에서-질문설명행동-개입의-가치는-상대에-따라-어떻게-달라지는가"></a>[GAP-HRI: 협업에서 질문·설명·행동 개입의 가치가 상대에 따라 달라지는가](../../01_paper/research/gaps/01_control_gaps.md#gap-hri--협업에서-질문설명행동-개입의-가치는-상대에-따라-어떻게-달라지는가) | 일반 방법 NO-GO / 조건부 진단 REVISE·HOLD(CURATION-HYPOTHESIS) | 2026-10-23 GAP-H1: 14편·지정 본문 7편·공개 interface 비교. HRI 전체가 해결됐다는 판정 아님. 공개 source 정적 검토는 실행 준비도 보장이 아님. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/HRI_HELP_RELIABILITY_REVIEW_2026-10-23.md) | Question–reply–native outcome과 시점이 연결된 packet, 자연스러운 response 조건의 중요성, 단순 대안 이후 전이 가능한 예측 필요. GPU 확보만으로 검증 불가. |
| <a id="control--gap-plan--반응하는-상대가-있는-환경에서-안전-보장은-언제-유지되는가"></a>[GAP-PLAN: 반응하는 상대가 있는 환경에서 안전 보장은 언제 유지되는가](../../01_paper/research/gaps/01_control_gaps.md#gap-plan--반응하는-상대가-있는-환경에서-안전-보장은-언제-유지되는가) | 일반 adaptive safety/replanning 방법 NO-GO / 현재 상태 진단 HOLD / native VLA HOLD; 현재 설계 추가 rollout·학습 종료/HOLD | GAP-P4: Docker 계약 13/13·3개 scene/150 tick 통과, 3,000 prediction ID·2,760 성숙 record 재결합. 좁은 synthetic 반례/부정 근거만 생겼고 일반 가설 미승격. GenSafeNav 재현·조건부 위험의 연구 증거 아님. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/experiments/reactive_nav_pilot/RESULTS.md) | Geometry/진행·단순 대안과 갈리는 독립적 조건 예측을 새 protocol로 심사하기 전 재개 안 함. Native VLA는 별도 연결 packet 확보 전 HOLD. |

### 접촉 조작 (manipulation)

| 질문 | 판정 | 근거 요지 | 다시 볼 조건 |
|---|---|---|---|
| <a id="manipulation--gap-deform--물성고정-조건의-모호성이-언제-추가-탐색을-필요로-하는가"></a>[GAP-DEFORM: 물성·고정 조건의 모호성이 언제 추가 탐색을 필요로 하는가](../../01_paper/research/gaps/03_manipulation_gaps.md#gap-deform--물성고정-조건의-모호성이-언제-추가-탐색을-필요로-하는가) | 현재 공개 자산 기반 설계 종료·문헌 진단 HOLD / 일반 방법 NO-GO / native VLA HOLD | 2026-10-24 GAP-DE2 DONE: 독립 material/anchor 조건과 행동 전 관측·실제 command/시간/시도 비용·goal evaluator를 함께 갖춘 비교 구성 미확보. 조건 예측은 CURATION-HYPOTHESIS, 실험으로 반박한 것 아님. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/DEFORMABLE_ASSET_SUFFICIENCY_REVIEW_2026-10-24.md) | 새 source 또는 구체 수집 계획과 단순 대안 이후 차별적 예측이 있을 때 재심사. GPU·같은 metadata 재조회로 DE3/학습 자동 시작 안 함. |
| <a id="manipulation--gap-contact--접촉-센서가-필요한-조건과-제어-개선으로-충분한-조건"></a>[GAP-CONTACT: 접촉 센서가 필요한 조건과 제어 개선으로 충분한 조건](../../01_paper/research/gaps/03_manipulation_gaps.md#gap-contact--접촉-센서가-필요한-조건과-제어-개선으로-충분한-조건) | REVISE / 진단 후보 HOLD / CURATION-HYPOTHESIS | 2026-10-23 GAP-R2: 8편 지정 본문/부록과 공개 interface 대조, 기존 연구와 다른 예측을 확보하지 못해 새 방법 착수 보류. doorknob variation도 보수적 행동을 배제하지 않으면 센서 필요성 증명 불가(연구자 해석). [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/CONTACT_INTERFACE_REVIEW_2026-10-23.md) | 충분한 history/proprio·고전 feedback과 달리 미관측 task/기계 조건에서 개입 선택을 예측할 근거가 생길 때만. Hardware·동기화·calibration·실행 자산 필요. |
| <a id="manipulation--접촉-조작에서-vla-rl과-가변-임피던스-제어"></a>[접촉 조작 VLA RL에서 동작/관절 강성 공동 RL이 동작만 RL보다 나은가](../../01_paper/research/gaps/03_manipulation_gaps.md#접촉-조작에서-vla-rl과-가변-임피던스-제어) | 좁은 탐색 유지(CURATION-HYPOTHESIS) / 일반 방법 미채택 / D2 HOLD | GAP-CONTACT-RL-N2 내부 비실험 설계 완료(π₀ Flow-SDE/PPO, charger block1 부분 과제). gain 동기화 정적 추적만, runtime 미구현. Docker stdlib16검사 통과, native physics/RGB/gain·정책 효과 미검증. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/contact_adaptation/%EC%9E%AC%ED%98%84%20%EB%B0%A9%EB%B2%95/README.md#n2-interface) | 다음 P0-A: 호환 local NVIDIA 재개 경로(현재 Mac ARM64 Docker NVIDIA allocation 실패). 전체 RL 환경·SFT/normalizer는 별도. |
| <a id="manipulation--controller-gain과-정책-학습의-기여-분리"></a>[Controller gain과 정책 학습의 기여 분리](../../01_paper/research/gaps/03_manipulation_gaps.md#controller-gain과-정책-학습의-기여-분리) | 판정 없음(기록) | 기존 physics P0 상한·재개 조건을 유지한다는 한 문장만 옮겨짐. | 기존 physics P0 재개 조건을 따름(이 절에는 조건 미기재). |

### 이동과 전신 제어 (mobility)

| 질문 | 판정 | 근거 요지 | 다시 볼 조건 |
|---|---|---|---|
| <a id="mobility--gap-thermal--순간적으로-가능한-행동을-장시간-반복할-수-있는가"></a>[GAP-THERMAL: 순간적으로 가능한 행동을 장시간 반복할 수 있는가](../../01_paper/research/gaps/06_mobility_gaps.md#gap-thermal--순간적으로-가능한-행동을-장시간-반복할-수-있는가) | 문헌 보존 대상(hardware/데이터 확보 전) | hardware/데이터 확보 전이며 GPU만으로 재개 가능한 주제가 아님. | hardware/데이터 확보. GPU만으로는 재개 불가. |
| <a id="mobility--접촉을-유지하는-이동-조작의-단일-vla-강화학습"></a>[접촉을 유지하는 이동 조작의 단일 VLA 강화학습](../../01_paper/research/gaps/06_mobility_gaps.md#접촉을-유지하는-이동-조작의-단일-vla-강화학습) | 우선 실행 후보로 올리지 않음 | 공개 mobile checkpoint/환경/실물 플랫폼을 아직 고정하지 않았고, 석사 범위의 검증 부담이 큼. | 공개 mobile checkpoint/환경/실물 플랫폼 미고정. |

### 3D 인식 (perception)

| 질문 | 판정 | 근거 요지 | 다시 볼 조건 |
|---|---|---|---|
| <a id="perception--gap-geometry--지도-안에서-안전한-경로가-실제-공간에서도-안전하려면-무엇이-필요한가"></a>[GAP-GEOMETRY: 지도상 안전 경로가 실제 공간에서도 안전할 조건](../../01_paper/research/gaps/07_perception_gaps.md#gap-geometry--지도-안에서-안전한-경로가-실제-공간에서도-안전하려면-무엇이-필요한가) | REVISE / 진단 후보 HOLD | GAP-W2: 지정 본문 5편과 공개 interface 대조. 새 가설은 CURATION-HYPOTHESIS, 실제 안전 효과 미검증. C1 learned observation selector·D2 attached-object planning 자동 재개 아님. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/GAP_W2_COMPARATIVE_REVIEW_2026-10-23.md) | 누락과 위치 오차를 분리한 scene–sensor–GT 구성 및 unknown/margin 기준으로 설명되지 않는 구체적 예측이 생기면 재검토. 문헌 검색 반복·새 planner 구현은 아님. |
| <a id="perception--미지의-손목-카메라-장착-변화와-행동-기반-적응--2026-11-17"></a>[미지의 손목 카메라 장착 변화에 행동 기반으로 적응할 수 있는가](../../01_paper/research/gaps/07_perception_gaps.md#미지의-손목-카메라-장착-변화와-행동-기반-적응--2026-11-17) | R2 현재 선택에서 제외; RP-3 RETIRED(CURATION-HYPOTHESIS) | R1 이력만 있고 R2 현재 선택에서 제외, RP-3는 RETIRED. 이 절에 근거 상세는 없음. | history·정보 비용·cause attribution을 다시 갖춰야 함. |
| <a id="perception--물체-pose-모호성과-작업에-필요한-geometry--2026-11-17"></a>[물체 pose 모호성과 작업에 필요한 geometry 추정](../../01_paper/research/gaps/07_perception_gaps.md#물체-pose-모호성과-작업에-필요한-geometry--2026-11-17) | REVISE 후 작은 진단 CONTINUE; native 검증 대기 | pose: N2에서 실제 VLA 4-step 후보·pose 집합·성공 label·배치/방향 evaluator 명세, P0 코드 준비. geometry: P0 코드·재개 명령 작성, Depth 입력 개입 구현 준비. 둘 다 daemon 실패로 결과 없음, fixture는 증거 아님. [근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/task_geometry_estimation/%EB%82%B4%EC%9A%A9/README.md#n1-result) | local daemon 연결 후 native 검증 필요. 기본 조작 능력·native 효과 미확보. |

### 통합 VLA의 행동 공간 (vla_action_space)

| 질문 | 판정 | 근거 요지 | 다시 볼 조건 |
|---|---|---|---|
| <a id="vla_action_space--여러-연구에서-반복된-한계와-후속-방향"></a>[VLA action space 반복 한계에서 도출한 양팔 압축 관계 보존 후보](../../01_paper/research/gaps/04-1_vla_action_space_gaps.md#여러-연구에서-반복된-한계와-후속-방향) | 진입 기준 재검토 후 소규모 수치 오차 탐색 진행 | 이 비교에서 양팔 압축의 관계 보존 후보를 도출. 결과·한계·이전 판정은 t02 문서에 둠. [근거](./t02/01_contents/README.md) | — |

### synthesis 본문 (synthesis)

| 질문 | 판정 | 근거 요지 | 다시 볼 조건 |
|---|---|---|---|
| <a id="synthesis--02_learningmd-2026-10-25-top-tier-보완--읽기-전-비교-연결"></a>[learning top-tier 보완 문헌과 GAP-CF·GAP-N의 기존 판정](../../01_paper/synthesis/02_learning.md#2026-10-25-top-tier-보완--읽기-전-비교-연결) | GAP-CF·GAP-N 기존 HOLD 유지 | GAP-CF·GAP-N의 기존 HOLD와 정보/비용 비교 요건을 유지한다는 한 문장만 옮겨짐. | 기존 정보/비용 비교 요건을 따름(이 절에 상세 없음). |
| <a id="synthesis--03_manipulationmd-registry-연결-갱신--2026-10-25"></a>[manipulation registry 연결 갱신과 GAP-DE의 기존 판정](../../01_paper/synthesis/03_manipulation.md#registry-연결-갱신--2026-10-25) | GAP-DE 기존 HOLD 유지 | 정보 이득이나 예측 오차 감소를 task 성공 개선으로 대체하지 않음. | 정보 이득·예측 오차 감소가 아닌 task 성공 개선 근거 필요. |
| <a id="synthesis--04_vlamd-registry-연결-갱신--2026-10-25"></a>[RoboMME 등록과 N3 기존 후보의 판정](../../01_paper/synthesis/04_vla.md#registry-연결-갱신--2026-10-25) | 기존 후보 HOLD 유지 | RoboMME를 등록했어도 현재 N3 native 관측 일치는 미검증. | N3 native 관측 일치 검증 필요. |
| <a id="synthesis--04_vlamd-2026-10-25-top-tier-보완--읽기-전-비교-연결"></a>[VLA top-tier 보완 문헌과 memory/latent-action HOLD](../../01_paper/synthesis/04_vla.md#2026-10-25-top-tier-보완--읽기-전-비교-연결) | 기존 memory/latent-action HOLD 자동 해제 안 함 | 보완 문헌은 새 방법의 직접 선행이며 기존 memory/latent-action HOLD를 자동 해제하는 근거가 아님. | — |
| <a id="synthesis--05_safetymd-2026-10-25-top-tier-보완--읽기-전-비교-연결"></a>[safety top-tier 보완 문헌과 GAP-WM·SYSID의 기존 판정](../../01_paper/synthesis/05_safety.md#2026-10-25-top-tier-보완--읽기-전-비교-연결) | GAP-WM·SYSID 기존 직접 충돌 및 HOLD 유지 | GAP-WM·SYSID의 기존 직접 충돌 및 HOLD를 유지한다는 한 문장만 옮겨짐. | — |
| <a id="synthesis--04_vlamd-ψ₀의-학습제어-경계--2026-11-16"></a>[Ψ₀의 학습·제어 경계로 UNIFIED/LANGRET 질문의 통제변수 보강](../../01_paper/synthesis/04_vla.md#ψ₀의-학습제어-경계--2026-11-16) | 판정 없음(기록) | 기존 UNIFIED/LANGRET 질문의 통제변수를 보강하며 후보 gate·실행 우선순위는 변경하지 않음. | — |
