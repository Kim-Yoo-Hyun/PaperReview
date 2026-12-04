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

2026-11-19 [로보틱스 연구 동향](../../01_paper/research/robotics_trends_gaps.md#lab-gap-screen)의 실물 장비 기준 재검토에서 내린 판정과 조건별 탐색 질문이다. 판정의 문헌 근거(원장 태그 집계, 최근 3개월 경쟁 연구)는 그 문서에 남아 있다.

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

이 표는 장비를 특정하기 전의 조건별 탐색 질문이다. 학교 로봇팔과 G1의 접근성을 반영한 우선순위 및 기존 실기 전이·지도 제안의 투자 판단은 [현행 후보](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/README.md#robotics-gap-candidates)와 [선행 재검토](../../01_paper/research/robotics_trends_gaps.md#lab-gap-screen)에 정리했다.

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
