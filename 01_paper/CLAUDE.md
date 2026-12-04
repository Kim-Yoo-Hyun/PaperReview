# 레지스트리·문헌 규칙

`01_paper/`(L1: 근거와 연구 공백)에서 작업할 때 적용한다. 역할·3층 지도·연구 판단·근거 표기는 [공통 규칙](../CLAUDE.md)에 있다.

## Repository file role map

| 경로 | 역할 | 고치는 방법 |
|---|---|---|
| `<1960-2010·2011-2020·연도>/<행사>/<논문>/` | 논문별 표준 노트 다섯 개(개요·문제·방법·평가·해석) | 수동 영역의 분석·원문 근거를 보존한다. |
| `PAPER.md` | 분야별 전체 목록 | 생성기가 갱신한다. |
| `work/sources/papers.json` | 원장: 안정 ID·판본·출처·근거 수준 | 신규 등록은 `work/scripts/register_papers.py`. 식별자·게재 상태는 원장과 해당 노트를 함께 고친다. |
| `work/sources/batches/core_next_*.yaml`, `work/sources/registry_meta.json` | CORE/NEXT 다축 태그·공개 자료 판정과 묶음 정의 | 판정 기준·변경은 `work/update/REGISTRY.md`에 남긴다. |
| `work/sources/batches/source_audit_2026_11.jsonl` | 원문 감사 원장 | `research/SOURCE_AUDIT.md`는 `render_source_audit.py --write`로 만든다. |
| `work/scripts/` | 등록·생성·감사 도구 | 목록은 [work/README.md](./work/README.md) |
| `work/update/` | [레지스트리 변경](./work/update/REGISTRY.md), 외부 목록 대비 범위·누락 논문 심사 | 날짜별 기록은 당시 원장 기준으로 둔다. |
| `research/` | L1 연구 후보를 찾기 위한 자료조사: `<키워드>_gaps.md`, `goal_tree.md`, `blindspots/`, `candidates.md`, `SEARCH_MAP.md`, 읽기 등급 CSV(생성물), [노트 공통 기준](./research/README.md#note-checks) | [역할 규칙](./research/README.md#research-vs-synthesis)과 각 스킬을 따른다. |
| `synthesis/` | 7개 분야의 정리·동향(누적 논문 비교, 방법 계보, 대표 벤치마크와 성능 흐름)과 분야를 가로지르는 주제별 조사 네 편. 열린 질문은 한 줄로 두고 research/의 gap 문서에 링크한다. | 수동 영역만 고친다. `READING_QUEUE` 표시 사이는 생성기가 관리한다. 절별 근거 수준 표기는 [synthesis/README.md](./synthesis/README.md#절별-근거-수준)에 한 번만 둔다. |

CORE/NEXT 선정·이유·순서는 `work/scripts/build_reading_tiers.py`의 그룹과 논문별 근거에서 바꾸고, 등급 CSV와 분야별 생성 목록을 함께 갱신한다. 별도 읽기 상태·이력 CSV와 중복 색인·통계 문서는 만들지 않는다.

## 문헌

- 최신 게재 상태·상·발표 연도는 공식 proceedings, publisher, OpenReview, 저자 자료 순으로 확인한다. 서베이와 공개 목록은 후보 발견에만 쓴다.
- 논문을 추가하기 전에 정규화한 제목·별칭·DOI·arXiv·OpenReview ID로 중복과 판본을 확인하고, 기존 안정 ID를 보존한다.
- 각 논문은 연도 구간/행사/논문 폴더 하나와 표준 노트 다섯 개를 갖는다. 최상위는 `1960-2010`, `2011-2020`, 2021년 이후 개별 연도다. 원장과 말단 폴더의 연도는 실제 발표 연도를 유지한다.
- 개요에는 서지·출처·확인 범위를 두고, 문제·방법·평가·해석은 각 노트에 둔다. 초록만 확인했으면 본문 근거가 필요한 수치는 보류한다.
- 중요도는 선행 의존성, 방법·제어 인터페이스, 평가로 판단한다. 7개 트랙 중 하나를 주 트랙으로 고르고, 교차 주제는 태그와 합성 링크로 표현한다. 7개 트랙은 Planning and control · RL, IL, offline learning, and robot data · Manipulation, contact, tactile, and dexterity · VLA and generalist robot policies · World models, safety, uncertainty, and recovery · Locomotion, whole-body, mobile manipulation, and humanoids · Robotics-enabling 3D perception이며 `synthesis/01`–`07`과 순서가 같다.
- 저장소 안의 PDF는 사용자가 요청할 때만 내려받거나 삭제한다. arXiv 논문 본문은 아래 `arxiv` MCP 흐름으로 읽는다.
- 문헌 MCP(루트 `.mcp.json`)는 후보 발견과 원문 읽기에 쓴다. 서지·게재 상태는 위 출처 순서로 다시 확인한다.
  - `arxiv`: 검색·초록을 보고, 본문이 필요하면 `download_paper`로 받아 `read_paper`(절 단위는 `get_paper_outline`·`read_paper_section`)로 읽고 노트를 쓴다. 사본은 저장소 밖 `~/.cache/arxiv-mcp-server/`에 `<arXiv ID>.md`·`.meta.json`으로 남는다. arXiv HTML이 없어 PDF로 받으면 서버가 변환 뒤 PDF를 지운다.
  - 노트 작성이 끝났다고 판정하면 그 논문의 사본을 지운다: `rm -f ~/.cache/arxiv-mcp-server/<arXiv ID>.* ~/.cache/arxiv-mcp-server/.latex/<arXiv ID>.json`. 완료 판정은 이번 작업에 필요한 노트에 원문 위치(절·표·그림)를 붙여 썼고, 근거 수준을 올렸다면 원문 감사 원장에도 기록했을 때다. 남은 사본은 `list_papers`로 확인하고, 다시 필요하면 다시 받는다.
  - `semantic-scholar`: 인용 논문 목록(`semantic_scholar_get_paper`의 `include_citations`)과 그 논문들 안의 snippet 검색으로 후속 연구가 limitation을 이미 해결했는지 확인한다. API 키 없이도 되지만 공용 한도에 자주 걸리므로, 무료 키를 환경변수 `SEMANTIC_SCHOLAR_API_KEY`로 준다(파일에 적지 않는다).

## 저장소 관리

- 원문 감사의 분모와 검토 날짜는 당시 원장을 따른다. 날짜별 근거 파일(`work/sources/*_2026-MM-DD.json` 등)은 노트·원장이 인용하므로 고치지 않는다.
- 폴더를 옮길 때는 원장의 `folder`, `registry_meta.json`의 경로 필드, 노트가 링크하는 `research/README.md#note-checks`를 함께 확인한다.

## L1 작업: `/goal-tree`, `/blindspot`

스킬은 `../.claude/skills/`에 있다. 작업 공간 어디서 Claude Code를 시작해도 쓸 수 있고, `/skills`로 확인한다.

- `/goal-tree [init | expand <노드ID> | map <노드ID> | status]`: 최종 목표를 Tier 트리로 분해하고 말단 노드에 논문을 매핑한다. 결과는 `research/goal_tree.md`.
- `/blindspot <노드ID>`: 그 노드에서 기존 방법이 어디서, 왜 못하는지 원리 수준의 원인(challenge)까지 진단한다. 결과는 `research/blindspots/BS-XXX.md`와 `LOG.md`.
- 탐색 중 찾은 미등록 논문은 `research/candidates.md`에 두고, 블라인드 스팟의 핵심 근거가 될 때만 위 문헌 규칙으로 정식 등록한다.

## 레지스트리 검증

작업 공간 루트에서 실행한다. 스크립트는 자기 위치를 기준으로 `01_paper/`를 찾으므로 실행 위치와 무관하다. 신규 등록은 먼저 `python3 01_paper/work/scripts/register_papers.py --input <JSON>`으로 시험하고, 중복·원문·노트를 확인한 뒤 같은 명령에 `--apply`를 붙인다. 등급을 바꿀 때는 다음 순서로 파생 자료를 갱신한다. `build_reading_tiers.py`는 인자를 받지 않으며 실행하면 바로 파일을 쓴다.

```sh
python3 01_paper/work/scripts/build_reading_tiers.py
python3 01_paper/work/scripts/reconcile_registry.py --priorities-only --apply
python3 01_paper/work/scripts/build_registry_views.py --apply
```

주요 변경 전후에 원장·등급·노트·링크를 검사한다. 감사는 작업 공간 전체 Markdown의 링크를 확인하며, 원문 감사 원장이 현재 원장 해시를 가리키면 교정 반영 여부도 대조한다. 원문 교정은 따로 `python3 01_paper/work/scripts/render_source_audit.py --verify-corrections`로 점검한다.

```sh
python3 01_paper/work/scripts/test_document_maintenance.py
python3 01_paper/work/scripts/audit_repository.py
git diff --check
```
