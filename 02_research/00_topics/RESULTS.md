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

<a id="moved-verdicts-2026-12-05"></a>

## gap 문서와 synthesis에서 옮긴 과거 판정·아이디어

2026-12-05에 research/의 gap 문서와 synthesis/에 섞여 있던 과거 후보 판정·재개 조건·진행 기록·방법 제안을 원문 그대로 옮겼다. 문단 전체는 그대로, 문장만 옮긴 것은 `>` 인용으로 둔다. 원래 자리에는 이 절로 가는 링크를 남겼다. 현재 유효한 판정은 이 문서 위쪽의 결과와 각 토픽 카드를 따른다.

### vla · 단일 VLA 내부의 RL·가치 표현 공동 학습 — GAP-UNIFIED

원래 위치: [vla_gaps.md § 단일 VLA 내부의 RL·가치 표현 공동 학습 — GAP-UNIFIED](../../01_paper/research/vla_gaps.md#단일-vla-내부의-rl가치-표현-공동-학습--gap-unified)

> **CURATION-HYPOTHESIS / 우선 탐색**이며 기존 pipeline 후보의 판정을 바꾸지 않는다.

**N1 보완:** [학습·목표 계약 검토](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/unified_vla_rl/%EB%82%B4%EC%9A%A9/README.md#n1-review)에서 merged warm-up + 새 LoRA라는 초기화 범위, joint clipping의 간접 효과, 목표 변경 시 배치가 바뀌는 원 환경을 확인했다. 같은 상태의 goal binding과 group별 clipping을 설계했지만 feasibility·behavior는 미검증이다. VLAC(pr-1111)·actor–critic 표현 연구(pr-1112)를 NEXT에 등록했으며 일반 detach 비교 이상의 기여가 필요한 상태를 유지한다.

P0-PREP에서는 위 비교의 실행 코드를 작성하고 local Docker의 stdlib 제어 검사 15개를 통과했다. 이는 PyTorch gradient나 robot behavior의 검증이 아니며 `CURATION-HYPOTHESIS`를 유지한다. 실제 CUDA build·goal binding·gradient 경로는 [P0 재개](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/unified_vla_rl/%EC%9E%AC%ED%98%84%20%EB%B0%A9%EB%B2%95/README.md#resume)에서 확인한다.

> **N2 내부 비실험 검토 완료:** [비교·종료 기준](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/unified_vla_rl/%EB%82%B4%EC%9A%A9/README.md#nonexperimental-completion)을 통합했다.

### vla · 숨은 시연 정보·coverage 연결 — GAP-CF1/CF2

원래 위치: [vla_gaps.md § 숨은 시연 정보·coverage 연결 — GAP-CF1/CF2](../../01_paper/research/vla_gaps.md#숨은-시연-정보coverage-연결--gap-cf1cf2)

> 일반 deconfounding 적용이나 cue 대 시연량 비교 자체는 NO-GO다.

[GAP-CF2 자료 심사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/CAUSAL_DATA_SUFFICIENCY_REVIEW_2026-10-23.md) 후 **현재 공개 자료를 쓰는 설계는 문헌 진단으로 종료**했다. 사후 language annotation·미래 state 차분 action·데이터 통합을 행동 전 시연 정보의 기록으로 바꾸어 해석하지 않는다. CIVIL의 비용 기록 코드는 확인했지만 전체 비교 자료 연결은 미확보다. 새 증거 없이 동일 schema 확인이나 GPU 확보만으로 재개하지 않는다.

### vla · 반응형 navigation의 계획 변경 — GAP-P4

원래 위치: [vla_gaps.md § 반응형 navigation의 계획 변경 — GAP-P4](../../01_paper/research/vla_gaps.md#반응형-navigation의-계획-변경--gap-p4)

반응형 navigation의 질문은 [GAP-PLAN](../../01_paper/research/control_gaps.md#gap-plan-2026)이 소유한다. [P3 계약 검사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/experiments/reactive_nav_contract/README.md#results) 이후 [P4](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/experiments/reactive_nav_pilot/RESULTS.md)에서 Docker 상태 기반384 branch를 비교했으나 위험·보정 악화 joint gate를 통과하지 못해 현재 진단은 HOLD다. 이는 image/language 정책 실행이나 VLA 성능의 부정 결과가 아니다. ABot의 검토한 pose/occupancy loop에는 reactive pedestrian·physical clock의 연결이 미확인이며 native VLA는 HOLD다. 이미지/언어가 route 선택을 바꾸는 task와 checkpoint/controller/time/evaluator packet을 따로 확보해야 한다.

### vla · 변형체의 task-conditioned 탐색 — GAP-DE1/DE2

원래 위치: [vla_gaps.md § 변형체의 task-conditioned 탐색 — GAP-DE1/DE2](../../01_paper/research/vla_gaps.md#변형체의-task-conditioned-탐색--gap-de1de2)

> 일반 방법 NO-GO, material–attachment 조합에 따른 탐색 필요성 진단은 REVISE/HOLD다.

[GAP-DE2](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/DEFORMABLE_ASSET_SUFFICIENCY_REVIEW_2026-10-24.md) 후 **현재 공개 자산 설계는 종료·문헌 진단 HOLD**다. Scene의 물성 knob, object segmentation text, 목표 PCD, 공개 dynamics checkpoint를 모은 것만으로 native VLA 비교가 성립하지 않는다. Task pair·행동 전 정보·단순 feedback·물리 비용·실제 평가를 잇는 새 근거가 생길 때 재심사한다. 이는 native VLA를 실행해 얻은 부정 결과가 아니다.

### vla · World-model 후보 선택과의 연결

원래 위치: [vla_gaps.md § World-model 후보 선택과의 연결](../../01_paper/research/vla_gaps.md#world-model-후보-선택과의-연결)

> E2의 chunk timing이나 C4/C6의 과거 판단을 우회하지 않는다.

### vla · RL 후학습에서 지시별 행동 구분 능력의 보존 조건 — GAP-LANGRET

원래 위치: [vla_gaps.md § RL 후학습에서 지시별 행동 구분 능력의 보존 조건 — GAP-LANGRET](../../01_paper/research/vla_gaps.md#rl-후학습에서-지시별-행동-구분-능력의-보존-조건--gap-langret)

> 기존 GAP-RETENTION의 일반 방법 보류는 유지한다.

**11/12 [LANGRET-N1/N2 완료](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/unified_vla_rl/%EB%82%B4%EC%9A%A9/README.md#langret-n2): 독립 방법 주제 분리를 보류하고 UNIFIED의 후속 보존 분석으로 통합했다.** RL’s Razor·TEMPO 등 직접 선행을 대조한 뒤 SimpleVLA-RL 최종본 G.2와 코드의 **병렬 이산 토큰** 경로를 선택했다. 공식 OFT의 L1·π₀.₅ flow·기존 U1 AR과 구별하며 token KL을 실행 명령/궤적 KL로 부르지 않는다. OBJ-01의 지시별 reward/종료·초기 능력·A 적응/B 보존·학습률/KL/behavior replay·분할·비용을 명세했다. [TEMPO-RL](../../01_paper/2026/arXiv/2026_arXiv_TEMPO-Semantic-Action-Decoupled-RL-Post-Training-for-Visio/01_overview.md)의 모듈별 RL 갱신도 직접 선행으로 등록했다. Native 준비/검증 상태는 [전용 재현 문서](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/unified_vla_rl/%EC%9E%AC%ED%98%84%20%EB%B0%A9%EB%B2%95/README.md#langret-p0-preparation)를 따른다. Routing과 보존의 추정 대상은 구별하며 기존 U1 계약은 유지한다.

### vla · GAP-RETENTION — 올바른 replay로도 남는 지속학습 문제가 있는가?

원래 위치: [vla_gaps.md § GAP-RETENTION — 올바른 replay로도 남는 지속학습 문제가 있는가?](../../01_paper/research/vla_gaps.md#gap-retention--올바른-replay로도-남는-지속학습-문제가-있는가)

- **상태:** 방법 주제로는 보류. 알려진 recipe의 적용 경계 확인에 한정한다.

- **기각/자원:** 충분한 ER·normalizer 수정으로 현상이 없어지거나 선행의 task/phase scaling 분석과 차이가 없으면 새 방법 연구를 종료한다. 여러 순서의 반복 학습이 필요해 네 VLA 질문 중 검증 비용이 크다. GPU가 있어도 즉시 재개하지 않는다. E1의 cross-robot 보존이나 초기 RL transfer의 RETIRED 판정을 바꾸지 않는다.

### vla · GAP-MEMORY — 필요한 기억과 실행 능력 부족을 분리한 평가가 남는가?

원래 위치: [vla_gaps.md § GAP-MEMORY — 필요한 기억과 실행 능력 부족을 분리한 평가가 남는가?](../../01_paper/research/vla_gaps.md#gap-memory--필요한-기억과-실행-능력-부족을-분리한-평가가-남는가)

- **상태:** 직접 충돌이 강한 보류. 독립 memory module 또는 새 일반 memory benchmark 제안으로 채택하지 않는다.

- **자원/기존 후보 관계:** 시뮬레이터·checkpoint·타임스탬프·GPU가 필요하며, 현재는 source/interface 비교까지 가능하다. Chunk 최적화로 바뀌면 기존 E2, history 선택으로 바뀌면 C1의 판정을 우회하지 않는다. RP-3의 persistent-memory 계획도 자동 재개하지 않는다.

**2026-10-25 연결:** [GAP-N1](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/PROXY_OBSERVATION_CONTRACT_REVIEW_2026-10-25.md)은 selector와 target의 입력 정보 차이를 데이터 선택 전이의 통제 변수로 사용한다. [N2 source 심사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/PROXY_OBSERVATION_QUALIFICATION_REVIEW_2026-10-25.md)에서 FrameSamp의 과거 index·mask 전달과 perceptual subgoal 제거를 조건부 확인했다. [N3 수정 packet](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/PROXY_OBSERVATION_REPAIR_REVIEW_2026-10-25.md)의 source/합성 계약 17/17 PASS는 실제 feature/model 연결이나 관측 equality의 증거가 아니다. N3-A 완료·전체 N3 PARTIAL, native qualification은 현재 로컬 Docker 자원 대기다. Memory 방법을 재개하지 않으며 단순 기억 유무 성능 차이는 subset 전이 가설의 근거가 아니다. [DATA-TRANSFER](../../01_paper/research/learning_gaps.md#gap-data-transfer-2026)가 질문을 소유하고 연구 채택·수집·학습 HOLD를 유지한다.

### vla · GAP-LATENT — 영상에서 배운 행동 표현의 이득은 어떤 물리 조건까지 전달되는가?

원래 위치: [vla_gaps.md § GAP-LATENT — 영상에서 배운 행동 표현의 이득은 어떤 물리 조건까지 전달되는가?](../../01_paper/research/vla_gaps.md#gap-latent--영상에서-배운-행동-표현의-이득은-어떤-물리-조건까지-전달되는가)

> **상태:** **GAP-L2 검토 완료 — 일반 supervision/alignment/proxy 주장은 NO-GO, 물리 조건 진단은 REVISE / HOLD.**

> E1의 정상 정렬 이후 effect 정보 질문으로 수렴하면 기존 gate로 합친다.

- **재개 조건/자원:** 실제 task·관측 가능한 물리 개입·split·checkpoint/정규화 연결과 선행과 갈리는 예측이 필요하다. 공개 weight 목록은 확인했지만 payload/호환성/runtime은 미검증이며 GPU만으로 해소되지 않는다. 문헌·정적 감사는 완료했고 같은 확인을 반복하지 않는다. Native inference/학습은 로컬 Docker에서만 수행한다.

### vla · VLA 공백 후보의 추가 대조 — 2026-10-23 GAP-V2

원래 위치: [vla_gaps.md § VLA 공백 후보의 추가 대조 — 2026-10-23 GAP-V2](../../01_paper/research/vla_gaps.md#vla-공백-후보의-추가-대조--2026-10-23-gap-v2)

> 기존 GAP-DATA·C1–C6·D1–D3·E1/E2의 판정은 그대로다.

### vla · GAP-DATA — 언어·행동 supervision을 언제 어떻게 보완할 것인가

원래 위치: [vla_gaps.md § GAP-DATA — 언어·행동 supervision을 언제 어떻게 보완할 것인가](../../01_paper/research/vla_gaps.md#gap-data--언어행동-supervision을-언제-어떻게-보완할-것인가)

- 갱신: **2026-10-23**. 상태: **직접 충돌이 강한 보류 질문 / CURATION-HYPOTHESIS**. 현재 새 프로젝트로 채택하지 않는다.

> 이 질문은 C2의 실행 경로 제약이나 E1의 로봇 간 action/effect 정렬을 자동 재개하지 않는다.

> [GAP-CONTACT](../../01_paper/research/manipulation_gaps.md#gap-contact-2026)는 GAP-R2 직접 비교 후 진단 후보 HOLD로 축소했다.

> 후속 심사와 현재 인계는 [TODO](../TODO.md)를 따른다.

### vla · GAP-TERM — 자율 종료 조건에 따른 정책 선택

원래 위치: [vla_gaps.md § GAP-TERM — 자율 종료 조건에 따른 정책 선택](../../01_paper/research/vla_gaps.md#gap-term--자율-종료-조건에-따른-정책-선택)

- **과거 판정과 재사용:** [GAP-TERM1](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_TERMINATION_CONTRACT_REVIEW_2026-10-27.md)의 당시 독립 후보 NO-GO·진단 HOLD와 [GAP-TERM-R1](../TODO.md)의 확증/실행 경로는 보존한다. `On`/`Open`·gripper/controller 경계는 이전 계약을 재사용하되 특정 실패가 입증된 task pair로 승격하지 않는다. C4/C5/C6·E2·AUTH·DATA-TRANSFER의 기존 결과도 유지한다.

- **현재 배치 — 질문 보존·공통 평가 원칙 활용:** [GAP-SELECT-E1](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_EXPLORATION_SELECTION_2026-10-28.md)에서 HANDOFF를 먼저 탐색하기로 했다. TERM의 goal/종료/controller 구별을 사용하되 별도 종료 후 실험까지 HANDOFF의 첫 pilot에 넣지 않는다. 실제 선택 변화·안정성은 자료·실험 필요 미확인으로 남기고 같은 source 감사를 반복하지 않는다. 독립 평가 질문과 기존 실행 gate는 보존한다.

**2026-10-27 AUTH 판정 보존:** [GAP-AUTH](../../01_paper/research/safety_gaps.md#gap-authorization-2026)는 VLA 목표 오선택과 보호 제외의 결합 오류 진단이다. [AUTH4 baseline 심사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_CONTACT_AUTHORIZATION_BASELINE_REVIEW_2026-10-27.md)에서 공식 YOLOE-11m/ByteTrack 후보와 초기 지시 grounding+identity 고정의 강한 단순 대안을 특정했다. Target identity는 고정하면서 모든 geometry를 갱신해야 공정하다. 그 이후 고유 이득 미확보로 **현재 두 과제의 방법 채택 NO-GO·진단 HOLD**다. AUTH3의 API/state conditioning 구분과 미검증 attention proxy 경계는 보존한다. 새 자연 사례·단순 대안 이후 예측 전 반복하지 않는다. 다른 공백의 GAP-S2 결과는 종료 평가 질문에 반영했다. Native/효과 미검증·기존 후보 보류 유지.

**2026-10-24 GAP-S1 선택 판단:** [중간 종합](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_GAP_SELECTION_REVIEW_2026-10-24.md)에서 DATA-TRANSFER·LATENT·WM을 VLA와 직접 연결해 비교했으나 현재 채택 후보는 없다. 정책에 따른 데이터 가치, action supervision, 후보 선택의 모델 오차는 이미 알려진 현상이다. 어느 조건에서 target 재선택·representation 적응·탐색 제한이 필요한지에 대한 경쟁 예측과 작은 비교가 함께 마련되면 재심사한다. 완성된 공개 데이터나 긍정 효과를 pilot 전에 요구하지 않으며, native 실행·외부 피드백은 여전히 미검증이다. 각 질문과 기존 16개 후보의 판정은 유지한다.

> 일관된 task/model/normalizer/evaluator packet 없는 현재 E2-R1은 WAITING_EVIDENCE다.

> 방법 NO-GO/진단 HOLD.

### vla · C1 재탐색 — 추가 관측을 언제 생략할 수 있는가?

원래 위치: [vla_gaps.md § C1 재탐색 — 추가 관측을 언제 생략할 수 있는가?](../../01_paper/research/vla_gaps.md#c1-재탐색--추가-관측을-언제-생략할-수-있는가)

- **2026-10-28 C1-E1 DONE; 평가·실증 질문 유지·구체화.** [지정 3편과 기존 C1 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/C1_OBSERVATION_COST_REVIEW_2026-10-28.md), [source ledger](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/sources/c1_observation_cost_review_2026-10-28.json). 효과·독립 논문 가치·신규성은 미확인이다. [과거 C1](#c1)의 competence 미확인은 관측 전략의 부정 결과가 아니며 rollout·학습 HOLD는 유지한다.

> 단순 규칙으로 충분하면 RL 도입을 중단한다.

- **현재 배치 — 대안 후보 유지:** [GAP-SELECT-E1](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_EXPLORATION_SELECTION_2026-10-28.md)에서 [HANDOFF](../../01_paper/research/mobility_gaps.md#gap-handoff-2026)를 첫 우선 후보로 선정했다. C1의 효과 반증이나 가치 없음 판정이 아니다. 실제 skip 가치·단순 규칙의 충분성은 **실험 필요·미확인**이며 같은 source 감사를 반복하지 않는다. Endpoint-policy 호환성만 보여 주면 HANDOFF에 통합하고 중복 기여로 세지 않는다. 활성 행동은 [TODO](../TODO.md)를 따른다.

### vla · 지시 실행 가능성과 관측에 따른 행동 선택

원래 위치: [vla_gaps.md § 지시 실행 가능성과 관측에 따른 행동 선택](../../01_paper/research/vla_gaps.md#지시-실행-가능성과-관측에-따른-행동-선택)

> 다만 기본 완료 능력과 개별 성공 보존이 모든 조건에서 확보되지 않았고, 독립적인 논문 기여의 근거가 부족해 **현재 설계의 추가 투자를 중단했다.**

> 이 구분을 충족하는 새 질문과 강한 단순 대조가 있어야 재검토한다.

### vla · 기존 후보와 함께 심사한 VLA + RL 질문

원래 위치: [vla_gaps.md § 기존 후보와 함께 심사한 VLA + RL 질문](../../01_paper/research/vla_gaps.md#기존-후보와-함께-심사한-vla--rl-질문)

11월 5일에는 기존 후보를 VLA·RL 문헌과 함께 검토했다. 11월 17일에는 VRL을 종료하고 시각 피드백을 신뢰성 조사의 출발점으로 삼았다. [당시 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/INTEGRATED_GAP_REVIEW_2026-11-05.md) · [현재 연구 주제](./README.md)

> **시각 피드백의 독립 방법 개발은 보류했다.**

### vla · 단일 VLA의 RL 이득과 대안 설명 — 2026-11-08

원래 위치: [vla_gaps.md § 단일 VLA의 RL 이득과 대안 설명 — 2026-11-08](../../01_paper/research/vla_gaps.md#단일-vla의-rl-이득과-대안-설명--2026-11-08)

> 기존 후보 판정과 사용자 정독 상태는 유지한다.

### vla · 새 직접 선행의 학습 대상과 배포 구조

원래 위치: [vla_gaps.md § 새 직접 선행의 학습 대상과 배포 구조](../../01_paper/research/vla_gaps.md#새-직접-선행의-학습-대상과-배포-구조)

> 이 등록 당시에는 연구 계약·순위를 바꾸지 않았다.

> 현행 유지·폐기는 [주제 index](./README.md)를 따른다.

### vla · 같은 목표의 환경별 RL 적응을 단일 정책에 통합할 수 있는가 — 2026-11-17

원래 위치: [vla_gaps.md § 같은 목표의 환경별 RL 적응을 단일 정책에 통합할 수 있는가 — 2026-11-17](../../01_paper/research/vla_gaps.md#같은-목표의-환경별-rl-적응을-단일-정책에-통합할-수-있는가--2026-11-17)

> **CURATION-HYPOTHESIS / R1 이력, R2 현재 선택에서 제외.**

> R2 재검색에서는 방법 기여가 더 구체적인 [접촉 관계 기반 탐색 분포](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/NEW_FIELD_SCOUT_2026-11-17.md#relation-exploration)를 다음 검토 대상으로 선택했다.

### vla · 물체 자세·3D 추정을 단일 VLA의 행동에 연결하는 조건 — 2026-11-17

원래 위치: [vla_gaps.md § 물체 자세·3D 추정을 단일 VLA의 행동에 연결하는 조건 — 2026-11-17](../../01_paper/research/vla_gaps.md#물체-자세3d-추정을-단일-vla의-행동에-연결하는-조건--2026-11-17)

**2026-11-18 2번 후보 N1:** [TASK-GEOMETRY](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/task_geometry_estimation/%EB%82%B4%EC%9A%A9/README.md#n1-question)는 정책에 중요한 추정 오차를 학습한다는 기존 원리를 새 기여에서 제외했다. 동일 VLA 입력의 통제된 오류 개입을 먼저 검토하며 frozen 진단·geometry adapter 학습·정책 공동 갱신을 구분한다. 실제 효과나 사용자 정독 상태는 승격하지 않았다.

### safety · GAP-SYSID — 파라미터를 더 맞출 것인가, 모델의 상태·구조를 바꿀 것인가?

원래 위치: [safety_gaps.md § GAP-SYSID — 파라미터를 더 맞출 것인가, 모델의 상태·구조를 바꿀 것인가?](../../01_paper/research/safety_gaps.md#gap-sysid--파라미터를-더-맞출-것인가-모델의-상태구조를-바꿀-것인가)

- **현재 판단·재검토:** **REVISE / 진단 후보 HOLD**. [GAP-W2 직접 비교와 계약 초안](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/GAP_W2_COMPARATIVE_REVIEW_2026-10-23.md)에 본문 3편과 SPI-Active의 고정 source/config를 기록했다. 공개 경로는 Isaac Gym/CUDA·controller checkpoint를 요구하고 replay/sim2real release가 일부 미완료다. 같은 관측·probe 예산에서 두 model family를 구분할 구체적 물리 사례가 필요하다. 간단한 lag/history 보정으로 설명되면 독립 method를 중단한다. 작은 반례도 새 Docker 실험에 해당하며 이번에는 실행하지 않았다. Native VLA 현상·자산은 미확보이고 일반 model-validation/dual-control 계보의 신규성 감사도 남는다.

### safety · GAP-WM — VLA 후보 수·분포가 바뀐 뒤에도 world-model 선택을 믿을 수 있는가?

원래 위치: [safety_gaps.md § GAP-WM — VLA 후보 수·분포가 바뀐 뒤에도 world-model 선택을 믿을 수 있는가?](../../01_paper/research/safety_gaps.md#gap-wm--vla-후보-수분포가-바뀐-뒤에도-world-model-선택을-믿을-수-있는가)

> `CURATION-HYPOTHESIS`; **일반 방법 NO-GO / 조건부 진단 REVISE·HOLD**.

> Planner 계보와 frozen VLA의 interface 호환성이 확인되기 전 CEM/gradient를 즉시 구현하지 않는다.

- **재개 조건:** 동일 상태의 후보–모델 점수–독립 실제 결과 packet과 단순 대안 이후 남는 예측이 필요하다. 공개 code 3개 revision을 정적으로 확인했으나 이 packet과 native 실행은 미확보다. Final dWorldEval 본문, robust MPC·선택 후 calibration 계보의 추가 감사도 방법 채택 전에 필요하다. GPU 확보나 같은 metadata 재검색만으로 재개하지 않는다. C4/C6·E2의 기존 판단은 유지한다.

### safety · 2026-10-23 외부 문헌으로 좁힌 범위

원래 위치: [safety_gaps.md § 2026-10-23 외부 문헌으로 좁힌 범위](../../01_paper/research/safety_gaps.md#2026-10-23-외부-문헌으로-좁힌-범위)

> 신규 registry 등록은 없고 C4/C6의 판단도 유지한다.

### safety · GAP-AUTH — 정책의 목표 추정 오류가 보호 대상 설정으로 전파되는가?

원래 위치: [safety_gaps.md § GAP-AUTH — 정책의 목표 추정 오류가 보호 대상 설정으로 전파되는가?](../../01_paper/research/safety_gaps.md#gap-auth--정책의-목표-추정-오류가-보호-대상-설정으로-전파되는가)

- **2026-10-27 GAP-AUTH4:** [로컬 지각·baseline 심사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_CONTACT_AUTHORIZATION_BASELINE_REVIEW_2026-10-27.md), [source/비교/재개 gate](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/sources/vla_contact_authorization_baseline_review_2026-10-27.json). 공식 YOLOE 20파일·AEGIS 2파일 지정 구간과 checkpoint metadata로 공통 지각 후보를 좁혔다. 초기 지시 grounding+identity 고정+최신 geometry 이후 고유 이득 미확보로 **현재 방법 채택 NO-GO·진단 HOLD**. Packet PARTIAL·native/효과 미검증이며 실험적 반증이 아니다. `CURATION-HYPOTHESIS`와 기존 후보 보류 유지.

- **확인한 연결과 미완료:** 공식 π0.5-LIBERO JAX bundle/quantile norm을 로컬 비교 기준으로 특정했으며 저자 실행 weights와의 동일성은 미확인이다. 선택 config는 state 값을 policy conditioning에 쓰지 않는다. Attention은 camera-only/full-key 정규화를 구분하고 output transform 뒤 별도 export가 필요하다. Contact는 기존 physics forward 직후 기록하도록 명세했으며 step 뒤 정보를 새 state로 잘못 표기하지 않는다. 이들은 정적 확인/계약이지 구현·동일성 검사 결과가 아니다.

> YOLOE/ByteTrack 자산과 기본 interface는 특정했지만 실제 scene 검출·ID 유지·camera/depth 정합·δ·solver/geometry calibration·native reset/equivalence는 미확정/미검증이다.

- **재개 gate:** [TODO](../TODO.md)의 GAP-AUTH-R1은 자연 instance/RGB-D/time/action/contact packet과 validated readout, R-init/I-init/threshold/단순 재평가 이후의 예측이 새로 확보될 때만 심사한다. 현재 비실험 확장은 종료하며 같은 source 감사나 GPU 확보만으로 재개하지 않는다. 별도 [종료 평가 질문](../../01_paper/research/vla_gaps.md#gap-termination-2026)도 [TERM1 심사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_TERMINATION_CONTRACT_REVIEW_2026-10-27.md)에서 현재 독립 후보 NO-GO·진단 HOLD로 정했으며 AUTH 재개와 구분한다.

> 넓은 방법 NO-GO/진단 HOLD.

> Complete ledger 확보 전 HOLD.

> 현재 독립 신규 방법 NO-GO.

### safety · VLA의 시뮬레이션 RL 업데이트와 접촉·동역학 일반화

원래 위치: [safety_gaps.md § VLA의 시뮬레이션 RL 업데이트와 접촉·동역학 일반화](../../01_paper/research/safety_gaps.md#vla의-시뮬레이션-rl-업데이트와-접촉동역학-일반화)

**11/09 후속:** Robotics 중심 요청에 따라 행동 학습으로 좁힌 [접촉 적응 분기](../../01_paper/research/manipulation_gaps.md#gap-contact-rl-2026)를 먼저 검토한다. 아래 broad physics 진단은 예비 질문으로 보존한다.

- **가치와 부담:** 접촉이 중요한 manipulation의 RL 후학습 신뢰성이라는 행동상의 중요성은 크다. 그러나 강한 선행 실증 연구가 있고 물리 타당성·여러 checkpoint 학습·실물 확인 부담이 높아 이번 두 후보 중 두 번째다. 현재 환경/adapter 확인이나 실험은 수행하지 않았다. 작은 진단 자체를 막지는 않되, 대규모 benchmark·새 강건 RL 방법의 개발은 현상 확인 후 결정한다.

### safety · 시각 실패 정보가 실제 복구 결정을 바꾸는가?

원래 위치: [safety_gaps.md § 시각 실패 정보가 실제 복구 결정을 바꾸는가?](../../01_paper/research/safety_gaps.md#시각-실패-정보가-실제-복구-결정을-바꾸는가)

> 이전 후보 중 7개는 [폐기](RESULTS.md)했고 아래 과거 문헌 질문을 자동 실행 계획으로 해석하지 않는다.

### learning · GAP-DATA-TRANSFER — 좋은 학습 데이터의 선택 기준은 모델과 작업이 바뀌어도 유지되는가?

원래 위치: [learning_gaps.md § GAP-DATA-TRANSFER — 좋은 학습 데이터의 선택 기준은 모델과 작업이 바뀌어도 유지되는가?](../../01_paper/research/learning_gaps.md#gap-data-transfer--좋은-학습-데이터의-선택-기준은-모델과-작업이-바뀌어도-유지되는가)

- **현재 판단·재검토:** **일반 전이 주장 NO-GO / 조건 예측 후보 HOLD**. 직접 비교 5편과 scaling 배경 1편, DataMIL/CUPID/smoothness source를 대조했다. 새로운 조건 예측과 ID·split·target evaluator 구성이 구체화되면 작은 pilot을 검토할 수 있으나 현재 실행 manifest는 없다. GPU 확보만으로 시작하지 않는다. 사용자 읽기 상태와 기존 E1/C2 판정은 유지한다.

> N2는 현재 자산 설계를 REVISE/HOLD로 두고 수정 packet을 요구했다.

**GAP-N3 현재 적용:** [수정 packet과 검사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/PROXY_OBSERVATION_REPAIR_REVIEW_2026-10-25.md)에서 goal/planner/evaluator·metadata patch와 identity/time/input/mask helper를 만들었다. Docker 계약 17/17과 임시 원본 patch 적용/hash 대조는 통과했다. 실제 HDF5/모델 adapter 연결·관측 equality·native 효과는 미검증이며, 보조 접근 구간 event를 검증된 “첫 선택률”로 취급하지 않는다. **N3-A DONE, 전체 N3 PARTIAL; 일반 방법 NO-GO·연구 채택/수집/학습 HOLD**다. N3-B는 적합한 로컬 Docker의 작은 native fixture qualification 대기이며 현재 GPU allocation은 실패했다. Source/mock PASS로 신규성·실험-supported gap을 주장하지 않는다.

> **진단 REVISE/HOLD, N3 gate NOT_MET 유지**.

> 같은 문헌의 반복 조사 대신 새 증거 또는 N3-B qualification 이후 미결 분석/실행 명세를 채운다.

### learning · GAP-CAUSAL — 편향된 offline data에서 무엇을 알 수 있고, 어떤 추가 정보가 필요한가?

원래 위치: [learning_gaps.md § GAP-CAUSAL — 편향된 offline data에서 무엇을 알 수 있고, 어떤 추가 정보가 필요한가?](../../01_paper/research/learning_gaps.md#gap-causal--편향된-offline-data에서-무엇을-알-수-있고-어떤-추가-정보가-필요한가)

> `CURATION-HYPOTHESIS` 유지; 현재 공개 자료를 쓰는 설계는 문헌 진단으로 종료한다.

- **판정·재심사:** **일반 방법/단순 recipe 비교 NO-GO; 현재 공개 자료 설계 종료·문헌 진단 보존**. 행동 전 정보·원본 join·수집 비용·평가가 연결된 새 자료 또는 정당화된 식별 설계와 단순 대안 이후의 조건 예측이 확보될 때 재심사한다. 이는 causal learning 분야 전체의 NO-GO가 아니다. 같은 metadata 반복·GPU 확보만으로 CF3/학습을 시작하지 않으며 초기 RL 전이·C2·E1/E2 판정도 유지한다.

### learning · 2026 공식 보완: 데이터 구성과 배포 경험의 개입 위치

원래 위치: [learning_gaps.md § 2026 공식 보완: 데이터 구성과 배포 경험의 개입 위치](../../01_paper/research/learning_gaps.md#2026-공식-보완-데이터-구성과-배포-경험의-개입-위치)

> 기존 RL 전이 후보의 판단을 자동 재개하지 않는다.

> 일반 robustness/암기 benchmark는 이번에 채택하지 않았다.

> DATA-TRANSFER/C6는 재개하지 않으며 [종료 평가 질문](../../01_paper/research/vla_gaps.md#gap-termination-2026)은 별도 비교 계약이다.

> 초기 전이 연구는 RETIRED이며 새 승인·qualification 없이 재개하지 않는다.

> 현재 label·coverage와 runtime 미충족으로 NO-GO다.

> ECT의 직접 충돌 때문에 보류하며, 기존 C2/E1 또는 RL 전이 연구를 재개하는 근거로 사용하지 않는다.

### learning · 기반 원전으로 최신 VLA RL의 기여를 구분하기

원래 위치: [learning_gaps.md § 기반 원전으로 최신 VLA RL의 기여를 구분하기](../../01_paper/research/learning_gaps.md#기반-원전으로-최신-vla-rl의-기여를-구분하기)

> 이 등록은 기존 전이 NO-GO/HOLD를 해제하지 않는다.

### learning · 작업 중 변하는 접촉 관계와 VLA의 RL 탐색 — 2026-11-17

원래 위치: [learning_gaps.md § 작업 중 변하는 접촉 관계와 VLA의 RL 탐색 — 2026-11-17](../../01_paper/research/learning_gaps.md#작업-중-변하는-접촉-관계와-vla의-rl-탐색--2026-11-17)

> **CURATION-HYPOTHESIS / N1 선행·N2 입출력 계약 완료.**

> 큰 손–물체 graph를 축소하고, 공개 `lift_pot`·`handover_block`·`pick_dual_bottles`의 평가 범위를 구분했다.

> 설계 REVISE 후 탐색 계속이다.

> N2에서 π₀.₅ state token/quantile inverse·no-grad sampler, RoboTwin RL 경로의 정지 잡음/궤적 축약을 대조해 actor와 controller 효과를 분리하도록 명세했다.

> P0-PREP에서 portable loader/actor·FK/contact logger·launcher를 작성하고 정적 검사했다.

> 현재 launcher는 daemon 연결 실패(exit3)이며 Docker 검사·native 효과·실행·reading status는 승격하지 않았다.

> 다음은 호환 로컬 NVIDIA의 bounded P0다.

### control · GAP-HRI — 협업에서 질문·설명·행동 개입의 가치는 상대에 따라 어떻게 달라지는가?

원래 위치: [control_gaps.md § GAP-HRI — 협업에서 질문·설명·행동 개입의 가치는 상대에 따라 어떻게 달라지는가?](../../01_paper/research/control_gaps.md#gap-hri--협업에서-질문설명행동-개입의-가치는-상대에-따라-어떻게-달라지는가)

- 갱신: 2026-10-23 GAP-H1. `CURATION-HYPOTHESIS`; **일반 방법 NO-GO / 조건부 진단 REVISE·HOLD**. [14편·지정 본문 7편·공개 interface 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/HRI_HELP_RELIABILITY_REVIEW_2026-10-23.md). HRI 전체가 해결됐다는 판정이 아니다.

- **재개 조건·자원:** Question–reply–native outcome과 시점이 연결된 packet, 자연스러운 response 조건의 중요성, 단순 대안 이후의 전이 가능한 예측이 필요하다. 공개 source 정적 검토는 실행 준비도 보장이 아니다. GPU 확보만으로 실제 인간 workload·신뢰를 검증할 수 없고 cloud API로 local Docker 조건을 우회하지 않는다. D3/E2·C4/C6를 자동 재개하지 않는다.

### control · GAP-PLAN — 반응하는 상대가 있는 환경에서 안전 보장은 언제 유지되는가?

원래 위치: [control_gaps.md § GAP-PLAN — 반응하는 상대가 있는 환경에서 안전 보장은 언제 유지되는가?](../../01_paper/research/control_gaps.md#gap-plan--반응하는-상대가-있는-환경에서-안전-보장은-언제-유지되는가)

- 갱신: 2026-10-24 GAP-P4. 일반 연구 가설은 `CURATION-HYPOTHESIS`; **일반 adaptive safety/replanning 방법 NO-GO / 현재 상태 진단 HOLD / native VLA HOLD**. [P1 문헌](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/REACTIVE_NAVIGATION_SAFETY_REVIEW_2026-10-23.md), [P2 정적 심사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/REACTIVE_NAVIGATION_EXECUTION_REVIEW_2026-10-23.md), [P3 계약 검사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/experiments/reactive_nav_contract/README.md#results), [P4 bounded pilot](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/experiments/reactive_nav_pilot/RESULTS.md). 좁은 synthetic 반례/부정 근거가 생겼으나 일반 가설을 `EXPERIMENT-SUPPORTED`로 승격하지 않는다.

> 다른 조건에서의 존재를 가정해 계속 sweep하지 않는다.

> Robust MPC·CERT/CoCo 계열 확대는 작은 진단 뒤에 심사한다.

- **실행 근거:** 새 상태 adapter의 로컬 ARM64 Docker 계약 13/13·3개 scene/150 tick 통과. 3,000 prediction ID·2,760 성숙 record를 저장 trace에서 독립 재결합했다. Duplicate-tick hysteresis 허점을 수정했다. 이는 GenSafeNav 재현이나 조건부 위험의 연구 증거가 아니다. M0/M3 반경은 수작업 fixture이고 smoke는 한 reactive/delay/event 설정이다.

- **다음/재개:** 현재 설계의 추가 rollout·학습은 종료/HOLD. Geometry/진행·단순 대안과 갈리는 독립적 조건 예측을 새 protocol로 심사하기 전 재개하지 않는다. 저장 결과는 [Docker 재분석](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/experiments/reactive_nav_pilot/README.md) 가능하다. Native VLA는 별도 연결 packet 확보 전 HOLD. 후속 DE1/DE2와 [GAP-S1 선택 심사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_GAP_SELECTION_REVIEW_2026-10-24.md)는 완료했다. 현재 인계는 [TODO](../TODO.md)를 따르며 P2 full research 설계의 자동 실행을 뜻하지 않는다.

### manipulation · GAP-DEFORM — 물성·고정 조건의 모호성이 언제 추가 탐색을 필요로 하는가?

원래 위치: [manipulation_gaps.md § GAP-DEFORM — 물성·고정 조건의 모호성이 언제 추가 탐색을 필요로 하는가?](../../01_paper/research/manipulation_gaps.md#gap-deform--물성고정-조건의-모호성이-언제-추가-탐색을-필요로-하는가)

- 갱신: **2026-10-24, GAP-DE2 DONE**. **현재 공개 자산 기반 설계 종료·문헌 진단 HOLD / 일반 방법 NO-GO / native VLA HOLD**. [DE1 문헌 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/DEFORMABLE_IDENTIFICATION_REVIEW_2026-10-24.md) 뒤 [DE2 자료 충분성 심사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/DEFORMABLE_ASSET_SUFFICIENCY_REVIEW_2026-10-24.md)를 완료했다. 직접 충돌 판단은 지정 본문에 근거하며 조건 예측은 여전히 `CURATION-HYPOTHESIS`다. 실험으로 가설을 반박하거나 읽기 status를 승격한 것은 아니다.

- **종료·재개:** 독립 material/anchor 조건과 행동 전 관측·실제 command/시간/시도 비용·goal evaluator가 함께 있는 비교 구성은 미확보다. [재사용/새 수집 범위](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/DEFORMABLE_ASSET_SUFFICIENCY_REVIEW_2026-10-24.md#6-무엇을-재사용하고-무엇을-새로-만들어야-하는가)를 남기고 현재 설계를 종료했다. 새 source 또는 구체 수집 계획과 단순 대안 이후 차별적 예측이 있을 때 재심사한다. 효과를 미리 입증할 필요는 없지만 GPU·같은 metadata 재조회로 DE3/학습을 자동 시작하지 않는다. [GAP-S1 중간 종합](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_GAP_SELECTION_REVIEW_2026-10-24.md)은 현재 채택 후보 없음으로 완료했다. 현재 인계는 [TODO](../TODO.md)의 GAP-N1 WAITING_EVIDENCE다.

### manipulation · GAP-CONTACT — 접촉 센서가 필요한 조건과 제어 개선으로 충분한 조건

원래 위치: [manipulation_gaps.md § GAP-CONTACT — 접촉 센서가 필요한 조건과 제어 개선으로 충분한 조건](../../01_paper/research/manipulation_gaps.md#gap-contact--접촉-센서가-필요한-조건과-제어-개선으로-충분한-조건)

- 갱신: **2026-10-23 GAP-R2**. 상태: **REVISE / 진단 후보 HOLD / CURATION-HYPOTHESIS**. [직접 비교 완료 기록](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/CONTACT_INTERFACE_REVIEW_2026-10-23.md). 문헌 작업 완료이며 새 방법 채택이나 기존 후보 재개가 아니다.

**GAP-R2 판단:** 8편의 지정 본문/부록과 공개 interface를 대조했다. 기존 연구와 다른 예측을 확보하지 못해 새 방법 착수는 보류한다. 문헌상 task 후보인 doorknob variation도 모든 조건에 통하는 보수적 행동을 배제하지 않으면 센서의 필요성을 증명하지 못한다는 것이 **이번 연구자 해석**이다. [검토의 task 계약·기각 조건](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/CONTACT_INTERFACE_REVIEW_2026-10-23.md#6-task-하나를-골라도-곧바로-센서-필요성을-증명할-수는-없다). 충분한 history/proprio·고전 feedback과 달리 미관측 task/기계 조건에서 개입 선택을 예측할 근거가 생길 때만 재검토한다. Hardware·동기화·calibration·공정한 실행 자산도 필요해 GPU만으로 재개하지 않는다. 후속 심사와 현재 인계는 [TODO](../TODO.md)를 따른다.

### manipulation · 접촉 조작에서 VLA RL과 가변 임피던스 제어

원래 위치: [manipulation_gaps.md § 접촉 조작에서 VLA RL과 가변 임피던스 제어](../../01_paper/research/manipulation_gaps.md#접촉-조작에서-vla-rl과-가변-임피던스-제어)

**2026-11-09 / GAP-CONTACT-RL-N2 내부 비실험 설계 완료 / 좁은 탐색 유지 / CURATION-HYPOTHESIS.** [선행 비교·과제·계약](#plug-match)에 상세 내용을 통합했다. N1의 TacCoRL·CompVLA·TORL·ForceRFT·FORGE·ContactBench·Facet-0·CG-RL 지정 본문 대조에 CompliantVLA-adaptor 방법과 RLinf/ContactBench/Newton 선택 source 확인을 더했다. 이력 기반 VLA RL·동작/강성 공동 학습·정책/controller 효과 분리 자체의 신규성은 주장하지 않는다. 원장의 [contact_n1·contact_n2](../../01_paper/work/sources/vla_rl_additional_gaps_2026-11-09.json)에 확인 구간과 계약을 기록했다.

> 단일 학습 actor를 우선하며 고정 servo는 허용한다.

**N2 구체화·반론:** π₀ Flow-SDE/PPO에서 동작만 RL과 동작/관절 강성 배율 공동 RL을 동일 상호작용 비용으로 비교하고, 이득이 있으면 force-rule·7D scoring 대안을 확인한다. Task는 charger block1 삽입/손 떼기의 부분 과제이며 공식 benchmark 전체 성공률이 아니다. 강한 스프링에서 실패하는 원인이 grasp slip·접촉 방식일 수도 있다. Scripted 상단 누르기·정답 object pose/depth를 actor에 넣지 않으며 fingertip force는 모든 actor에 같은 방식으로 준다. [32D state/8D action·gain 동기화](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/contact_adaptation/%EC%9E%AC%ED%98%84%20%EB%B0%A9%EB%B2%95/README.md#n2-interface)를 정적으로 추적했지만 runtime 연결은 미구현이다. 기존 GAP-CONTACT 센서 필요성 진단 HOLD는 유지한다.

**P0-PREP 완료·다음 P0-A:** 현재 Mac ARM64 local Docker의 NVIDIA allocation 실패를 확인하고 physics recipe·bounded sensor/gain probe·launcher를 작성했다. Docker stdlib16검사는 통과했지만 native physics/RGB/gain·정책 효과는 미검증이다. [호환 local NVIDIA 재개 경로](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/contact_adaptation/%EC%9E%AC%ED%98%84%20%EB%B0%A9%EB%B2%95/README.md#resume)를 사용하며 전체 RL 환경·SFT/normalizer는 별도다. 내부 설계·준비 완료를 독립 기여 확인으로 확대하지 않는다. 현행 행동은 [TODO](../TODO.md)를 따른다.

> 이번 일반 방법은 **미채택**이며 E1 좌표/effect 정렬, D2 grasp–transport 질문으로 바뀌면 기존 gate를 따른다.

> 공개 native task·executor가 없는 현재 D2는 HOLD다.

### manipulation · Controller gain과 정책 학습의 기여 분리

원래 위치: [manipulation_gaps.md § Controller gain과 정책 학습의 기여 분리](../../01_paper/research/manipulation_gaps.md#controller-gain과-정책-학습의-기여-분리)

> 기존 physics P0 상한·재개 조건을 유지한다.

### mobility · GAP-THERMAL — 순간적으로 가능한 행동을 장시간 반복할 수 있는가?

원래 위치: [mobility_gaps.md § GAP-THERMAL — 순간적으로 가능한 행동을 장시간 반복할 수 있는가?](../../01_paper/research/mobility_gaps.md#gap-thermal--순간적으로-가능한-행동을-장시간-반복할-수-있는가)

> 현재는 hardware/데이터 확보 전 문헌 보존 대상으로 둔다.

> GPU만으로 재개 가능한 주제가 아니다.

### mobility · 접촉을 유지하는 이동 조작의 단일 VLA 강화학습

원래 위치: [mobility_gaps.md § 접촉을 유지하는 이동 조작의 단일 VLA 강화학습](../../01_paper/research/mobility_gaps.md#접촉을-유지하는-이동-조작의-단일-vla-강화학습)

> 공개 mobile checkpoint/환경/실물 플랫폼은 아직 고정하지 않았으며, 석사 범위의 검증 부담이 커 우선 실행 후보로 올리지 않는다.

### perception · GAP-GEOMETRY — 지도 안에서 안전한 경로가 실제 공간에서도 안전하려면 무엇이 필요한가?

원래 위치: [perception_gaps.md § GAP-GEOMETRY — 지도 안에서 안전한 경로가 실제 공간에서도 안전하려면 무엇이 필요한가?](../../01_paper/research/perception_gaps.md#gap-geometry--지도-안에서-안전한-경로가-실제-공간에서도-안전하려면-무엇이-필요한가)

> C1의 learned observation selector나 D2의 attached-object planning을 자동 재개하는 연구가 아니다.

- **현재 판단·재검토:** **REVISE / 진단 후보 HOLD**. [GAP-W2 결과·비교 계약 초안](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/GAP_W2_COMPARATIVE_REVIEW_2026-10-23.md)에 지정 본문 5편과 공개 interface를 대조했다. 누락과 위치 오차를 분리한 scene–sensor–GT 구성 및 unknown/margin 기준으로 설명되지 않는 구체적 예측이 생기면 재검토한다. 같은 문헌 검색 반복·새 planner 구현은 현재 다음 행동이 아니다. 새로운 가설은 `CURATION-HYPOTHESIS`, 실제 안전 효과는 미검증이다.

### perception · 미지의 손목 카메라 장착 변화와 행동 기반 적응 — 2026-11-17

원래 위치: [perception_gaps.md § 미지의 손목 카메라 장착 변화와 행동 기반 적응 — 2026-11-17](../../01_paper/research/perception_gaps.md#미지의-손목-카메라-장착-변화와-행동-기반-적응--2026-11-17)

> **CURATION-HYPOTHESIS / R1 이력, R2 현재 선택에서 제외.**

> RP-3는 RETIRED이며 history·정보 비용·cause attribution을 다시 갖춰야 한다.

### perception · 물체 pose 모호성과 작업에 필요한 geometry — 2026-11-17

원래 위치: [perception_gaps.md § 물체 pose 모호성과 작업에 필요한 geometry — 2026-11-17](../../01_paper/research/perception_gaps.md#물체-pose-모호성과-작업에-필요한-geometry--2026-11-17)

> N2는 실제 VLA의 4-step 후보, pose 집합과 성공 label, 배치/방향 evaluator를 명세했다.

> [N2 결과](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/pose_active_perception/%EB%82%B4%EC%9A%A9/README.md#n2-result)와 [P0 코드 준비](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/pose_active_perception/%EB%82%B4%EC%9A%A9/README.md#p0-preparation-result)를 마쳤다.

> 현재 local daemon 연결 실패로 native 검증 대기이며, 작성한 evaluator fixture를 실제 pose ambiguity·정책 성공의 증거로 세지 않는다.

> [내용·판정](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/task_geometry_estimation/%EB%82%B4%EC%9A%A9/README.md#n1-result)은 REVISE 후 작은 진단 CONTINUE다.

> [P0 코드·재개 명령](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/task_geometry_estimation/%EC%9E%AC%ED%98%84%20%EB%B0%A9%EB%B2%95/README.md#resume)까지 작성했다.

> Depth 입력 개입은 구현 준비, 기본 조작 능력·native 효과는 미확보다.

> 새 launcher는 daemon 실패로 중단됐으며 실험 결과는 없다.

> 1번보다 어렵다는 판단은 유보하며 C/D/E의 기존 gate·읽기 상태는 유지한다.

### vla_action_space · 여러 연구에서 반복된 한계와 후속 방향

원래 위치: [vla_action_space_gaps.md § 여러 연구에서 반복된 한계와 후속 방향](../../01_paper/research/vla_action_space_gaps.md#여러-연구에서-반복된-한계와-후속-방향)

> 이 비교에서 도출한 [양팔 압축의 관계 보존 후보](./t02/01_contents/README.md)는 진입 기준을 재검토해 소규모 수치 오차 탐색을 진행한다.

> 결과·한계·이전 판정은 해당 문서에 둔다.

### synthesis · 02_learning.md 2026-10-25 top-tier 보완 — 읽기 전 비교 연결

원래 위치: [02_learning.md § 2026-10-25 top-tier 보완 — 읽기 전 비교 연결](../../01_paper/synthesis/02_learning.md#2026-10-25-top-tier-보완--읽기-전-비교-연결)

> GAP-CF·GAP-N의 기존 HOLD와 정보/비용 비교 요건은 유지한다.

### synthesis · 03_manipulation.md Registry 연결 갱신 — 2026-10-25

원래 위치: [03_manipulation.md § Registry 연결 갱신 — 2026-10-25](../../01_paper/synthesis/03_manipulation.md#registry-연결-갱신--2026-10-25)

> 정보 이득이나 예측 오차 감소를 task 성공 개선으로 대체하지 않으며 GAP-DE의 기존 HOLD를 유지한다.

### synthesis · 04_vla.md Registry 연결 갱신 — 2026-10-25

원래 위치: [04_vla.md § Registry 연결 갱신 — 2026-10-25](../../01_paper/synthesis/04_vla.md#registry-연결-갱신--2026-10-25)

> RoboMME를 등록했어도 현재 N3 native 관측 일치는 미검증이며 기존 후보 HOLD는 유지한다.

### synthesis · 04_vla.md 2026-10-25 top-tier 보완 — 읽기 전 비교 연결

원래 위치: [04_vla.md § 2026-10-25 top-tier 보완 — 읽기 전 비교 연결](../../01_paper/synthesis/04_vla.md#2026-10-25-top-tier-보완--읽기-전-비교-연결)

> 이들은 새 방법의 직접 선행이며 기존 memory/latent-action HOLD를 자동 해제하는 근거가 아니다.

### synthesis · 05_safety.md 2026-10-25 top-tier 보완 — 읽기 전 비교 연결

원래 위치: [05_safety.md § 2026-10-25 top-tier 보완 — 읽기 전 비교 연결](../../01_paper/synthesis/05_safety.md#2026-10-25-top-tier-보완--읽기-전-비교-연결)

> GAP-WM·SYSID의 기존 직접 충돌 및 HOLD는 유지한다.

### synthesis · 04_vla.md Ψ₀의 학습·제어 경계 — 2026-11-16

원래 위치: [04_vla.md § Ψ₀의 학습·제어 경계 — 2026-11-16](../../01_paper/synthesis/04_vla.md#ψ₀의-학습제어-경계--2026-11-16)

> 기존 UNIFIED/LANGRET 질문의 통제변수를 보강하며 후보 gate·실행 우선순위는 변경하지 않는다.
