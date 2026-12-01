# 연구 주제

<a id="candidate-priority"></a>
<a id="masters-publication-comparison"></a>

현재 질문은 **같은 위 칸 수납 지시에서 어느 카메라에 언제 서랍 폭을 보여주면 접근과 수납이 달라지는가**이다. 일정 선택에 쓰지 않은 배치 4·5의 640경로에서 뒤 손목만의 30초 위 칸 점유는 37/128, 지지·해제는 32/128이었다. 실제 폭 영상 대비 개선은 두 배치·두 모델 실행 모두에 남았지만, 전체 두 시야의 점유 4회·지지·해제 7회를 잃었다. 다음은 이 새 장면에서 정책의 기본 수납 능력을 확인하는 대조다.

| 필요한 자료 | 문서 |
|---|---|
| 무엇을 측정했고 어디까지 해석할 수 있는가 | [새 배치에서 고정 일정 검증](./instruction_revision/내용/README.md#drawer-heldout-timing) · [손목 단서의 앞·뒤 배치](./instruction_revision/내용/README.md#drawer-wrist-timing) · [앞 구간의 손목 단서](./instruction_revision/내용/README.md#drawer-camera-prefix) · [같은 카메라 반복·교대](./instruction_revision/내용/README.md#drawer-camera-repeat) · [공통 앞 구간과 두 장의 수납 성과](./instruction_revision/내용/README.md#drawer-camera-placement) · [두 시야의 동시·순차 교환](./instruction_revision/내용/README.md#drawer-camera-order) · [카메라별 단독 교환](./instruction_revision/내용/README.md#drawer-camera-window) · [그리퍼 출발 위치](./instruction_revision/내용/README.md#drawer-gripper-position) · [그릇 위치](./instruction_revision/내용/README.md#drawer-bowl-position) · [영상 교환 시점](./instruction_revision/내용/README.md#drawer-view-window-layout3) · [실제 개방 폭](./instruction_revision/내용/README.md#drawer-width) |
| 어떻게 출발 상태와 저장 명령을 재생하는가 | [로컬 Docker 재현](./instruction_revision/재현%20방법/README.md) |
| 다음에 고정하거나 바꿀 변수 | [다음 작업](../../TODO.md) |
| 이전 후보의 결과와 재개 조건 | [종료·보류 결과](./RESULTS.md) |

제약 갱신기 학습은 보류 중이다. 최신 비교는 충돌을 피하도록 그릇·접시 위치를 보정한 배치 두 개와 체크포인트 하나다. 학습 자료에서 제외된 배치라는 뜻은 아니며, 두 카메라 입력은 항상 유지했다.
