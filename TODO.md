# 다음 연구 작업

**다음은 양팔 VLA 압축에서 관계 보존의 필요성을 판별하는 작은 진단이다. 논문 주제 채택·방법 효과는 아직 미확인이다.** [직접 선행 5편·후보 비교·중단 기준](./work/research_topics/bimanual_compression/내용/README.md) · [고정 공개 자료와 실행 준비 범위](./work/research_topics/bimanual_compression/재현%20방법/README.md)

서랍 설계의 추가 실험·학습 중단은 유지한다. 기존 ② 공동·독립 탐색 역시 고정 후퇴를 넘는 새 근거가 없어 보류한다. [서랍 최종 판단](./work/research_topics/instruction_revision/내용/README.md#drawer-conclusion) · [양팔 이전 결과](./work/research_topics/RESULTS.md#donor-retreat)

1. **실행 계약 확인:** `lift_pot`의 고정 SFT checkpoint 하나를 기준으로 RLinf 구현·14차원 행동 의미·정규화 키·모델 head를 확인한다. QVLA의 연속 head loader와 호환된다고 가정하지 않는다. 로컬 Dockerfile, GPU/CUDA/EGL·자산 해시, 평가 전용 명령을 만든다. 준비 3–5일 상한을 넘기면 보류한다.
2. **기본 능력:** 원래 reset에서 사전 지정 30개 시드로 FP 정책을 평가한다. 24/30 미만이면 압축 방법 개발·시드 확대를 시작하지 않는다. 이 문턱은 진행 기준이지 일반 성능 보장이 아니다.
3. **필요성 진단:** 보정과 평가를 분리하고 실제 압축의 관절 L2·각 손 TCP·상대 자세·그리퍼 오차를 측정한다. 동일 비트/자료/H/E/제어기에서 균일 PTQ, 행동 L2, 단순 가중/TCP 보정, 관계 항 추가를 비교한다. 후처리만으로 해결되는지 함께 확인한다. fake quantization 결과로 속도·VRAM 절감을 주장하지 않는다.
4. **한 번 판정:** 첫 과제에서 독립 시드의 성공 보존 차이가 남을 때만 `handover_block`과 `pick_dual_bottles`로 확장한다. 실제 커널의 비용, 배치·방향 변화와 강한 대조에서도 이득이 남아야 주제 채택을 검토한다. 단순 대조에 막히거나 기본 실패가 반복되면 중단하고 결과·재개 조건만 남긴다.

첫 실행의 GPU 점유 상한은 8시간이며 측정된 소요 시간이 아니다. 실패·시간 초과를 포함한 실제 시행 수와 준비 비용을 기록한다. 관련 없는 시드 확대·대규모 학습은 이 관문을 통과한 뒤 판단한다.

레지스트리의 남은 분류 작업은 [변경 기록](./work/update/REGISTRY.md#taxonomy-batches), 종료·보류 주제의 재개 조건은 [이전 연구 결과](./work/research_topics/RESULTS.md)에 있다.
