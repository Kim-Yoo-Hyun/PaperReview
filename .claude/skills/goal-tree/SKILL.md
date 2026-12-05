---
name: goal-tree
description: 최종 연구 목표(Tier 1)를 필요 능력(Tier 2)과 구체적 기술 문제(Tier 3 이하)로 분해하고, 말단 노드에 레지스트리 논문을 매핑해 상태와 병목을 판정한다. 사용자가 목표 트리를 만들거나 확장·갱신하자고 할 때 쓴다.
disable-model-invocation: true
argument-hint: "[init | expand <노드ID> | map <노드ID> | status]"
---

# Goal Tree

결과물은 `01_paper/research/goal_tree.md` 하나에 둔다(경로는 작업 공간 루트 `01_self/` 기준). 형식은 [templates/goal_tree.md](templates/goal_tree.md)를 따른다.
트리는 한 번에 만들지 않는다. 한 층씩 제안하고, 사용자가 확정한 것만 파일에 쓴다.

## Tier 정의

- **Tier 1**: 최종 목표. 사용자가 정한다. 하나만 둔다.
- **Tier 2**: Tier 1에 반드시 필요한 능력(capability). 보통 3~6개.
- **Tier 3 이하**: 상위 능력을 이루는 기술 문제. 말단 노드에 직접 답하는 논문이 붙을 때까지 내려가고, 붙으면 멈춘다.

## 명령별 절차

### `init`
1. Tier 1 문장에서 모호한 용어를 짚는다. 성공 기준(무엇이 되면 달성인가)을 측정 가능한 형태로 사용자와 정한다.
2. `01_paper/CLAUDE.md` 문헌 절의 7개 트랙(`synthesis/01`–`07`)과 연구 설계 문서(`02_research/RESEARCH_GUIDE.md`)를 읽고 Tier 1과의 관계를 확인한다.
3. Tier 2 후보를 제안한다(아래 검증 포함). 확정 전에는 파일에 쓰지 않는다.

### `expand <노드ID>`
하위 노드 후보를 제안하고 각각을 검증한다.
- **필요성**: 이 노드가 없으면 상위 노드가 불가능한가? 아니면 제외하거나 `optional`로 표시한다.
- **MECE**: 형제 노드끼리 겹치지 않는가? 합치면 상위 노드를 빠짐없이 덮는가? 빠진 부분이 있으면 명시한다.
- **의존**: 다른 노드가 먼저 되어야 시도할 수 있는가?
- **판정 가능성**: 이 노드가 "됐다/안 됐다"를 무엇으로 판단하는가? 판단 기준이 없으면 더 쪼갠다.

### `map <노드ID>`
1. 논문 원장(`01_paper/work/sources/papers.json`), CORE/NEXT 다축 태그(`01_paper/work/sources/batches/core_next_*.yaml`), 분야별 합성(`01_paper/synthesis/`)에서 후보를 좁힌 뒤, 후보 논문의 노트만 연다. 원장의 `provenance.content_evidence`가 `ABSTRACT_CHECKED`인 논문은 `[관측]` 근거로 쓰지 않는다.
2. 논문별로 다음을 기록한다: 무엇을 해결했는가, 어떤 조건에서 검증했는가(환경·물체·로봇·horizon·sim/real·데이터 규모), 근거 위치. 논문 내용은 다시 요약하지 않고 노트와 `synthesis/`로 링크한다. 노트에 적힌 저자의 limitation·future work와 synthesis의 열린 질문은 블라인드 스팟이 아니라 신호이므로, 노드 키워드의 짝 gap 문서(`01_paper/research/gaps/NN_<키워드>_gaps.md`) 신호 표에 한 행씩 모으고 후속 연구가 해결했는지 확인한다. 같은 파일의 옮긴 서술에 이미 있는 신호는 그 앵커를 출처에 함께 적는다(형식: `01_paper/research/README.md#research-vs-synthesis`).
3. 노드마다 검증 단계를 적는다: 시뮬레이션·벤치마크 / 테스트베드 / 실물 중 어디서 판정할 수 있는가. 시뮬레이션으로 재현할 수 없는 실패(접촉 물리, 센서 노이즈, 지연 등)는 따로 표시하고 대신 보여줄 벤치마크·데이터셋 이름을 적는다. 그 실물 상관 근거·포화 정도·실행 비용은 `01_paper/synthesis/BENCHMARKS.md`에 한 행으로 기록하고(처음 필요할 때 만든다) 링크한다.
4. 노드 상태를 판정한다.
   - `solved`: 여러 논문이 재현 가능한 조건에서 해결
   - `partial`: 일부 조건에서만 해결 (어떤 조건인지 명시)
   - `open`: 해결한 논문 없음
   - `unmapped`: 레지스트리에 관련 논문이 없어 판단 불가 → 찾은 미등록 논문은 `01_paper/research/candidates.md`에 적고, 수집 항목은 `02_research/TODO.md`에 제안
5. `partial`/`open`이면서 다른 노드가 의존하는 노드는 **병목**으로 표시하고, `/blindspot` 대상 후보로 올린다. 후속 연구가 해결하지 못한 gap 신호가 있는 노드도 함께 올린다.

### `status`
노드별 상태, 병목 노드, 노드별 블라인드 스팟 수, `unmapped` 노드를 한 표로 보여준다. 파일은 수정하지 않는다.

## 규칙

- 트리 노드 ID는 바꾸지 않는다(`T2-A`, `T3-A1` …). 노드를 없앨 때는 삭제하지 말고 `dropped`와 이유를 남긴다.
- 트리 변경은 `01_paper/research/goal_tree.md` 맨 아래 변경 기록에 날짜·변경·이유를 한 줄씩 남긴다.
- 다음 행동은 트리 파일이 아니라 `02_research/TODO.md`에 둔다(CLAUDE.md 규칙).
