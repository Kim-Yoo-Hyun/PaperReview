# PaperReview

로봇의 관측·제어·접촉·복구를 연결해 문헌을 비교하고, 연구 질문을 실제 정책 행동으로 검증한다. `research1`에서는 **위 칸에 그릇을 넣으라는 지시에서, 다른 서랍의 개방 폭을 어느 카메라에 언제 보여주면 첫 접촉과 수납 위치가 바뀌는가**를 조사한다.

## 최근 실험

공식 배치 4·5에서 영상 교환 없이 기본 수납 능력 **160경로**를 검증했다. 원래 시작 상태의 30초 위 칸 점유·지지·해제는 **32/32·26/32**, 물체 보정과 팔 복귀를 유지하고 서랍을 닫은 상태는 **125/128·95/128**이었다. 상단에 넣는 행동은 가능했지만 배치·위치·모델 실행별 사전 기준은 모두 통과하지 못했다. 특히 배치 5는 원래 상태에서도 놓은 그릇에 다시 접촉하며 완료율이 달라졌다. 영상 일정과 학습 확대는 보류하고, 저장 명령의 교차 재생으로 새 장면의 물리적 수납 가능 범위를 마무리한다. [기본 능력과 해석 범위](./work/research_topics/instruction_revision/내용/README.md#drawer-basic-control) · [결과 그림](./work/research_topics/instruction_revision/재현%20방법/results/2026-12-02-drawer-basic-control/drawer_basic_control.png)

| 하려는 일 | 시작점 |
|---|---|
| 측정값을 검산하거나 같은 실험 실행 | [로컬 Docker 재현](./work/research_topics/instruction_revision/재현%20방법/README.md#drawer-basic-control) |
| 후속 실험의 대조 조건 확인 | [다음 작업](./TODO.md) |
| 1,260편의 논문 검색 | [분야별 목록](./PAPER.md) · [태그·별칭 색인](./research/REGISTRY_INDEX.csv) |
| 정독 순서·기록·분야별 비교 | [논문 읽기](./research/README.md) · [7개 분야의 합성](./synthesis/README.md) |
| 원문 확인 범위와 등록 기준 확인 | [원문 감사](./research/SOURCE_AUDIT.md) · [등록 근거](./work/update/REGISTRY.md) · [전체 통계](./research/REGISTRY_STATS.md) |

각 논문의 첫 노트는 출처와 확인 범위를 안내한다. 읽기 등급은 CORE 50편, NEXT 454편, REFERENCE 514편, ARCHIVE 242편이다. 11월 원문 감사의 표본은 통합 전 1,252편이다. [읽기 계획](./research/READING_PLAN.md) · [연구 자료 안내](./work/README.md)
