# 연구 주제

<a id="candidate-priority"></a>
<a id="masters-publication-comparison"></a>

현재 질문은 **같은 위 칸 수납 지시에서 어느 카메라에 언제 서랍 폭을 보여주면 접근과 수납이 달라지는가**이다. 배치 4·5의 기본 능력 대조 160경로에서 원래 상태의 30초 점유·지지·해제는 32/32·26/32, 준비된 닫힌 상태는 125/128·95/128이었다. 상단 수납은 가능하지만 모든 배치·위치·모델 실행의 사전 기준을 통과하지 못했다. 영상 일정·학습 확대를 보류하고, 기존 명령을 닫힘·개방 장면 사이에 교차 재생해 물리적 가능 범위와 진단의 한계를 마무리한다.

| 필요한 자료 | 문서 |
|---|---|
| 무엇을 측정했고 어디까지 해석할 수 있는가 | [새 배치에서 고정 일정 검증](./instruction_revision/내용/README.md#drawer-heldout-timing) · [손목 단서의 앞·뒤 배치](./instruction_revision/내용/README.md#drawer-wrist-timing) · [앞 구간의 손목 단서](./instruction_revision/내용/README.md#drawer-camera-prefix) · [같은 카메라 반복·교대](./instruction_revision/내용/README.md#drawer-camera-repeat) · [공통 앞 구간과 두 장의 수납 성과](./instruction_revision/내용/README.md#drawer-camera-placement) · [두 시야의 동시·순차 교환](./instruction_revision/내용/README.md#drawer-camera-order) · [카메라별 단독 교환](./instruction_revision/내용/README.md#drawer-camera-window) · [그리퍼 출발 위치](./instruction_revision/내용/README.md#drawer-gripper-position) · [그릇 위치](./instruction_revision/내용/README.md#drawer-bowl-position) · [영상 교환 시점](./instruction_revision/내용/README.md#drawer-view-window-layout3) · [실제 개방 폭](./instruction_revision/내용/README.md#drawer-width) |
| 어떻게 출발 상태와 저장 명령을 재생하는가 | [로컬 Docker 재현](./instruction_revision/재현%20방법/README.md) |
| 다음에 고정하거나 바꿀 변수 | [다음 작업](../../TODO.md) |
| 이전 후보의 결과와 재개 조건 | [종료·보류 결과](./RESULTS.md) |

최신 측정은 [원래 상태와 준비 상태의 기본 수납 대조](./instruction_revision/내용/README.md#drawer-basic-control)다. 제약 갱신기 학습은 보류 중이다. 체크포인트 하나와 두 배치의 진단이며 학습 자료에서 제외된 배치라는 뜻은 아니다. 두 카메라 입력은 항상 유지했다.
