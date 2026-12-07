# 분야별 비교

분야가 지금 어디까지 왔는지 정리한다: 누적 논문 비교, 방법 계보, 대표 벤치마크와 성능 흐름, 동향. 아직 안 된 것과 그 원인은 research/에서 다룬다. [역할 규칙](../research/README.md#research-vs-synthesis)

| 분야 | 비교 문서 |
|---|---|
| 계획과 제어 | [계획과 제어](./01_control.md) |
| 로봇 학습과 데이터 | [로봇 학습](./02_learning.md) |
| 조작과 접촉 | [접촉 조작](./03_manipulation.md) |
| 범용 로봇 정책 | [VLA 정책](./04_vla.md) |
| 세계 모델, 안전과 복구 | [세계 모델과 안전](./05_safety.md) |
| 이동, 전신 제어와 휴머노이드 | [이동과 전신 제어](./06_mobility.md) |
| 자세·형상·공간 인식 | [3D 인식](./07_perception.md) |

<a id="주제별-조사"></a>

주제별 조사는 한 분야를 깊이 보거나 분야를 가로지르는 계보·비교·동향이다. 2026-12-05에 research/에서 옮겼고, 한계·공백 서술은 짝 gap 문서로 나누었다. 파일 번호는 분야 문서를 따른다: `04-1`–`04-3`은 VLA 정책(04)의 하위 조사, `99`는 분야를 가로지르는 동향이다. 짝 gap 문서는 같은 이름에 `_gaps`를 붙여 `research/gaps/`에 둔다.

| 조사 | 묻는 것 | 짝 gap 문서 |
|---|---|---|
| [통합 VLA의 행동 공간](./04-1_vla_action_space.md) | 시각·언어 정책이 이동·조작·접촉·단계 전환 중 무엇을 직접 결정하는가(69편). 2026-12-02, 추가 조사 2026-12-05 | [vla_action_space](../research/gaps/04-1_vla_action_space_gaps.md) |
| [VLA 경량화와 실행 비용](./04-2_vla_efficiency.md) | 모델 크기·추론·행동 실행·학습 비용을 어떻게 줄이고 무엇을 잃는가(32편). 실행 시간 방법(RTC·PaceVLA·Real-Time EXPO-FT)의 상세는 이 문서에 둔다. 2026-12-02, 추가 조사 2026-12-05 | [vla_efficiency](../research/gaps/04-2_vla_efficiency_gaps.md) |
| [OpenVLA 인용 계보](./04-3_openvla_lineage.md) | OpenVLA(`pr-0051`)의 선행·후속 연구가 어디를 바꾸었는가. 2026-11-19, 추가 조사 2026-12-05 | [openvla_lineage](../research/gaps/04-3_openvla_lineage_gaps.md) |
| [로보틱스 연구 동향](./99_robotics_trends.md) | 2024~2026년 분야별 흐름과 최근 경쟁 연구. 2026-11-19, 추가 조사 2026-12-05 | [robotics_trends](../research/gaps/99_robotics_trends_gaps.md) |

벤치마크의 실물 성능 상관 근거·포화 정도·실행 비용은 [벤치마크 선택 근거](./BENCHMARKS.md) 표 한 장에 두고, 목표 트리·블라인드 스팟·연구 P0에서 그 행을 링크한다([검증 단계 규칙](../../CLAUDE.md#검증-단계-시뮬레이션-우선-실물-로봇은-마지막)).

비교표는 각 논문의 설정과 근거 수준을 따른다. 자동 생성된 읽기 목록의 순서와 근거는 [전체 등급](../READING_TIERS.csv)을 참조한다. 열린 질문은 각 문서에 한 줄로 두고 `research/gaps/`의 짝 gap 문서에 링크한다. 규칙 이전에 쓴 열린 질문 절의 서술은 2026-12-05에 gap 문서로 원문 그대로 옮겼다. 과거 후보 판단은 [종료·보류 결과](../../02_research/00_topics/RESULTS.md)에 있다.

<a id="공통-비교-규약과-질문-분류"></a>

## 비교 규칙

논문별 비교표는 한 편에 한 행을 쓴다. 로봇, 관측·데이터, 적용 조건, 제어 수준과 시간 범위를 함께 적는다. 평가에는 과제, 데이터 분할, 지표, 실기 여부와 반복 횟수를 기록하고 근거가 있는 절·표에 연결한다. `CURATION-SEED`는 정독 전 비교 가설이다.

| 비교 질문 | 함께 확인할 조건 |
|---|---|
| 행동 표현과 로봇 간 전이 | 좌표계·행동 단위·제어기·실제 물리 효과 |
| 관측과 제어의 시간 | 관측 시차·행동 큐·제어 주기·계산 예산 |
| 상태 추정과 기억 | 가시성·관측 비용·오래된 상태의 영향 |
| 접촉과 안전 | 부착·접촉 모드·그래프 또는 지도 오차·실행 가능한 대안 |
| 적응과 평가 | 데이터·상호작용 예산·독립 결과·실패와 reset 분모 |

<a id="절별-근거-수준"></a>

## 절별 근거 수준

7개 분야 문서는 같은 절 구조를 쓴다. 아래 읽는 법은 모든 문서에 공통으로 적용하고, 각 문서에는 반복하지 않는다.

| 절 | 읽는 법 |
|---|---|
| Reading Path | 현재 읽기 우선순위는 [전체 등급](../READING_TIERS.csv)을 따른다. 계보는 비교 탐색용이며 전체 선행 완독 의무가 아니다. |
| 2026-10-19 추가 논문 비교 | 등록된 abstract/project 근거에서 만든 **정독 전 비교 질문**이다. 직접 citation이나 실험 결론으로 취급하지 않으며, 읽기 순서와 tier는 READING_TIERS의 최신 값을 따른다. |
| Comparison Matrix | `CURATION-SEED`는 읽기 전 비교 가설이며 `READ`를 의미하지 않는다. `Paper` 링크는 local overview를 가리키고, official paper/project/code URL은 해당 note header에서 확인한다. 한 행은 한 registry paper이다. `State / action / objective / timing`은 고정 순서로 기록하고, `Evaluation`은 `setup; data/split; metric; real/trials` 순서를 따른다. `Evidence / source`가 `CURATION-SEED`이면 수치나 세부 조건을 아직 주장하지 않는다. 문서별 성숙도는 절 첫 줄의 `Matrix maturity`에 있다. |
| Relation type index | label은 바로 다음 계보 표의 chain anchor에 적용한다. `formulation`, `method`, `data`, `evaluation`, `deployment`는 개념적 연결의 종류이며 citation 또는 직접 영향 관계를 뜻하지 않는다. |
| 2026-10-23 근거 통합 | 2026-10-22까지의 registry/source 감사와 후보 검토를 연결한 연구자 해석이다. 새 정독·효과 검증·직접 citation 관계의 확인을 뜻하지 않는다. Paper별 본문 확인 범위는 overview 및 연결된 dossier를 따른다. |
| Registry 연결 갱신 — 2026-10-25 | `ABSTRACT_CHECKED` 수준의 비교 연결이다. 기존 정독 matrix·reading status·연구 판단을 승격하지 않는다. [등록 범위와 source 경계](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/REGISTRY_REFRESH_2026-10-25.md) |
| 2026-10-25 top-tier 보완 | Researcher interpretation / `CURATION-HYPOTHESIS`. 신규 노트는 abstract/project 기반이며 연결은 정독·실험 결과나 직접 citation 관계의 확인이 아니다. |
| 2026-12-05 추가 조사 | 문서마다 한 번씩 한 외부 조사다. `[외부]` 항목은 등록 전 근거(arXiv 판본, `(초록)`이면 초록만 확인)이며 정독·재현을 뜻하지 않는다. `기존 서술의 보완·정정`은 원문을 고치지 않고 그 절에만 적는다. 찾은 미등록 논문은 [candidates.md](../research/candidates.md)에, 새 공백 신호는 짝 gap 문서의 신호 표에 있다. |
| Open Questions | 질문 한 줄과 gap 문서 링크만 둔다. 링크한 서술은 `CURATION-HYPOTHESIS`이며 재개 승인이 아니다. 후보 판정은 [종료·보류 결과](../../02_research/00_topics/RESULTS.md)를 따른다. |
