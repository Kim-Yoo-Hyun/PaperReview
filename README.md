# PaperReview

로봇의 관측·제어·접촉·복구를 연결해 문헌을 비교하고, 연구 질문을 실제 정책 행동으로 검증한다. `research1`에서는 **위 칸에 그릇을 넣으라는 지시에서, 다른 서랍의 개방 폭을 어느 카메라에 언제 보여주면 첫 접촉과 수납 위치가 바뀌는가**를 조사한다.

## 최근 실험

첫 0.5초에 두 카메라가 좁은 아래 서랍을 본 뒤, 뒤 두 질의에서 같은 카메라를 반복할 때와 두 카메라를 번갈아 바꿀 때를 비교했다. 30초 위 칸 점유는 **외부 두 번 33/128, 손목 → 외부 24/128, 두 시야 두 번 75/128**이었다. 지지·해제까지 확인한 값은 각각 26/128·21/128·59/128이었다. 외부 반복은 그리퍼를 옮긴 위치에서도 수납을 만들었지만, 순차 교환의 모든 수납 경로를 재현하지는 못했다. [조건별 결과와 한계](./work/research_topics/instruction_revision/내용/README.md#drawer-camera-repeat) · [반복·교대 비교 그림](./work/research_topics/instruction_revision/재현%20방법/results/2026-11-30-drawer-camera-repeat/drawer_camera_repeat.png)

| 하려는 일 | 시작점 |
|---|---|
| 측정값을 검산하거나 같은 실험 실행 | [로컬 Docker 재현](./work/research_topics/instruction_revision/재현%20방법/README.md#drawer-camera-repeat) |
| 후속 실험의 대조 조건 확인 | [다음 작업](./TODO.md) |
| 1,260편의 논문 검색 | [분야별 목록](./PAPER.md) · [태그·별칭 색인](./research/REGISTRY_INDEX.csv) |
| 정독 순서·기록·분야별 비교 | [논문 읽기](./research/README.md) · [7개 분야의 합성](./synthesis/README.md) |
| 원문 확인 범위와 등록 기준 확인 | [원문 감사](./research/SOURCE_AUDIT.md) · [등록 근거](./work/update/REGISTRY.md) · [전체 통계](./research/REGISTRY_STATS.md) |

각 논문의 첫 노트는 출처와 확인 범위를 안내한다. 읽기 등급은 CORE 50편, NEXT 454편, REFERENCE 514편, ARCHIVE 242편이다. 11월 원문 감사의 표본은 통합 전 1,252편이다. [읽기 계획](./research/READING_PLAN.md) · [연구 자료 안내](./work/README.md)
