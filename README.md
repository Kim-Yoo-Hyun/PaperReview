# PaperReview

로봇의 관측·제어·접촉·복구를 연결해 문헌을 비교하고, 연구 질문을 실제 정책 행동으로 검증한다. `research1`에는 **같은 위 칸 수납 지시에서 서랍 상태와 카메라 관측이 접근·수납에 미치는 영향**을 조사한 결과와 Docker 재현 자료를 모았다.

## 최근 실험

배치 4·5의 저장 명령 **256개를 닫힘·개방 장면 사이에 교차 재생**했다. 닫힌 장면에서 완료한 명령 95개 중 **94개가 열린 장면에서도 지지·해제를 유지**했다. 전체 닫힘 출처 128경로의 상단 점유·완료는 124/128·94/128이었다. 반대로 개방 출처 명령 128개는 닫힌 장면에서 모두 미수납으로 끝났다. 관측에 따라 선택한 행동과 물리적 실행 가능성을 구분하는 근거를 남기고 **현 서랍 진단을 마감했다.** 추가 영상 일정 탐색·본격 학습 확대는 보류한다. [최종 판단과 한계](./work/research_topics/instruction_revision/내용/README.md#drawer-conclusion) · [교차 재생 결과](./work/research_topics/instruction_revision/내용/README.md#drawer-command-cross) · [그림](./work/research_topics/instruction_revision/재현%20방법/results/2026-12-02-drawer-command-cross/drawer_command_cross.png)

| 하려는 일 | 시작점 |
|---|---|
| 측정값을 검산하거나 같은 실험 실행 | [로컬 Docker 재현](./work/research_topics/instruction_revision/재현%20방법/README.md#drawer-command-cross) |
| 다음 검토와 연구 재개 조건 확인 | [다음 작업](./TODO.md) · [종료·보류 결과](./work/research_topics/RESULTS.md) |
| 1,260편의 논문 검색 | [분야별 목록](./PAPER.md) · [태그·별칭 색인](./research/REGISTRY_INDEX.csv) |
| 정독 순서·기록·분야별 비교 | [논문 읽기](./research/README.md) · [7개 분야의 합성](./synthesis/README.md) |
| 원문 확인 범위와 등록 기준 확인 | [원문 감사](./research/SOURCE_AUDIT.md) · [등록 근거](./work/update/REGISTRY.md) · [전체 통계](./research/REGISTRY_STATS.md) |

각 논문의 첫 노트는 출처와 확인 범위를 안내한다. 읽기 등급은 CORE 50편, NEXT 454편, REFERENCE 514편, ARCHIVE 242편이다. 11월 원문 감사의 표본은 통합 전 1,252편이다. [읽기 계획](./research/READING_PLAN.md) · [연구 자료 안내](./work/README.md)
