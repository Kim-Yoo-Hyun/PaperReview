# 문헌 작업 (L1: 근거와 연구 공백)

3층 연구 구조의 첫 층이다. 레지스트리 노트와 [분야별 합성](../synthesis/README.md)을 근거로 목표 트리를 세우고, 기존 방법이 어디서·왜 못하는지 진단한다. 해결책·방법은 쓰지 않는다. 블라인드 스팟이 quality gate를 통과해 `status: diagnosed`가 되면 [L2 토픽](../../02_research/README.md)으로 넘어간다. 규칙은 아래 [역할 규칙](#research-vs-synthesis), [레지스트리 규칙](../CLAUDE.md), [공통 규칙](../../CLAUDE.md)에 있다.

| 묶음 | 파일 | 역할 |
|---|---|---|
| 연구 공백 | `goal_tree.md` | 목표 트리(Tier 1~3), 노드별 논문 매핑·상태·검증 단계. `/goal-tree init`이 만든다. |
| | `gaps/` | 키워드별 limitation·future work·열린 질문 신호 표와, 그 아래 규칙 이전 문서에서 옮긴 서술. 파일 이름은 짝 synthesis 문서 이름에 `_gaps`를 붙인다. 트랙별: [control](./gaps/01_control_gaps.md) · [learning](./gaps/02_learning_gaps.md) · [manipulation](./gaps/03_manipulation_gaps.md) · [vla](./gaps/04_vla_gaps.md) · [safety](./gaps/05_safety_gaps.md) · [mobility](./gaps/06_mobility_gaps.md) · [perception](./gaps/07_perception_gaps.md). 주제별: [vla_action_space](./gaps/04-1_vla_action_space_gaps.md) · [vla_efficiency](./gaps/04-2_vla_efficiency_gaps.md) · [openvla_lineage](./gaps/04-3_openvla_lineage_gaps.md) · [robotics_trends](./gaps/99_robotics_trends_gaps.md). 새 키워드는 목표 트리·블라인드 스팟 작업에서 처음 필요할 때 만든다. |
| | [blindspots/](./blindspots/LOG.md) | 블라인드 스팟 진단(`BS-XXX.md`)과 선별 기록(`LOG.md`) |
| | `failure_codes.md` | 블라인드 스팟·토픽·실험 결과가 함께 쓰는 실패 코드 표 한 장. 첫 블라인드 스팟 진단에서 만든다. |
| | [candidates.md](./candidates.md) | 탐색 중 찾은 미등록 논문. 블라인드 스팟의 핵심 근거가 될 때만 정식 등록한다. |
| 검색 | [분야별 검색 지도](./search_map.md) | 공백 탐색·새로움 검증에 쓰는 동의어와 검색식 |
| 읽기 기준 | [노트 공통 기준](#note-checks) | 표준 노트 다섯 개에서 원문으로 확인할 질문 |

규칙 이전에 쓴 주제별 조사 네 편(OpenVLA 계보, 행동 공간, 경량화, 동향)과 트랙별 열린 질문은 2026-12-05에 나누었다. 계보·비교·동향은 [synthesis/의 주제별 조사](../synthesis/README.md#주제별-조사)에, 한계·후속 과제·공백 서술은 위 `gaps/`의 짝 gap 문서에 원문 그대로 있다. 그 서술과 synthesis에 섞여 있던 과거 후보 판정·재개 조건·진행 기록·방법 제안은 같은 날 [종료·보류 결과](../../02_research/00_topics/RESULTS.md#moved-verdicts-2026-12-05)로 옮겼다. 외부 목록 대비 등록 범위와 누락 논문 심사(2026-11-19)는 레지스트리 관리 기록이라 [01_paper 변경 기록](../work/REGISTRY.md#layout-2026-12-05)에 원자료와 복원 경로만 남겼다.

<a id="research-vs-synthesis"></a>

## research/와 synthesis/의 역할 규칙

| | [synthesis/](../synthesis/README.md) | research/ | [02_research/](../../02_research/README.md) |
|---|---|---|---|
| 묻는 것 | 분야가 지금 어디까지 왔는가 | 아직 안 된 것은 무엇이고 왜 안 되는가 | 무엇으로 고칠 수 있고 투자할 만한가 |
| 다루는 것 | 분야별 누적 논문 정리, 방법 계보, 분야별 비교표, 대표 벤치마크와 성능 흐름, 현재 트렌드·동향 | gap·limitation·future work 수집과 해결 여부, 목표 트리, 블라인드 스팟 진단, 미등록 후보 논문 | 해결 아이디어, 토픽 카드·smoke test, 본격 연구, `go`/`park`/`kill` 판정(규칙 이전 판정은 [RESULTS](../../02_research/00_topics/RESULTS.md)) |
| 성격 | 분야 정리·동향 | 연구 후보를 찾기 위한 자료조사 | 실험과 투자 판정 |
| 갱신 시점 | 논문을 정독하거나 분야 동향을 조사할 때 | 목표 트리를 만들거나 블라인드 스팟을 분석할 때 | 토픽을 세우거나 실험 결과를 판정할 때 |

1. research/에서는 공백이 실제로 있고 아직 해결되지 않았는지(신호 상태), 왜 실패하는지(블라인드 스팟)까지만 판단한다. 해결 아이디어와 투자 판정(HOLD·NO-GO·재개 조건·우선순위 포함)은 02_research/에 둔다. 논문 내용을 다시 요약하지 않고 노트와 synthesis/로 링크한다.
2. 저자가 직접 적은 limitation과 future work는 블라인드 스팟 자체가 아니라 신호다. 후속 연구가 이미 해결했는지 먼저 확인하고, 해결되지 않았으면 `/blindspot`에서 원인을 진단한다.
3. synthesis/에는 열린 질문을 한 줄로 적고, 자세한 gap은 `research/gaps/`의 짝 gap 문서에 두어 서로 링크한다. 짝 문서 이름은 synthesis 파일 이름에 `_gaps`를 붙인다(`04_vla.md` → `gaps/04_vla_gaps.md`). synthesis에 짝이 없는 새 키워드는 가장 가까운 분야 번호의 하위 번호(예: `04-4_<키워드>_gaps.md`)를 붙이고, 키워드는 [검색 지도](./search_map.md)의 표현을 쓴다.
4. gap 문서의 기준은 맨 위 "신호" 표 한 장이다: 신호(조건 축·행동) | 출처(`[pr-XXXX]` 노트·원문 위치) | 후속 연구 확인(검색일·검색어·결과) | 상태(`해결됨 pr-XXXX` / `미해결` / `BS-XXX` / `보류(필요한 근거)`). 신호 한 행에는 실패 하나만 적는다. 그 아래 "옮긴 절 목록"과 "옮긴 서술"은 규칙 이전 문서의 원문 보관본이다. `/goal-tree map`·`/blindspot`이 그 노드를 다룰 때 서술에서 신호를 뽑아 신호 표에 행을 추가하고(출처에 서술 앵커를 함께 적는다), 옮긴 서술은 고치지 않는다.
5. 목표 트리(`goal_tree.md`), 블라인드 스팟(`blindspots/`), 미등록 후보 논문(`candidates.md`)은 각 스킬(`/goal-tree`, `/blindspot`)의 규칙을 따른다.
6. diagnosed 블라인드 스팟은 [L2 토픽](../../02_research/CLAUDE.md#l2-토픽)으로 넘긴다. 연결 규칙은 [공통 규칙](../../CLAUDE.md#연구-3층-지도)에 있다.
7. 읽기 등급([`READING_TIERS.csv`](../READING_TIERS.csv))과 원문 감사 원장은 L1 판단이 아니라 레지스트리 보조 자료라 research/ 밖에 둔다. [노트 공통 기준](#note-checks)은 논문 노트 약 2,800개가 이 위치를 링크하므로 여기에 둔다. 고치는 방법은 [레지스트리 규칙](../CLAUDE.md#파일을-고치는-방법)을 따른다.

<a id="note-checks"></a>

## 노트와 근거의 공통 기준

| 노트 | 원문에서 확인할 질문 |
|---|---|
| 개요 | 정확한 서지·판본·공식 출처와 확인 범위는 무엇인가? 원문·코드·가중치 주소가 실제 주장과 연결되는가? |
| 문제 | 상태·관측·행동·제약·종료를 어떻게 정의하는가? 저자의 가정·실패와 연구자가 제안한 검증을 구분했는가? |
| 방법 | 새 모듈·기존 기준선, 파라미터 단위·갱신식, 학습 전용 정보와 배포 관측은 무엇인가? 좌표계·행동 디코더·하위 제어기·메모리·실행 주기를 확인한다. |
| 평가 | 관측·행동·제어기·데이터·연산 예산이 같은 대조인가? 성공·충돌·시간 초과의 정의, 독립 시행 수·시드·불확실성·분모를 표·그림에 연결한다. |
| 해석 | 새 물체·장면·센서·접촉·복구 중 실제 시험한 범위는 어디까지인가? 직접 측정과 해석, 다른 논문과의 비교·열린 질문을 구분한다. |

원장의 근거 수준은 `CURATION_ONLY`(후보·구조화), `ABSTRACT_CHECKED`(공식 초록·저자 자료 확인), `FULL_TEXT_CHECKED`(방법·평가·한계와 원문 위치 확인), `EXPERIMENT_CHECKED`(실행 근거 확보)로 구분한다. 노트나 PDF의 존재만으로 수준을 올리지 않는다. 원문 교정은 확인한 쪽·절·표를 남기며, 재현은 환경·명령·시드·측정 단위와 결과를 남긴다. 사용자의 정독 여부는 자동 생성하지 않는다.
