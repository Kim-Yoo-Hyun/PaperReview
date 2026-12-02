# 종료·보류 결과

과거 후보의 판정과 다시 쓸 수 있는 결과를 모았다. 현재 진행 순서는 [다음 작업](../../TODO.md), 최신 결과와 재현 경로는 [연구 주제](./README.md)에서 확인한다. 종료·보류 판정은 연구 투자 판단이며, 실험하지 않은 효과는 미검증이다. 새 근거나 명시적인 설계 재검토로 판정을 바꾸면 이유·시점과 이전 결과를 함께 남긴다.

<a id="bimanual-compression-gate"></a>

## 양팔 VLA 압축에서 관계 보존

**2026-12-02 최초 판정은 보류였으며, 이후 사용자 요청으로 탐색을 재개했다.** `lift_pot`의 동일 30개 시드에서 공개 SFT 1/30, 공개 RL 완료 모델 18/30으로 당시 기준 24/30에 미달했다. 저장한 명령의 물리 재생 결과는 60/60개 일치했다. 이 기록은 그대로 보존한다. 이후 80%를 탐색의 필수 조건으로 삼은 판단을 수정해, 미사용 20개 시드의 BF16·text RTN8·text RTN4 비교를 새 프로토콜로 시작했다. 관계 항의 효용과 실제 비용 이득은 별도 검증 대상이다. [현재 설계·결과](./bimanual_compression/내용/README.md#exploration-v2) · [Docker·검산 자료](./bimanual_compression/재현%20방법/README.md)

보류 기간에는 RLinf–`lift_pot`의 공식 설정과 SimpleVLA-RL–`lift_pot`의 공개 입력도 재심사했다. 저자 RL 보고값 70.31%, 64.1%를 확인했고 그 단계의 추가 정책 시행은 0회였다. 현재는 이 보고값만으로 탐색을 배제하지 않는다. [이전 재심사 범위와 한계](./bimanual_compression/내용/README.md#execution-review)

<a id="drawer-diagnostic"></a>

## 서랍의 관측·물리 상태 진단

**2026-12-02 현 설계 추가 투자 중단.** 관측과 물리적 실행 가능성을 구분하는 진단 근거는 확보했지만, 현재 형태로 독립적인 석사 논문 주제로 계속 투자할 기여 근거는 부족하다. 기본 완료 능력과 개별 성공 보존도 모든 조건에서 확보되지 않았다. 최신 직접 선행 대비 차별성 검토와 외부 비판은 이번 마감에서 새로 수행하지 않았으므로, 관련 문제 전체의 학술적 가치가 없다는 판정은 아니다. [최종 주장·측정값·한계](./instruction_revision/내용/README.md#drawer-conclusion) · [보존 자료와 복원](./instruction_revision/재현%20방법/README.md)

재개에는 주장에 맞는 새 근거가 필요하다. 성능 방법은 기본 능력을 확인한 독립 평가와 강한 단순 대조, 비용 주장은 실제 관측·동작·추론 예산, 기억 주장은 이후 물리 상태와 이력을 분리한 설계를 요구한다. 같은 장면의 교환 시점 추가 탐색만으로 재개하지 않는다. 새 학습 방법·실물·독립 체크포인트·학습 분포 밖 일반화와 독립 논문 기여는 미검증이다.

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
