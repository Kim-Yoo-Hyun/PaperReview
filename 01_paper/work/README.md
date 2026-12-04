# 원장과 관리 도구

`01_paper`의 원장·근거 자료와 등록·생성·감사 도구를 둔다. 명령과 실행 순서는 [레지스트리 규칙](../CLAUDE.md#레지스트리-검증), 판정 기준과 변경 이력은 [레지스트리 변경](./update/REGISTRY.md)에 있다.

## sources

| 종류 | 파일 | 쓰는 곳 |
|---|---|---|
| 원장과 정의 | [papers.json](./sources/papers.json) · [registry.schema.json](./sources/registry.schema.json) · [registry_meta.json](./sources/registry_meta.json) | 모든 도구. `registry_meta.json`은 다축 태그 묶음·감사 원장·원장 해시를 등록한다. |
| 다축 태그·심사 묶음 | `batches/core_next_01`–`10.yaml`, `gapfill_2026_11.yaml`, `tier1_vla_humanoid.yaml`, `missing_candidates_2026.yaml` | 감사(`audit_repository.py`)와 원문 감사 보고서 |
| 감사 원장 | `batches/source_audit_2026_11.jsonl`, `coverage_titles.jsonl.gz` | [원문 감사](../research/SOURCE_AUDIT.md), [외부 목록 대비 범위](./update/EXTERNAL_COVERAGE.md) |
| 생성물 | `resources.json`, `benchmark_catalog.json`, `metric_catalog.json` | `build_registry_views.py`, `build_registry_catalogs.py`가 다시 만든다. |
| 생성기 입력 | `fulltext_*review_manifest*.json`, `note_artifact_audit_2026-09-02.json` | `reconcile_registry.py`, `audit_note_artifacts.py` |
| 날짜별 근거 | 그 밖의 `*_2026-MM-DD.json`, `robotics_trends_2026-11-18.csv` | 논문 노트·합성·조사 문서와 원장의 근거 필드가 인용한다. 새로 고치지 않는다. |

## scripts

| 역할 | 스크립트 |
|---|---|
| 등록 | `register_papers.py` (보조: `build_lit_survey.py`, `normalize_taxonomy.py`, `taxonomy.py`, `registry_schema.py`, `registry_profiles.py`) |
| 생성 | `build_reading_tiers.py`(인자 없음, 실행 즉시 기록), `reconcile_registry.py`, `build_registry_views.py`, `build_registry_catalogs.py` |
| 감사 | `audit_repository.py`, `render_source_audit.py`, `audit_note_artifacts.py`, `test_document_maintenance.py` |

`update/`에는 [레지스트리 변경](./update/REGISTRY.md), [외부 목록 대비 등록 현황](./update/EXTERNAL_COVERAGE.md), [누락 논문 등록 심사](./update/GAPFILL.md)가 있다.

일회성 이관·본문 검토·PDF 내려받기 스크립트 9개와 9월 의미 검토 로그는 2026-12-04에 정리했다. 원본은 [고정 커밋 `1c58a04`](https://github.com/Kim-Yoo-Hyun/PaperReview/tree/1c58a041a604e035beaa8e2175caa43efc008385/work/scripts)의 `work/scripts/`와 `work/sources/`에 있다. [정리 목록](./update/REGISTRY.md#layout-2026-12-04)
