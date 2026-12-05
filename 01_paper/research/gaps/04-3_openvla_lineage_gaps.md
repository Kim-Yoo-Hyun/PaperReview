# OpenVLA 인용 계보 gap 신호

짝 문서(분야 정리): [04-3_openvla_lineage.md](../../synthesis/04-3_openvla_lineage.md)

맨 위 신호 표가 이 문서의 기준이다. 형식과 채우는 시점은 [research/와 synthesis/의 역할](../README.md#research-vs-synthesis) 4번에 있다.

## 신호

| 신호 | 출처 | 후속 연구 확인 | 상태 |
|---|---|---|---|

## 옮긴 절 목록

2026-12-05에 짝 문서의 열린 질문·한계·공백 절을 원문 그대로 옮겼다. 연구자 해석(`CURATION-HYPOTHESIS`)이며 재개 승인이 아니다. 그 안의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#moved-verdicts-2026-12-05)로 다시 옮기고 절 머리에 링크를 남겼다. 서술 안의 TODO·주제 index·후보 번호 참조는 고정 커밋 `1c58a04`의 [TODO](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/TODO.md)와 [연구 주제 목록](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/work/research_topics/README.md) 기준이다.

| 절 | 옮겨 온 곳 |
|---|---|
| [여러 후속이 지적한 한계](#여러-후속이-지적한-한계) | 04-3_openvla_lineage.md |
| [후속 근거가 희박한 지점](#후속-근거가-희박한-지점) | 04-3_openvla_lineage.md |

## OpenVLA 인용 계보(04-3_openvla_lineage.md)에서 옮긴 서술

### 여러 후속이 지적한 한계

| 반복되는 관찰 | 독립적으로 확인되는 근거 | 해석의 범위 |
|---|---|---|
| 한 행동의 각 차원을 순서대로 생성하면 제어 주파수와 행동 청크 길이에 비용이 붙는다. | OFT는 같은 기반 모델의 디코딩·청크·출력 손실을 나눠 비교한다. FAST는 시간 상관이 큰 신호에서 차원별 토큰화의 비용을 분석한다. π0도 자체 데이터로 원본을 학습할 때 이 제약을 기술한다. | 처리량, 한 청크의 첫 행동 지연, 실제로 관측을 다시 받는 주기는 각각 다른 지표다. 세 방법의 성공률만 모아 한 구성요소의 효과량을 추정할 수 없다. OFT 표 I·II, FAST 관련 연구 및 그림 9, π0 §II·실험 설정 참조. |
| 현재 영상만 주어지면 객체가 어디서 왔는지, 직전에 무엇을 했는지 구별하기 어렵다. | TraceVLA는 동일 데이터에서 궤적을 빼는 대조 실험을, MemoryVLA는 기억이 필요한 실물 과제와 기억 유형·검색 절제를 제공한다. | 궤적 오버레이와 기억 저장은 서로 다른 개입이다. 특히 MemoryVLA의 Mikasa-Robo 수치를 원본 OpenVLA의 실패율로 대입할 수 없다. [TraceVLA 대조군](https://arxiv.org/pdf/2412.10345#page=8) · [MemoryVLA 표 5–7](https://arxiv.org/pdf/2508.19236#page=10) |
| 한 번 생성한 행동의 품질과 후보 중 좋은 행동을 선택하는 능력은 다르다. | V-GPS는 OpenVLA의 가치 유도 유무를 같은 시뮬레이터에서 비교한다. RoboMonkey는 같은 계열 생성기에 행동 검증기를 추가해 비교한다. | 두 논문은 선택기를 평가했다. 선택기 결과를 정책 가중치에 RL을 적용한 이득으로 합산하면 안 된다. [V-GPS 표 1·2](https://raw.githubusercontent.com/mlresearch/v270/main/assets/nakamoto25a/nakamoto25a.pdf#page=8) · [RoboMonkey 표 1](https://raw.githubusercontent.com/mlresearch/v305/main/assets/kwok25a/kwok25a.pdf#page=8) |

### 후속 근거가 희박한 지점

**훈련 혼합을 언제 바꿔야 하는가.** OpenVLA가 마지막 3분의 1에서 DROID를 제거한 절차는 SpatialVLA도 명시적으로 계승했다. 두 논문과 이 표의 후속에서 동일 백본·전체 데이터 예산을 고정하고 DROID의 유지·제거·점진 감량만 바꿔 목표 로봇과 다른 로봇을 함께 비교한 실험은 확인하지 못했다. [해석] 처음부터 훈련을 나눠야 하는 비용이 한 이유일 수 있다. 공간 표현과 훈련 혼합이 함께 바뀐 모델 간 비교로는 제거 시점의 효과를 분리하기 어렵다. [OpenVLA §3.3](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=5) · [SpatialVLA 훈련 혼합](https://arxiv.org/pdf/2501.15830#page=5)

**양자화한 정책의 오류와 느린 제어의 오류를 어떻게 구분하는가.** OpenVLA는 같은 조건에서 한 행동의 실행을 기다리는 제어로 다시 측정했다. 이 방식에서는 8비트 성능이 회복된다. 최근 QuantVLA처럼 저비트 정책을 평가한 후속도 있다. 이번 15편에서는 같은 실물 로봇에서 정밀도와 제어기 대기 방식을 모두 바꿔 원본의 결과가 다른 과제에서도 재현되는지 보여 준 표를 확인하지 못했다. [해석] 이 비교에는 모델 속도뿐 아니라 로봇 제어기의 실제 대기 동작을 맞출 수 있는 장비가 필요하다. 분야 전체에 후속이 없다는 추정까지 지지하지는 않는다. [OpenVLA 표 11](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=33) · [QuantVLA, CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_QuantVLA_Scale-Calibrated_Post-Training_Quantization_for_Vision-Language-Action_Models_CVPR_2026_paper.html)
