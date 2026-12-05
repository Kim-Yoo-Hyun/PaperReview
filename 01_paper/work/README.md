# 원장과 관리 도구

`01_paper`의 원장·근거 자료와 등록·생성·감사 도구를 둔다. 명령과 실행 순서는 [레지스트리 규칙](../CLAUDE.md#레지스트리-검증), 구조 변경·정리한 파일의 복원 경로·판정 기준은 [01_paper 변경 기록](./REGISTRY.md)에 있다.

## sources

| 종류 | 파일 | 쓰는 곳 |
|---|---|---|
| 원장과 정의 | [papers.json](./sources/papers.json) · [registry.schema.json](./sources/registry.schema.json) · [registry_meta.json](./sources/registry_meta.json) | 모든 도구. `registry_meta.json`은 다축 태그 묶음·감사 원장·원장 해시를 등록한다. |
| 다축 태그·심사 묶음 | `batches/core_next_01`–`10.yaml`, `gapfill_2026_11.yaml`, `tier1_vla_humanoid.yaml`, `missing_candidates_2026.yaml` | 감사(`audit_repository.py`) |
| 감사 원장 | `batches/source_audit_2026_11.jsonl`, `coverage_titles.jsonl.gz` | `render_source_audit.py`(`--paper <ID>`, `--markdown`), `audit_repository.py` |
| 생성물 | `resources.json`, `benchmark_catalog.json`, `metric_catalog.json` | `build_registry_views.py`, `build_registry_catalogs.py`가 다시 만든다. |
| 생성기 입력 | `fulltext_*review_manifest*.json`, `note_artifact_audit_2026-09-02.json` | `reconcile_registry.py`, `audit_note_artifacts.py` |
| 날짜별 근거 | 그 밖의 `*_2026-MM-DD.json`, `robotics_trends_2026-11-18.csv` | 논문 노트·합성·조사 문서와 원장의 근거 필드가 인용한다. 새로 고치지 않는다. |

## scripts

| 역할 | 스크립트 |
|---|---|
| 등록 | `register_papers.py` (보조: `build_lit_survey.py`, `normalize_taxonomy.py`, `taxonomy.py`, `registry_schema.py`, `registry_profiles.py`) |
| 생성 | `build_reading_tiers.py`(인자 없음, 실행 즉시 기록), `reconcile_registry.py`, `build_registry_views.py`, `build_registry_catalogs.py` |
| 감사 | `audit_repository.py`, `render_source_audit.py`, `audit_note_artifacts.py`, `test_document_maintenance.py` |
