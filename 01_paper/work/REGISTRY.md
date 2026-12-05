# 01_paper 변경 기록

작업으로 `01_paper/`의 구조나 원장이 바뀐 뒤, 무엇이 바뀌었고 이전 자료가 어디에 있는지 남기는 기록이다. 폴더·파일을 옮기거나 정리하면 [구조와 정리](#layout-2026-12-05)의 날짜 목록과 두 표에 한 줄씩 더한다. 다축 태그 판정 기준이나 등록·노트 교정처럼 원장에 넣기 어려운 판단도 여기에 둔다. 2026-12-04 이전의 상세 작업 기록은 [이전 판본](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/work/update/REGISTRY.md)에 있다.

| 이 문서에 있는 것 | 이 문서에 없는 것(있는 곳) |
|---|---|
| 날짜별 구조 변경, 이전 경로 → 현재 경로 | 현재 디렉토리 구조와 편수: [작업 공간 README](../../README.md#디렉토리), [문헌 작업 공간](../README.md) |
| 정리한 파일과 고정 커밋 복원 경로 | 갱신·검증 명령과 순서: [레지스트리 규칙](../CLAUDE.md#레지스트리-검증) |
| 다축 태그 판정 기준과 배치별 주의 사례 | 논문별 서지·판정: [원장](./sources/papers.json)과 배치 YAML, [논문 목록](../PAPER.md) |
| 등록·서지 교정과 노트 교정의 요약 | 논문별 원문 감사 근거: [감사 원장](./sources/batches/source_audit_2026_11.jsonl), `render_source_audit.py --paper <ID>` |

<a id="layout-2026-12-05"></a>
<a id="layout-2026-12-04"></a>
<a id="layout-2026-12-02"></a>

## 구조와 정리

- **2026-12-05** research/와 synthesis/를 다시 정리했다. gap 문서는 `research/gaps/`에 모으고 짝 synthesis 문서의 번호를 붙였다. 주제별 조사에는 VLA 하위 조사 `04-1`–`04-3`과 동향 `99` 번호를 붙였다. 읽기 등급 CSV는 레지스트리 보조 자료라 `01_paper/`로 옮기고, 생성기·감사·테스트의 경로를 함께 고쳤다. 이 기록은 `work/update/`에서 `work/`로 옮겼고 `update/` 폴더는 없앴다.
- **2026-12-04** 저장소 루트를 작업 공간 `01_self/`로 옮기고 연구를 세 층으로 나눴다(L1 `01_paper/`, L2 `02_research/00_topics/`, L3 `02_research/NN_rN/`). 원장의 `folder`와 생성기 입력은 `01_paper` 기준 상대 경로라 바뀌지 않았고, 옮긴 파일은 Git에서 이름 변경으로 추적된다.
- **2026-12-02** 2020년 이전 논문을 `1960-2010`·`2011-2020` 구간 폴더로 묶고 2021년 이후는 연도 폴더에 두었다. 원장의 실제 연도·안정 ID·등급·노트는 바꾸지 않았다.

| 이전 경로 | 현재 경로 |
|---|---|
| `research/OPENVLA_LINEAGE.md`, `research/VLA_ACTION_SPACE.md`, `research/VLA_EFFICIENCY.md`, `work/update/ROBOTICS_TRENDS.md` | 2026-12-04 `01_paper/research/`, 2026-12-05 계보·비교·동향은 `01_paper/synthesis/04-3_openvla_lineage.md`·`04-1_vla_action_space.md`·`04-2_vla_efficiency.md`·`99_robotics_trends.md`, 한계·공백 절은 `01_paper/research/gaps/`의 같은 이름 `_gaps.md` |
| `research/RESEARCH_GUIDE.md`의 분야별 검색 지도 | 2026-12-04 `01_paper/research/SEARCH_MAP.md`, 2026-12-05 `01_paper/research/search_map.md` |
| `research/RESEARCH_GUIDE.md` | `02_research/RESEARCH_GUIDE.md` |
| `research/EXTERNAL_COVERAGE.md`, `research/GAPFILL.md` | 2026-12-04 `01_paper/work/update/`, 2026-12-05 정리(아래 표) |
| `research/READING_TIERS.csv` | `01_paper/READING_TIERS.csv` (2026-12-05) |
| `work/update/REGISTRY.md` | `01_paper/work/REGISTRY.md` (2026-12-05, `update/` 폴더 없앰) |
| `work/research_topics/instruction_revision/`, `work/research_topics/bimanual_compression/` | `02_research/00_topics/t01/`, `t02/` (L2 토픽) |
| 각 연구의 `내용/`, `재현 방법/` | `01_contents/`, `02_reproducibility/` |
| `work/research_topics/README.md`, `RESULTS.md` | `02_research/README.md`(토픽·연구 목록), `02_research/00_topics/RESULTS.md` |
| `AGENTS.md`, `README.md`, `TODO.md` | 루트 `CLAUDE.md`(공통)·`01_paper/CLAUDE.md`·`02_research/CLAUDE.md`, `README.md`, `02_research/TODO.md` |
| `synthesis/01`–`07`의 Open Questions 절 서술 (2026-12-05) | `01_paper/research/gaps/NN_<트랙>_gaps.md` (synthesis에는 질문 한 줄과 링크) |

| 정리한 파일 | 복원 경로 |
|---|---|
| 읽기 계획·상태·이력·중복 색인·통계 6개(`READING_PLAN.md`, `READING_STATUS.md`, `READING_STATUS.csv`, `READING_STATUS_HISTORY.csv`, `REGISTRY_INDEX.csv`, `REGISTRY_STATS.md`). 2026-12-02 사용자 지정 | [고정 커밋 `d14219a`](https://github.com/Kim-Yoo-Hyun/PaperReview/tree/d14219a626d53708589be3cebb4e3b0f33178060/research) |
| 일회성 이관·본문 검토·PDF 내려받기 스크립트 9개(`migrate_*`, `enrich_*`, `review_*`, `semantic_qa_core_next.py`, `download_fulltext_pdfs.py`), 9월 의미 검토 로그 `core_next_semantic_qa_2026-09-03.json`, `work/update/README.md`. 2026-12-04 | [고정 커밋 `1c58a04`](https://github.com/Kim-Yoo-Hyun/PaperReview/tree/1c58a041a604e035beaa8e2175caa43efc008385/work)의 `work/scripts/`·`work/sources/` |
| 서랍 설계의 중간 실험·Docker 이미지·캐시 | [서랍 설계의 재현 문서](../../02_research/00_topics/t01/02_reproducibility/README.md) |
| 2026-11-19 등록 범위 심사 보고서 2개(`work/update/EXTERNAL_COVERAGE.md`, `GAPFILL.md`). 후보별 판정은 `gapfill_2026_11.yaml`·`missing_candidates_2026.yaml`·`coverage_titles.jsonl.gz`에 남아 감사가 확인한다. 원문 감사 보고서 `research/SOURCE_AUDIT.md`(생성물, 사용자 삭제)는 `render_source_audit.py --paper`·`--markdown`으로 다시 본다. 2026-12-05 | [고정 커밋 `b37f49c`](https://github.com/Kim-Yoo-Hyun/PaperReview/tree/b37f49c104124f92a9fb34ffae9ab32e802c5db7/01_paper)의 `work/update/`·`research/` |
| 중복 정리: 외부 목록 대비 현황의 후보 17편 표(누락 심사에서 모두 판정), 통합 VLA 행동 공간의 청크 실행 표(경량화 문서와 중복). 로보틱스 동향의 후보 판정 절은 `02_research/00_topics/RESULTS.md#trend-candidates`로 옮겼다. 2026-12-04 | [고정 커밋 `1c58a04`](https://github.com/Kim-Yoo-Hyun/PaperReview/tree/1c58a041a604e035beaa8e2175caa43efc008385/research) |

<a id="taxonomy-batches"></a>

## 다축 태그와 공개 범위

다축 태그는 정규화 10개 배치의 CORE 50편·NEXT 430편과 별도 등록한 NEXT 23편에 있다(2026-12-04, 현재 편수는 [문헌 작업 공간](../README.md)). 남은 RA-L 촉각 삽입(`pr-1254`)은 구독 본문만 있고 공개 사본이 없어 방법·평가 쪽수와 파일 해시를 확인하지 못했다. PDF를 확보하면 같은 기준으로 분류한다. YAML의 `registry_id`는 원장의 안정 ID이고, `changed_from`에 변경 전 값이 있다. [배치 정의](./sources/registry_meta.json) · [별도 등록 원장](./sources/batches/gapfill_2026_11.yaml)

| 분류할 때의 질문 | 판정 근거 |
|---|---|
| 무엇을 학습하거나 제어하는가? | 시연·교사 행동은 IL, 보상에 의한 정책·가치 갱신은 RL, 예측 동역학을 이용한 계획·학습은 모델기반으로 기록한다. 하위 제어기와 정책을 각각 확인한다. |
| 어느 로봇의 어떤 행동인가? | 조작·내비게이션·이동·전신제어·모바일매니퓰레이션은 실제 과업을 따른다. 로봇 형상은 명시된 기체나 구성에서 확인한다. |
| 실행 중 정책이 무엇을 볼 수 있는가? | 기록한 센서, 정책에 입력한 센서, 학습 시에만 사용한 상태를 구별한다. 장면 영상·센서 깊이·광학식 촉각·손목 힘/토크는 신호의 역할을 명시한다. |
| 자료를 어디에서 얻었는가? | 인간 영상, 실제 로봇 시연, 사람이 원격조작한 시뮬레이션, 합성 자료를 구분한다. 실물에서 평가했다는 사실은 학습 자료의 출처를 결정하지 않는다. |
| 전용 태그는 무엇을 설명하는가? | VLA의 백본·배포 시 행동 표현·학습 방식·평가 조건, 휴머노이드의 제어 범위·학습·기종·손을 기록한다. 기존 정책만 비교한 실험에는 평가 대상임을 표시한다. |
| 어떤 파일을 공개했는가? | 코드·가중치·데이터를 따로 판정한다. 구현 범위, 모델 버전, 훈련·평가용 여부를 저자가 배포한 파일에 연결한다. 미확인은 `unknown`, 저자가 공개하지 않았다고 명시한 경우는 `N`이다. |

### 배치별 근거

| 검토 범위 | 재사용할 때 주의할 사례 | 이전 값·원문 위치 |
|---|---|---|
| CLIP ~ RFMPose | OFT의 L1 직접 회귀와 계측용 휴대 그리퍼 시연은 기존 열거값으로 표현하기 어려워 설명을 보존했다. JALA와 Ctrl-World의 공개 판정에는 후속 교정이 있다. | [첫 50편](./sources/batches/core_next_01.yaml) |
| Diffusion Policy ~ GaussianGrasper | 연속 행동 회귀와 공간 복셀 선택은 다른 출력이다. 자세·형상 평가에 해당하는 논문은 로봇 과업의 실행 근거를 따로 찾는다. | [두 번째 50편](./sources/batches/core_next_02.yaml) |
| Clio ~ PIN-WM | DAPG의 시연·정책, RoboPack의 체크포인트·표본 데이터는 각각 공개 범위가 다르다. Q-Transformer의 과제 세부 수는 본문과 그림 표기가 달라 둘 다 기록했다. | [세 번째 50편](./sources/batches/core_next_03.yaml) |
| Dexterous World Models ~ Memory Retrieval in Visuomotor Policies | WMPO는 세계 모델 안에서 정책을 학습한다. PALM의 실물 평가는 여섯 하위 동작을 포함하는 과제 한 개다. | [네 번째 50편](./sources/batches/core_next_04.yaml) |
| DexterityGen ~ RoboSplat | DIGIT과 후속 센서 DIGIT 360의 배포처를 구별했다. CordViP의 실물 장치는 단일 UR5와 LEAP Hand다. | [다섯 번째 50편](./sources/batches/core_next_05.yaml) |
| PartInstruct ~ OopsieVerse | NavDP와 LoGoPlanner의 별칭, GR00T N1·N1.5·N1.6의 체크포인트는 판본별로 대조했다. RLinf-VLA 실물 서랍 닫기에서는 비교한 두 정책이 각각 8/10회 성공했다. | [여섯 번째 50편](./sources/batches/core_next_06.yaml) |
| USER ~ TidyBot++ | 카메라 시점을 복원하는 CoRe-VLA와 전문가 선택을 다루는 CoRE-VLA는 다른 연구다. TidyBot++의 배포 시연·가중치는 sim-v1 예제에 해당한다. | [일곱 번째 50편](./sources/batches/core_next_07.yaml) |
| PhysTwin ~ Force Policy | Spa-Bench는 저장한 카메라와 정책에 사용한 카메라가 다르다. Force Policy는 실물 세 과제를 평가했고, 확인된 정책·데이터는 상자 뒤집기용이다. | [여덟 번째 50편](./sources/batches/core_next_08.yaml) |
| When Life Gives You BC ~ Tune to Learn | SRPO는 시뮬레이션 주 정책(OpenVLA*, 이산 토큰)과 실물 정책(π0 계열)의 행동 표현이 달라 둘 다 기록했다. Causal World Modeling의 원문 방법명은 Lingbot-VA이며, 공개 가중치는 논문의 분리 스트림이 아닌 공유 백본 변형이다. Tune to Learn은 11월 25일 공개 자료 검토를 유지하고 이번 판정(코드 미확인)과의 차이를 남겼다. | [아홉 번째 50편](./sources/batches/core_next_09.yaml) |
| Offline Policy Evaluation ~ See Selectively | AC2-VLA가 원문에 적은 코드 저장소는 이번 확인에서 404였으나 원장의 이전 공개 판정은 바꾸지 않았다. Humanoid Everyday의 공개 사본은 8,949 에피소드·246 과제로 논문의 10.3k·260과 다르다. FoundationPose의 공개 가중치는 확산 증강 없이 다시 학습한 판본이다. | [열 번째 30편](./sources/batches/core_next_10.yaml) |

직접 회귀, 지도 구축·진단만 수행하는 방법, 계측용 휴대 그리퍼에서 온 시연은 기존 분류에 맞는지 미확정이다. 원문에서 확인한 실제 역할을 서술하고 불명확한 축은 `unknown`으로 둔다. 각 판정 시점의 기존 태그 전체 매핑, 중복 후보와 검색 기준, 배포 범위의 변경 내역은 원래의 표와 감사 원장에서 조회할 수 있다. [기존 태그 전체 매핑](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/6aa75b27be4ab2e88ab56cd54df5818317e7a2fb/work/update/REGISTRY.md#taxonomy-batches) · [항목별 공개 여부(2026-12-05 판본)](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/b37f49c104124f92a9fb34ffae9ab32e802c5db7/01_paper/research/SOURCE_AUDIT.md#다축-태그와-공개-자료)

<a id="reg-r18"></a>

## 등록·서지 교정

- 공유 제어 문헌 HARMONIC과 Residual Copilot을 REFERENCE에 추가했다. 두 논문은 각각 보조 전후의 명령 기록과 보조 시연으로 학습한 정책의 실물 기어 삽입 평가를 제공한다. DROID의 RSS 게재본과 저자 배포 자료도 연결했다. [HARMONIC](../2022/IJRR/2022_IJRR_HARMONIC-A-multimodal-dataset-of-assistive-humanrobot-coll/01_overview.md) · [Residual Copilot](../2026/CoRL/2026_CoRL_Efficient-and-Reliable-Teleoperation-through-Real-to-Sim-t/01_overview.md) · [DROID 게재본](https://www.roboticsproceedings.org/rss20/p120.html)
- 서랍 연구 브랜치에서 확인한 8편을 기존 1,252편과 제목·공식 식별자로 대조해 중복 없이 `pr-1253`–`pr-1260`에 등록했다. 11월 원문 감사의 1,252편은 그 이전 표본이다.
- 외부 목록과 대조한 36편 중 23편을 NEXT에 등록했고 9편을 보류했다. 4편은 기존 ID와 일치했다. 직접 선행 추가 18편, 3D 추정 문헌, Ψ₀를 포함한 이전 등록의 선정 근거도 조회할 수 있다. [심사 묶음](./sources/batches/gapfill_2026_11.yaml) · [누락 심사 보고서](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/b37f49c104124f92a9fb34ffae9ab32e802c5db7/01_paper/work/update/GAPFILL.md) · [대조 범위 보고서](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/b37f49c104124f92a9fb34ffae9ab32e802c5db7/01_paper/work/update/EXTERNAL_COVERAGE.md) · [직접 선행 등록](./sources/registry_maintenance_2026-11-18.json) · [Ψ₀ 교정](./sources/registry_accuracy_2026-11-16.json)
- 2026-12-04 다축 분류에서 표제면과 원장의 저자 명단이 다른 12편을 표제면 기준으로 고쳤다. 순서가 바뀐 BPP(`pr-1127`), 저자 2명이 빠져 있던 πRL(`pr-1171`), 다른 표기로 적힌 Cal-QL(`pr-1190`)의 Yuexiang Zhai가 포함된다. 서랍 연구 브랜치에서 옮긴 8편(`pr-1253`–`pr-1260`)에는 비어 있던 저자 명단을 표제면이나 Crossref 출판사 서지로 채웠고, `pr-1254`·`pr-1256`–`pr-1258`의 서지 확인일을 기록했다. MobileVLA-R1(`pr-1157`)에 ECCV DOI, Causal World Modeling(`pr-1196`)에 arXiv ID를 추가했다. 공개 코드를 확인한 논문의 코드 주소를 실제 배포 저장소로 맞췄다. 이전 명단과 출처는 각 배치의 `changed_from`과 감사 원장의 `byline_correction`에 있다. [아홉 번째 배치](./sources/batches/core_next_09.yaml) · [열 번째 배치](./sources/batches/core_next_10.yaml)
- OpenVLA의 선행·후속 관계와 DINOv2·RT-2의 게재 서지를 대조했다. TrajOpt의 잘못된 arXiv 식별자는 IJRR 게재 DOI와 저자 PDF로 교정했다. [OpenVLA 계보](../synthesis/04-3_openvla_lineage.md) · [TrajOpt 게재본](https://doi.org/10.1177/0278364914528132) · [CORE 심화 검토](./sources/batches/tier1_vla_humanoid.yaml)

<a id="note-review"></a>

## 노트 교정

원문 쪽수와 텍스트 수정을 연결해 둔 기록이다. PDF 추출 감사에서는 55편의 노트 135개에서 306개 구간을 대조·수정했다. 11월 24일 수식·도식 감사에서는 10편의 노트 31개에서 91줄을 확인했다. 숫자는 각 감사의 단위와 범위로 해석한다. [PDF 추출 교정](./sources/pdf_note_review_2026-10-23.json) · [후속 교정](./sources/pdf_note_review_followup_2026-10-23.json) · [수식·도식 감사(2026-12-05 판본)](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/b37f49c104124f92a9fb34ffae9ab32e802c5db7/01_paper/research/SOURCE_AUDIT.md#노트의-수식과-도식) · [논문별 감사 원장](./sources/batches/source_audit_2026_11.jsonl)
