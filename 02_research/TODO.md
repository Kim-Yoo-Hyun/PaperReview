# 다음 연구 작업

구체적인 다음 행동만 날짜와 함께 둔다. 층별 절차는 [공통 규칙](../CLAUDE.md#연구-3층-지도), 토픽·연구 목록은 [연구 작업 공간](./README.md)에 있다. 재설정 전 TODO는 [고정 커밋](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/TODO.md)에 있다.

## 지금 (2026-12-05)

- [ ] 연구 우선순위를 정한다(사용자). 그 다음 `/goal-tree init`으로 Tier 1 문장과 측정 가능한 성공 기준을 확정한다.
- [ ] 병목 노드 하나에 첫 `/blindspot`을 돌린다.

## 조건이 되면

| 조건 | 할 일 |
|---|---|
| 첫 블라인드 스팟이 끝난 뒤 | quality gate 7개 항목이 탐색을 막을 만큼 무거운지 다시 평가한다. |
| 첫 smoke test 직전 | `run_meta.json`을 쓰는 작은 Docker 래퍼를 `smoke/`에 만든다. |
| 첫 rN의 P0 | 후보 벤치마크만 `01_paper/work/sources/benchmark_catalog.json`에 실물 상관 근거·포화 정도·RTX 5090 비용을 기록한다. LIBERO는 sanity check로만 쓴다. |
| P3 진입 전 | 시뮬레이션 → 테스트베드 → 실물의 진입 조건을 정한다. 근거 후보: SIMPLER(`pr-0941`) MMRV·상관, AutoEval(`pr-1025`) 하드웨어 표류, RTC(`pr-1002`) 실제 지연, STEP(`pr-1027`) 순차 검정. `ABSTRACT_CHECKED` 논문은 본문을 확인한 뒤 쓴다. |

## 아카이브 유지

- RA-L 촉각 삽입(`pr-1254`)은 공개 본문이 없어 다축 분류가 남았다. PDF를 확보하면 분류한다. [레지스트리 변경](../01_paper/work/update/REGISTRY.md#taxonomy-batches)
- `pr-1045`(LIBERO-Plus): 원장 제목과 현재 arXiv 제목("In-depth Robustness Analysis of Vision-Language-Action Models")이 다르다. 판본을 확인하고 원장·노트를 함께 고친다.
- `pr-1199`(AC2-VLA): 코드 저장소가 404인데 원장은 공개로 기록한다. `pr-1197`도 코드 공개 여부가 출처마다 다르다. 원문 감사 원장으로 다시 확인한다.
