# Goal Tree

마지막 갱신: 2026-12-24

## T1. 공개된 강한 VLA가 휴머노이드(G1) 이동 조작에서 실패하는 원인을 밝히고, 원인에 맞는 단순한 방법으로 고친다

상태: 확정(2026-12-24 사용자 결정)

질문: 공개된 강한 VLA는 휴머노이드(G1) 이동 조작에서 어디서, 왜 실패하는가? 그 원인은 WAM에서도 나타나는가?

문장: 물체 배치가 바뀌는 장면(SIMPLE L2)을 중심으로 VLA가 어디서 실패하는지 재고, 그중 하나의 원인을 실험으로 확인한 뒤, 그 원인에서 나온 단순한 방법으로 고친다. 같은 원인이 WAM에서도 나타나는지는 원인을 찾은 뒤에 본다.

성공 기준 (수치는 1단계 뒤, 본 결과를 보기 전에 정한다. 단계는 [진행 순서](../../CLAUDE.md#진행-순서)):
1. 반복: 새 장면에서도 같은 단계에서 막히는 실패가 1개 이상 있다.
2. 원인: 원인 한 문장이 반증 실험을 통과하고 경쟁 설명은 기각된다.
3. 고침: 그 실패가 줄고, 더 단순한 대안보다 낫고, 다른 과제가 나빠지지 않는다.
4. 범위: 다른 과제·모델·벤치마크에서 유지된다. 벤치마크는 Humanoid World(VLA와 WAM)로 확인한다.

벤치마크: 주 [SIMPLE](../synthesis/BENCHMARKS.md#bm-simple), 6단계 확인 [Humanoid World](../synthesis/BENCHMARKS.md#bm-humanoidworld). 고른 과정은 [조사 표](../synthesis/BENCHMARKS.md#main-benchmark-2026-12-24)에 있다.

관련 트랙: 01·02·03·04·06·07. 05(World models)는 WAM을 보는 6단계에서만 쓴다.

지금 범위에서 뺀 것(2026-12-24 사용자 결정): agentic 정책, IL·RL 짝 비교, RoboTwin 2.0.

노드의 대표 논문 표와 상태는 그 단계를 시작할 때 `/goal-tree`로 채운다. 지금은 모두 `unmapped`다.

### T2-G. 점수를 믿을 수 있다
- T3-G1 공개 점수 재현
- T3-G2 판정·물리 오류 분리
- T3-G3 학습 없는 기준선

### T2-H. 어디서 실패하는지 말할 수 있다 (의존: G)
- T3-H1 처음 막힌 단계 — [BS-004](./blindspots/BS-004.md)(motivation)
- T3-H2 VLA끼리 공통인가 — [BS-004](./blindspots/BS-004.md)(motivation)
- T3-H3 IL·RL 짝 비교 (지금 범위 밖)

### T2-I. 왜 실패하는지 가른다 (의존: H. 결과를 보고 하나만 연다)
- T3-I1 지시·위치·겉모습 인식
- T3-I2 접촉·정밀 실행
- T3-I3 기억·단계 전환·실패 인식
- T3-I4 지연·실행 경로

### T2-J. 고치고 유지한다 (의존: I)
- T3-J1 원인에서 나온 변경 하나
- T3-J2 부작용과 적용 범위
- T3-J3 같은 원인이 WAM에서도 나타나는가 (Humanoid World)

---

## 이전 트리 (2026-12-24 덮어 둠)

옛 T1과 T2-A~F다. 노드 ID, 상태, 병목 표시는 덮어 둘 때 그대로 두고, 새 작업에는 쓰지 않는다.
- 다시 쓸 근거: A1·A2·E1은 I1, B1·B2는 I4, C2는 G1, D1은 H3, D2는 G2에서 쓴다.
- 다시 볼 조건: 확인된 원인이 모델 크기나 로봇 위 적응을 가리킬 때.

### 옛 T1. 작은 VLA가 대형 VLA와 같은 성공률을 내고, 작아서 가능한 로봇 위 적응을 세 embodiment에서 보인다

상태: 확정(2026-12-05). 성공 기준의 수치는 작업값이며, 결과를 보며 조정한다(조정은 변경 기록에 남긴다).
방향 결정 보류(2026-12-23 사용자 결정): 문장과 성공 기준은 그대로 두고, 기준 5를 다시 정의하거나 방향을 바꾸는 결정을 미룬다.
- 이유: 표본당 계산을 5배로 늘린 실험이 오르지 않았고(시드 1개), LIBERO-Plus Robot 범주의 하락은 저수준 제어가 아니라 바뀐 시작 자세에서 왔다. 시작 자세에 약하다는 것은 이미 여러 번 보고됐다. 주 진단 BS-003의 단계 R 판정도 아직이다. 근거는 [LOG](./blindspots/LOG.md)의 2026-12-23 행에 있다.
- 다시 볼 조건: BS-003 단계 R의 최종 판정이 나와 주 진단의 다음을 정할 때, 또는 공식 규모의 GRPO를 돌릴 자원이 생겨 [t03](../../02_research/00_topics/t03/README.md)을 다시 열 때.
- 2026-12-23: 단계 R 최종 판정이 나왔다((나) 지지, [BS-003 §7](./blindspots/BS-003.md#7-존재-확인-실험--실패가-실제로-있는가)). 주 진단의 다음을 아직 정하지 않아 보류를 유지한다(사용자 결정).
- 2026-12-24: 보류를 끝냈다. 방향을 바꾸고 이 트리를 덮어 두었다(사용자 결정, [LOG](./blindspots/LOG.md)).

문장: 소비자 GPU 한 장으로 학습하고 실시간 제어 주기로 실행되는 작은 VLA 정책이, manipulator·mobile manipulator·Unitree G1(하체는 RL 전신 제어기 허용)의 조작과 이동 조작 과제에서 같은 데이터로 학습한 대형 VLA와 동등한 성공률을 낸다. 그리고 배포 중 자신의 경험으로 정책을 갱신해(로봇 위 적응), 같은 GPU·상호작용 예산으로는 대형 VLA가 얻기 어려운 성능 향상을 보인다.

사용자 초안(2026-12-05): "한정된 리소스로 학습/추론/변형할 수 있는 경량 VLA가 제어(RL)와 시각(3D/4D) 정보를 action 생성에 통합하여 다양한 조작/보행/통합 작업에서 대형 VLA와 유사하거나, 그에 준하는 성공률을 실시간 제어 주기로 달성하고, 여러 embodiment(manipulator, mobile manipulator, g1)로 옮길 수 있다. (경량화를 목적이 아닌, 작아서 가능해지는 것을 여는 수단으로 활용할 것)"

초안의 RL과 3D/4D는 방법·입력의 선택이라 이 문장에서 빼고 Tier 2에서 다룬다. 물체 6D 자세도 Tier 2에 넣는다(사용자 결정 2026-12-05).

성공 기준 (작업값, 시뮬레이션·벤치마크에서 판정):
1. 동등성: RoboTwin 2.0 Hard 과제 부분집합(20과제 이상, 과제당 100회)과 LIBERO-PRO/Plus에서, 같은 미세조정 데이터로 학습한 기준 대형 VLA와의 성공률 차이의 90% 신뢰구간이 ±5%p 안에 든다(TOST, 시드 5개, 마지막 체크포인트 고정). 기준 대형 VLA는 π0.5(RTX 5090에서 LoRA로 직접 학습하고, 공개 체크포인트 재평가로 학습 상태를 확인)이고 G1에서는 GR00T N1.6이다. LIBERO 표준 평균은 포화되어 판정에 쓰지 않는다. 벤치마크 행은 [BENCHMARKS.md](../synthesis/BENCHMARKS.md)에 있다.
2. 자원: 정책 전체가 1B 파라미터 이하(G1 WBC 제외), 추론 peak 메모리 8 GB 이하, 오프라인 학습 peak 28 GB 이하, 적응 중 추론과 학습을 함께 돌릴 때의 합계 peak 30 GB 이하다. 공개 사전학습 체크포인트에서 출발해 미세조정과 적응을 합쳐 RTX 5090 한 장에서 200 GPU-시간 안에 끝난다. 사전학습 비용은 따로 적는다.
3. 실시간: RTX 5090에서, 적응 중 같은 GPU에서 학습이 함께 돌 때도 관측 갱신 주기 10 Hz 이상, 접촉·외란 뒤 첫 수정 명령까지의 지연 p95 100 ms 이하를 유지한다. 하위 제어기 주기는 따로 보고한다.
4. 전이: 세 embodiment 각각에서 과제당 시연 50개 이하와 과제당 미세조정 8 GPU-시간 이하로 기준 1을 만족하고, 절대 성공률을 함께 보고한다. G1 하체는 RL 전신 제어기(WBC)가 맡을 수 있고, 그 제어기는 정책 크기·자원 계산에 넣지 않되 이름과 판본을 보고한다.
5. 로봇 위 적응(작아서 열리는 것): 배포 중 수집한 자기 경험만으로 RTX 5090 한 장에서 정책을 갱신해, 과제당 상호작용 72,000 step(10 Hz로 2시간 분량) 안에 다음을 모두 만족한다.
   - embodiment당 적응 과제 4개의 합산 성공률이 20%p 이상 오르고, 적응 전 성공률의 절반 이하로 떨어진 과제가 없다.
   - 적응하지 않은 held-out 2과제의 하락이 5%p 이하다(비열등).
   - 같은 GPU·상호작용·시연 예산으로 갱신한 대형 VLA(LoRA 또는 잔차)보다 적응 후 성공률이 높거나(p<0.05), 목표 성공률 도달 상호작용이 절반 이하다.
   - 적응 전·중간·끝에 과제당 100회 평가하고, 평가 rollout은 학습에 쓰지 않는다. 적응 실행은 시드 5개다.

실물 확인: 위 기준을 시뮬레이션에서 확보한 뒤 L3 P3에서 과제·시행 수, 사람 개입·리셋 기준, 통신 지연과 G1 탑재 실행 여부를 정한다([검증 단계](../../CLAUDE.md#검증-단계-시뮬레이션-우선-실물-로봇은-마지막)).

관련 트랙: VLA and generalist robot policies(`synthesis/04`, 하위 조사 `04-1`·`04-2`·`04-3`) · RL, IL, offline learning, and robot data(`02`) · Locomotion, whole-body, mobile manipulation, and humanoids(`06`) · Robotics-enabling 3D perception(`07`) · Manipulation, contact, tactile, and dexterity(`03`) · Planning and control(`01`, 실시간 주기와 하위 제어기 경계만). 제외: World models, safety, uncertainty, and recovery(`05`).

근거: 2026-12-05 관련 트랙 synthesis 점검과 최신 문헌 조사. gap 신호는 각 트랙의 `gaps/` 신호 표, 미등록 후속은 [candidates.md](./candidates.md)에 있다.

형제 관계: T2-A–D는 T1의 네 측면(같은 기체에서의 품질, 실행 시간, 기체 전환 비용, 배포 후 개선)이다. 자원 상한(기준 2)은 노드가 아니라 모든 노드에 걸리는 제약이다. 기준선·벤치마크 확보는 능력이 아니라 준비 작업이라 `02_research/TODO.md`와 L3 P0에 둔다. T2-E·F는 A·C·D를 돕는 입력이라 엄밀한 MECE 밖에 있어 `optional`로 둔다(사용자 결정 2026-12-05). 초안의 "제어(RL)"는 RL 후학습·적응(T2-D)과 RL 하위 제어기와의 행동 경계(T2-C)로 나눴다.

### T2-A. 같은 데이터로 학습한 소형 정책이 대형과 동등한 행동 품질을 낸다
필요성: 성공 기준 1. 이것이 없으면 작은 모델을 쓰는 대가가 성능 손실이 되어, 로봇 위 적응의 이점을 따질 출발점이 사라진다.
의존: 없음
판정 기준: 성공 기준 1

#### T3-A1. 1B 이하 백본에서 지시가 바뀌면 행동이 바뀐다(언어 조건화 보존)
의존: 없음 — 원인(VLM 초기화)을 T3-A3과 공유한다.
판정: 같은 장면의 반사실 지시쌍에서 지시 따르기율을 성공률과 따로 재고, 기준 대형과의 차이가 TOST ±5%p 안에 든다.
상태: partial — 지시 무시의 원인(기울기 경로)과 측정법은 π0 계열 3B급에만 있고, 1B 미만은 실패 관측만 있다.
검증 단계: 시뮬레이션·벤치마크([LIBERO-PRO](../synthesis/BENCHMARKS.md#bm-libero-pro) 지시 교란, [LIBERO-Plus](../synthesis/BENCHMARKS.md#bm-libero-plus) 언어 축, VLA-Arena 지시 대조) — 시뮬레이션 재현 불가 요인: 없음 → 대체 벤치마크: 없음
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0746 | VLM 초기화 없는 π0-small과 지시 따르기 비교 | 실물 다과제, 크기와 VLM 초기화가 함께 바뀜 | [노트](../2025/RSS/2025_RSS_pi0-A-Vision-Language-Action-Flow-Model-for-General-Robot/04_evaluation.md) 7쪽 §VI, 9쪽 그림 9 |
| pr-0117 | 행동 전문가에서 VLM으로 가는 기울기를 막아 지시 무시를 줄임 | π0 계열 백본, 실물·LIBERO | [노트](../2025/NeurIPS/2025_NeurIPS_Knowledge-Insulating-Vision-Language-Action-Models-Train-F/04_evaluation.md) 5쪽 그림 2, 9쪽 그림 4b |
| pr-0268 | (실패 관측) 422M/740M/1.3B 중 작을수록 지시 오해·위치 오류, 실물 평균 23.3/77.4/94.0% | Franka 실물 5과제 | [노트](../2025/RA-L/2025_RA-L_TinyVLA-Towards-Fast-Data-Efficient-Vision-Language-Action/04_evaluation.md) 7쪽 그림 10, §V-A |
| pr-0814 | 올바른 지시와 틀린 지시를 대조하는 언어 접지 진단 | 시뮬레이션, OpenVLA·π0 계열 | [노트](../2026/ICML/2026_ICML_VLA-Arena-An-Open-Source-Framework-for-Benchmarking-Vision/04_evaluation.md) 8쪽 §4.3 |

현재 최고 수준: π0 계열 3B급에서는 기울기 경로를 막으면 지시 따르기가 나아지고, 1B 미만에서는 작은 모델일수록 지시 오해가 는다는 관측만 있다 [관측].
2026-12-05 추가 [외부]: 지시 무시는 크기와 무관하게도 관측된다. RoboTwin 2.0 기반 진단에서 체크포인트 10개가 같은 초기 상태의 목표 재지정 1,000건 중 3.9%에서만 모든 지시를 따라, 지시를 보지 않는 선택기(16%)보다 낮았다([arXiv:2611.27305](https://arxiv.org/abs/2611.27305), 초록). LIBERO-Plus의 지시 문자열만 바꿔도 SmolVLA 두 모델은 최대 51.7%p 변했다([arXiv:2611.38676](https://arxiv.org/abs/2611.38676), 초록).
블라인드 스팟: 없음
병목: 예 — T2-C·T2-D가 의존

#### T3-A2. 교란·Hard 설정에서 소형의 하락폭이 대형보다 크지 않다
의존: 없음 — T3-A3의 영향을 받고, 벤치마크 확보(준비 작업)가 먼저다.
판정: [RoboTwin 2.0](../synthesis/BENCHMARKS.md#bm-robotwin2) Hard 20과제 이상과 [LIBERO-PRO](../synthesis/BENCHMARKS.md#bm-libero-pro) 위치·물체 교란에서, 무교란 대비 하락폭의 소형–대형 차이를 TOST로 판정한다.
상태: open — 1B 미만 VLA를 교란 평가에서 대형과 같은 데이터로 비교한 결과가 레지스트리에 없다.
검증 단계: 시뮬레이션·벤치마크([RoboTwin 2.0](../synthesis/BENCHMARKS.md#bm-robotwin2) Hard, [LIBERO-PRO](../synthesis/BENCHMARKS.md#bm-libero-pro), [LIBERO-Plus](../synthesis/BENCHMARKS.md#bm-libero-plus)) — 시뮬레이션 재현 불가 요인: 실물 조명·센서 잡음 → 대체 벤치마크: [Colosseum V2](../synthesis/BENCHMARKS.md#bm-colosseum-v2)(실물 대조가 단팔 ACT 한 정책뿐), [SimplerEnv](../synthesis/BENCHMARKS.md#bm-simplerenv)(실물 순위 상관 보조)
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-1054 | 위치·과제 교란에서 공식 체크포인트의 큰 하락을 드러냄 | LIBERO 4개 과제군, OpenVLA·π0·π0.5, 과제당 50회 | [노트](../2025/arXiv/2025_arXiv_LIBERO-PRO-Towards-Robust-and-Fair-Evaluation-of-Vision-La/04_evaluation.md) PDF 7–8쪽 |
| pr-0158 | 도메인 랜덤화 사전학습 대조 | 양팔 시뮬레이션, RDT·π0를 32과제 9,600궤적으로 사전학습 | [노트](../2026/ICML/2026_ICML_RoboTwin-2.0-A-Scalable-Data-Generator-and-Benchmark-with/04_evaluation.md) 8–9쪽 |
| pr-1055 | 교란별 시뮬레이션–실물 대응 측정(R² 0.49) | 실물은 단팔 ACT 5과제×7조건 | [노트](../2026/RA-L/2026_RA-L_Colosseum-V2-Benchmarking-Generalization-for-Vision-Langua/04_evaluation.md) PDF 5·7쪽 |
| pr-1045 (초록 확인) | 단계적 교란 강건성 벤치마크 | LIBERO 시뮬레이션 | [노트](../2026/CVPR/2026_CVPR_LIBERO-Plus-A-Progressive-Robustness-Benchmark-for-Visual/01_overview.md) |

현재 최고 수준: 공식 체크포인트(OpenVLA·π0·π0.5)도 LIBERO-PRO 교란에서 크게 떨어지고 하락폭은 모델·교란·과제군마다 다르며, 1B 미만 모델은 이 비교에 없다(PDF 8쪽 모델 목록) [관측].
2026-12-05 추가 [외부]: 0.21B 모델이 LIBERO-PRO 0.72로 기존 최고 0.53을 넘었다고 보고한다([arXiv:2611.23517](https://arxiv.org/abs/2611.23517), 초록). 2B–552B 백본을 같은 설정으로 비교한 결과에서는 552B가 LIBERO-PRO 45.1%, 작은 백본은 31.3% 이하였다([arXiv:2611.21607](https://arxiv.org/abs/2611.21607), 초록). 두 결과는 데이터·증강이 달라 서로 비교하지 않는다.
블라인드 스팟: 없음
병목: 예 — T2-C가 기준 1 판정을 재사용

#### T3-A3. 사전학습 규모·VLM 초기화가 달라도 같은 미세조정 데이터에서 동등하다
의존: 없음 — T3-A1·A2의 원인 축이다.
판정: 사전학습 데이터 계열(대상 기체 포함 여부)을 고정한 대조에서 분포 내 성공률을 TOST로 판정하고, 사전학습 비용은 따로 보고한다.
상태: partial — 대상 기체 계열 사전학습을 가진 소형이 좁은 실물 과제에서만 대형을 앞선다.
검증 단계: 시뮬레이션·벤치마크([RoboTwin 2.0](../synthesis/BENCHMARKS.md#bm-robotwin2), [LIBERO-PRO](../synthesis/BENCHMARKS.md#bm-libero-pro)) — 시뮬레이션 재현 불가 요인: 없음 → 대체 벤치마크: 없음
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0915 | 0.45B가 π0(3.5B)를 앞섬(78.3% 대 61.7%), 사전학습을 빼면 51.7% | SO100 실물 3과제 | [노트](../2025/arXiv/2025_arXiv_SmolVLA-A-Vision-Language-Action-Model-for-Affordable-and/04_evaluation.md) 11쪽 표 3 |
| pr-0746 | 같은 사전학습 데이터에서 VLM 초기화 없는 π0-small 대조 | 실물 기본 평가 | [노트](../2025/RSS/2025_RSS_pi0-A-Vision-Language-Action-Flow-Model-for-General-Robot/04_evaluation.md) 8쪽 그림 7 |
| pr-0886 | 같은 RL 생성 데이터로 미세조정한 Octo 50/80 대 OpenVLA 73/80 | 실물 커넥터 삽입 | [노트](../2025/RSS/2025_RSS_RLDG-Robotic-Generalist-Policy-Distillation-via-Reinforcem/04_evaluation.md) 8쪽 §4.3 |
| pr-0268 | 로봇 사전학습 없이 VLM 사전학습만으로 적응 | 실물 단팔·양팔 | [노트](../2025/RA-L/2025_RA-L_TinyVLA-Towards-Fast-Data-Efficient-Vision-Language-Action/04_evaluation.md) 5쪽 |

현재 최고 수준: 0.45B SmolVLA가 π0를 앞선 비교는 같은 기체 계열 커뮤니티 데이터 사전학습에 기대며, 사전학습을 빼면 π0보다 낮다 [관측]. 사전학습을 고정하고 크기만 바꾼 비교는 레지스트리에 없다.
2026-12-05 추가 [외부]: 한 요인씩 바꾼 ablation에서 학습 동역학이 구조·과제 설정보다 큰 요인(Δ≈54–94%)이었고, 작은 백본으로 LIBERO 평균 98.6%를 냈다([arXiv:2602.18224](https://arxiv.org/abs/2602.18224), NeurIPS 2026, 초록). [추론] 학습 동역학을 맞추지 않은 크기 비교는 크기 효과로 읽을 수 없다.
블라인드 스팟: 없음
병목: 예 — T2-C가 의존

#### T3-A4. 작은 용량에서 정밀하고 다봉인 행동 분포를 보존한다
의존: 없음 — 생성 지연으로 T2-B와 맞물린다.
판정: 같은 백본에서 행동 생성 방식만 바꿨을 때 정밀 과제 성공률과 행동 다양성을 비교한다.
상태: partial — 생성 방식의 통제 비교는 3B–7B에서만 있고, 0.45B 절제는 포화된 LIBERO에서만 했다.
검증 단계: 시뮬레이션·벤치마크([RoboTwin 2.0](../synthesis/BENCHMARKS.md#bm-robotwin2) Hard 양팔 정밀 과제) — 시뮬레이션 재현 불가 요인: 접촉 정밀도 → 대체 벤치마크: 없음(테스트베드에서 확인)
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0750 | 병렬 디코딩·행동 청크·L1 회귀 조합으로 LIBERO-Long 53.7→90.7% | 7B, LIBERO·ALOHA | [노트](../2025/RSS/2025_RSS_Fine-Tuning-Vision-Language-Action-Models-Optimizing-Speed/04_evaluation.md) 5–6쪽 표 I·II |
| pr-0749 | FAST 토큰화 자기회귀와 flow matching π0 비교 | 3B, 1초 청크 생성 π0-FAST 약 750 ms 대 π0 약 100 ms(RTX 4090) | [노트](../2025/RSS/2025_RSS_FAST-Efficient-Action-Tokenization-for-Vision-Language-Act/04_evaluation.md) 9쪽 |
| pr-0915 | 행동 전문가 폭·cross-attention 절제 | 0.45B, LIBERO만 | [노트](../2025/arXiv/2025_arXiv_SmolVLA-A-Vision-Language-Action-Model-for-Affordable-and/04_evaluation.md) 12–13쪽 표 6 |

현재 최고 수준: 7B에서는 생성 방식 조합만으로 LIBERO-Long 성공률이 크게 오르고, 0.45B에서는 행동 전문가 구성의 영향이 포화된 LIBERO에서만 측정됐다 [관측].
블라인드 스팟: 없음
병목: 아니오

#### T3-A5. (optional) 같은 추론 지연 예산에서 소형 정책의 다중 표본·선택이 대형 단발 추론과 동등하다
의존: T3-B1(지연 정의) — 표본 다양성은 T3-A4와 맞물린다.
필요성: 소형이 남기는 지연 여유(대형 1회 호출 시간 안에 N번 표집)를 성공률로 바꾸는, 학습이 아닌 추론 시점 경로다. T2-A는 학습만으로도 달성할 수 있으므로 optional이다.
판정: RTX 5090에서 대형 기준(π0.5) 1회 호출의 p95 지연 L을 잰다. 소형이 L과 추론 메모리 8 GB 안에서 만드는 N*개 후보와 선택 규칙(선택기 비용 포함)으로, 기준 1 벤치마크에서 대형 N=1과의 차이가 TOST ±5%p 안에 드는지 본다. 시뮬레이터 롤아웃으로 고르는 오라클은 상한으로만 보고한다.
상태: open — 등록된 표본·선택 결과는 생성기 크기를 고정하고 이득만 보고하며, 지연을 맞춘 크기 비교가 없다.
검증 단계: 시뮬레이션(상태를 정확히 복원할 수 있는 MuJoCo [LIBERO](../synthesis/BENCHMARKS.md#bm-libero)·[LIBERO-Plus](../synthesis/BENCHMARKS.md#bm-libero-plus)) — 시뮬레이션 재현 불가 요인: 실물 지연·비동기 실행(T3-B2 소관) → 대체 벤치마크: 없음. [RoboTwin 2.0](../synthesis/BENCHMARKS.md#bm-robotwin2)은 오라클에 필요한 정확 복원이 되는지 미확인.
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-1232 | 7B OpenVLA 후보에 7B LLaVA 검증기를 붙여 LIBERO-Long 49.8→56.5%. 후보 16개 표집·검증에 약 650 ms(1.5 Hz), OpenVLA 단독 0.13–0.15 s | H100, 28 GB, 생성기 크기 고정. 크기를 바꾼 비교는 오프라인 행동 RMSE뿐(Octo-small·SpatialVLA 3.5B·CogACT 7B) | [노트](../2025/CoRL/2025_CoRL_RoboMonkey-Scaling-Test-Time-Sampling-and-Verification-for/04_evaluation.md)에는 수치 없음 · 원문 §5.4, 부록 G 표 3, 표 1, 부록 D 그림 9 |
| pr-0694 | π0 후보 5개를 가치 검증기로 골라 LIBERO 94.2→98.6%. 후보 1개로 줄이면 93.8%로 기반 π0보다 낮다 | RTX 4090. 방법마다 자기 최적 설정의 제어 주파수만 비교(지연 미맞춤), 크기 변화 없음 | [노트](../2026/CVPR/2026_CVPR_FM-Steer-Enhance-Generalist-Policies-with-Value-Guided-Cas/04_evaluation.md) · 원문 PDF 6·8쪽 표 1·3, 1쪽 그림 1 |
| pr-0704 | 비VLA Diffusion Policy 후보를 world model로 순위화(K=100). 결정 1회에 BC 0.457 s 대 K=100 11.7 s. 정답 시뮬레이터로 고르면 0.952(상태 기반 Push-T, BC 0.812) | 비VLA, 하드웨어 미기재 | [노트](../2026/RA-L/2026_RA-L_Strengthening-Generative-Robot-Policies-through-Predictive/04_evaluation.md) · 원문 표 I·III |
| pr-0900 | Diffusion Policy 후보 100개를 6개 모드로 묶어 11B VLM이 고름. 선택에 3.7 s | 비VLA, 실물 3과제·20회. 저자 한계: 기반 정책이 맞는 행동을 이미 담고 있다고 가정(§VI) | [노트](../2025/RSS/2025_RSS_From-Foresight-to-Forethought-VLM-In-the-Loop-Policy-Steer/04_evaluation.md) · 원문 9쪽 표 III |
| pr-1238 | 고정 UD-VLA의 복구 이정표 후보(5개 이하) 중 정답을 아는 오라클 평균 약 80.4%, 배치 가능한 선택기 평균 약 74.0% | 실패 주입 LIBERO. VLA 1회 호출 7.47 s, 선택기 7.27 ms. 크기 변화 없음 | [노트](../2026/CoRL/2026_CoRL_Back-to-the-Familiar-Future-Failure-Recovery-for-VLA-Polic/04_evaluation.md)에는 수치 없음 · 원문 표 12·표 7 |

현재 최고 수준: 등록된 표본·선택 결과 다섯 편은 모두 생성기 크기 하나에서 이득만 보고하고, 같은 지연에서 작은 생성기와 큰 생성기를 비교하지 않는다 [관측]. 선택기 비용은 생성기와 같거나 더 크다(RoboMonkey 7B 검증기, FOREWARN 11B VLM 3.7 s, GPC world model) [관측].
2026-12-07 추가 [외부]: 미세조정이 flow decoder를 지배적 시연 행동 쪽으로 수축시켜, 다시 뽑은 후보 16개가 기하 중복 지수로 1.09개 값이고 오라클 상한도 작다(arXiv:2610.14588, StarVLA 2.1B). 한 정책 자료로 학습한 critic은 한 상태 안 후보 순위가 우연 수준이다(arXiv:2611.29553, 본문 확인). 두 논문 모두 크기를 바꾸지 않았다.
블라인드 스팟: [BS-002](./blindspots/BS-002.md) (motivation)
병목: 아니오 — 이 노드에 의존하는 노드가 없다.

### T2-B. 적응 학습과 추론을 한 GPU에서 동시에 돌리면서 실시간을 유지한다
필요성: 성공 기준 3이고 T2-D의 전제다. 갱신 중 추론이 느려지거나 멈추면 배포 중 적응이 성립하지 않는다.
의존: 없음
판정 기준: 성공 기준 3

#### T3-B1. 관측부터 첫 수정 명령까지의 지연 p95를 정의하고 잰다
의존: 없음
판정: 호출·전처리·대기·청크 실행 길이를 포함한 관측 나이의 p95를 접촉·외란 사건 기준으로 재고, 기준 3의 100 ms 이하인지 본다.
상태: partial — 정책 호출 지연만 측정되고, 관측부터 첫 수정 명령까지의 p95를 공통 지표로 보고한 논문은 없다.
검증 단계: 지연을 주입한 시뮬레이션 → 테스트베드 — 시뮬레이션 재현 불가 요인: 카메라·전송·구동 지연, 접촉 사건 → 대체 벤치마크: LIBERO-Dynamic(`pr-1177`, 행 없음)
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0749 | 1초 청크 생성 시간: π0 약 100 ms, π0-FAST 약 750 ms | RTX 4090 | [노트](../2025/RSS/2025_RSS_FAST-Efficient-Action-Tokenization-for-Vision-Language-Act/04_evaluation.md) 9쪽 |
| pr-0750 | 72.9 ms, 109.7 actions/s(행동 처리량이지 관측 갱신 주기가 아님) | A100, 청크 길이 8 | [노트](../2025/RSS/2025_RSS_Fine-Tuning-Vision-Language-Action-Models-Optimizing-Speed/04_evaluation.md) §V-C 표 II |
| pr-0268 | TinyVLA 14 ms 대 OpenVLA 292 ms | A6000, 단일 추론 | [노트](../2025/RA-L/2025_RA-L_TinyVLA-Towards-Fast-Data-Efficient-Vision-Language-Action/04_evaluation.md) §V-C |
| pr-0874 | 정책 10 Hz와 임피던스 제어 1 kHz를 분리 | 실물 단팔 | [노트](../2024/ICRA/2024_ICRA_SERL-A-Software-Suite-for-Sample-Efficient-Robotic-Reinfor/04_evaluation.md) 5쪽 |

현재 최고 수준: 소비자 GPU에서 π0급 1회 호출이 약 100 ms로 기준 3의 예산 경계에 있다 [관측].
2026-12-16 추가 [관측 실행] (자체 측정. RTX 5090에서 LIBERO-10 과제 0의 관측 하나로 호출만 200회 반복한 정책 호출 지연이고, 판정 기준의 관측–명령 p95는 아니다. N은 한 호출에서 뽑는 후보 수다): 공식 실행 경로의 p95는 π0.5(openpi JAX) 61.5 ms, SmolVLA(LeRobot) N=1 108.9 ms였다(t04 단계 0 a, [t04 카드](../../02_research/00_topics/t04/README.md)). 이어 한 탐색 측정(사전 기록 없음, t04 판정 불변)에서 SmolVLA(LeRobot 0.4.4) 호출 1회(N=1, p50 104 ms)는 전처리 21 · VLM 앞부분 15 · 잡음 제거 10 step 68 ms로 나뉘고, 호출당 CUDA 커널 약 14,000개의 GPU 시간 합은 31 ms였다. VLM 앞부분과 잡음 제거를 torch.compile(CUDA graph)로 감싸면 p95가 N=1·16·32에서 44.3·68.6·95.4 ms(PyTorch 그대로 112.1·118.4·155.3 ms)가 되고, 출력 차이는 최대 0.006(행동 최대값 약 1.0)이었다. 컴파일한 N=1에서 가장 큰 몫은 그대로 둔 전처리 21 ms이고 잡음 제거 12, VLM 앞부분 8 ms가 뒤따른다. PyTorch 그대로의 112.1 ms는 단계마다 동기화해 잰 값이라 a의 108.9 ms보다 약간 크다([t04 smoke의 탐색 측정 절](../../02_research/00_topics/t04/smoke/README.md)).
[추론] 같은 지연에 들어가는 후보 수는 모델 크기보다 실행 경로(커널 실행 비용)에 크게 걸린다. 컴파일한 경로에서는 π0.5 p95 61.5 ms 안에 N=8 정도가 들어갈 것으로 보이나 N=2–8은 재지 않았다. π0.5의 다른 실행 경로(openpi PyTorch 등)도 재지 않았다. 정책 호출 지연만 쟀으므로 상태와 병목 판정은 바꾸지 않는다.
블라인드 스팟: 없음
병목: 예 — T3-B2·B3과 T2-D가 의존

#### T3-B2. 비동기·청크 실행에서 성공률을 유지한다
의존: T3-B1
판정: 같은 정책·같은 지연에서 지연 0 대비 성공률을 TOST로 판정하고, 정적 표적과 이동 표적을 나눠 본다.
상태: partial — 정적 과제에서 지연을 주입한 시뮬레이션에서만 보정이 된다.
검증 단계: 지연을 주입한 시뮬레이션 → 테스트베드 — 시뮬레이션 재현 불가 요인: 통신 지터·접촉 변화 → 대체 벤치마크: LIBERO-Dynamic(`pr-1177`, 행 없음)
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0915 | 비동기 실행으로 작업 시간 13.75→9.70초, 별도 3과제 성공률 78.3→73.3% | SO100 실물, LIBERO | [노트](../2025/arXiv/2025_arXiv_SmolVLA-A-Vision-Language-Action-Model-for-Affordable-and/04_evaluation.md) 12쪽 그림 5, 14쪽 표 12 |
| pr-1177 | 재학습 없이 지연 아래 실행을 빠르게 함, 이동 표적에서는 개선 없음 | π0.5·SmolVLA, LIBERO·LIBERO-Dynamic, 지연 주입, 100회 | [노트](../2026/arXiv/2026_arXiv_Same-Path-Less-Time-Training-Free-Fast-Execution-of-Vision/04_evaluation.md) PDF 7–10쪽 |
| pr-1204 | RTC로 동작은 부드러워졌지만 성공 7/10→6/10 | G1 실물, 10회 | [노트](../2026/RSS/2026_RSS_An-Open-Foundation-Model-Towards-Universal-Humanoid-Loco-M/04_evaluation.md) 부록 X-A |

현재 최고 수준: 비동기 실행은 작업 시간을 줄이지만 성공률을 함께 지킨 결과는 정적 과제의 지연 주입 시뮬레이션에만 있다 [관측].
2026-12-05 추가 [외부]: 실행 horizon을 실행 시점 명령으로 받는 정책이 컨베이어 속도·지연 변화에서 성공 0 구간을 없애고, 지연을 주입한 실물 60회 중 59회를 완료했다([arXiv:2612.04360](https://arxiv.org/abs/2612.04360), 초록). 단일 GPU에서 30 Hz 이상 비동기 실행도 보고됐다([arXiv:2608.27384](https://arxiv.org/abs/2608.27384), CoRL 2026, 초록).
블라인드 스팟: 없음
병목: 예 — T2-D가 비동기 실행 중 모은 데이터로 적응한다 [추론]

#### T3-B3. 같은 GPU에서 정책을 갱신하는 동안에도 지연을 지킨다(메모리·연산 간섭)
의존: T3-B1
판정: 학습 부하 유무에 따른 추론 p95 차이, 합계 메모리 peak(기준 2의 30 GB), 가중치 교체 때의 실행 끊김을 잰다.
상태: partial — VLA가 아닌 RL 정책에서만 GPU 1장에서 actor·learner를 동시에 돌렸다.
검증 단계: 시뮬레이션 단계에서 실제 GPU로 측정 — 시뮬레이션 재현 불가 요인: 실물 센서 스트림 부하 → 대체 벤치마크: 없음(테스트베드에서 확인)
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0874 | actor·learner·replay를 병렬 프로세스로 동시 실행 | RTX 4090 1장, 비VLA RL 정책, 10 Hz | [노트](../2024/ICRA/2024_ICRA_SERL-A-Software-Suite-for-Sample-Efficient-Robotic-Reinfor/04_evaluation.md) 5쪽 그림 2, 8쪽 |
| pr-0914 | 실물 학습 시간에 탑재 계산까지 포함 | RTX 4090 1장, 비VLA 정책 | [노트](../2025/Science-Robotics/2025_Science-Robotics_Precise-and-dexterous-robotic-manipulation-via-human-in-th/04_evaluation.md) 13쪽 |
| pr-0958 | VLA RL의 GPU 배치별 처리량 측정 | 다중 GPU, 시뮬레이션 RL | [노트](../2026/RSS/2026_RSS_RLux-VLA-A-Unified-and-Efficient-Framework-for-Reinforceme/04_evaluation.md) PDF 8쪽 |
| pr-1094 | 사전학습 VLA와 edit 정책을 함께 갱신 | 실물 8과제, 과제당 평균 온라인 데이터 19.1분, 사람 개입 | [노트](../2026/CoRL/2026_CoRL_EXPO-FT-Sample-Efficient-Reinforcement-Learning-Finetuning/01_overview.md) PDF 9쪽 |

현재 최고 수준: 비VLA RL 정책은 RTX 4090 1장에서 actor·learner를 함께 돌리며 10 Hz로 실물 학습했다 [관측]. VLA 규모에서 학습 중 추론 지연을 잰 등록 논문은 없다.
블라인드 스팟: 없음
병목: 예 — T2-D가 직접 의존

### T2-C. 세 embodiment로 적은 시연·GPU로 옮긴다
필요성: 성공 기준 4. G1에서는 RL 전신 제어기(WBC)와 행동을 주고받는 경계를 포함한다.
의존: T2-A 선행
판정 기준: 성공 기준 4
Tier 3 형제 관계: T2-E에 있던 카메라 시점 강건성 노드는 T3-C3에 합쳤다. 기체별 도달 범위·충돌 제약은 제외한 safety 트랙(`05`)에 속해 노드로 두지 않는다.

#### T3-C1. 이질적 행동 공간을 한 소형 정책에 정렬한다
의존: T3-C2
판정: 같은 1B 이하 체크포인트에서 기체별 출력부만 바꿔, 과제당 시연 50개 이하·미세조정 8 GPU-시간 이하로 기준 1을 만족한다.
상태: partial — 고정 팔·양팔에서 과제당 약 100개 시연으로만 된다.
검증 단계: 시뮬레이션·벤치마크([RoboTwin 2.0](../synthesis/BENCHMARKS.md#bm-robotwin2), [RoboCasa](../synthesis/BENCHMARKS.md#bm-robocasa), [ManiSkill3](../synthesis/BENCHMARKS.md#bm-maniskill3)) — 시뮬레이션 재현 불가 요인: 없음 → 대체 벤치마크: 없음
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0052 | 새 행동 공간(관절)·새 관측(힘) head를 붙여 미세조정 | 93M, 실물 팔, 약 100궤적, A5000 1장 약 5시간 | [노트](../2024/RSS/2024_RSS_Octo-An-Open-Source-Generalist-Robot-Policy/04_evaluation.md) 5–7쪽 |
| pr-0869 | 기체별 입출력층으로 휴머노이드 사후학습 | GR00T-N1-2B, 시뮬레이션 과제당 시연 100개, 실물 GR-1 | [노트](../2025/arXiv/2025_arXiv_NVIDIA-Isaac-GR00T-N1-An-Open-Foundation-Model-for-Humanoi/04_evaluation.md) 15쪽 |
| pr-0083 | 새 기술을 시연 1–5개로 학습 | 대상 양팔 자료로 130K step(3일) 미세조정한 뒤 | [노트](../2025/ICLR/2025_ICLR_RDT-1B-a-Diffusion-Foundation-Model-for-Bimanual-Manipulat/04_evaluation.md) 8쪽 |

현재 최고 수준: 1B 이하 모델(Octo 93M)은 새 팔 행동 공간에 약 100궤적·GPU 1장 약 5시간으로 적응했다 [관측]. 이동 조작기·G1로 1B 이하·시연 50개 이하에서 옮긴 결과는 없다.
2026-12-05 추가 [외부]: URDF 운동학 그래프를 공유 3D 표현으로 둔 모델이 G1 자료 없이 사전학습한 뒤 제한된 G1 시연으로 3과제 평균 진행률 70.24%(π0.5 11.00%)를 냈다([arXiv:2611.34449](https://arxiv.org/abs/2611.34449), 초록; 시연 수·모델 크기 미확인). 시뮬레이션 G1 9과제에서 Ψ₀와 같은 수준을 매개변수 75분의 1로 냈다는 보고도 있다([arXiv:2611.22713](https://arxiv.org/abs/2611.22713), 초록).
블라인드 스팟: 없음
병목: 예 — T3-C4·C5가 의존

#### T3-C2. G1 하위 제어기(WBC) 경계와 제어 이득 의존
의존: 없음
판정: WBC 이름·판본을 고정해 G1에서 기준 1을 만족하고, 제어기나 이득을 바꿨을 때 정책 기여와 제어기 기여를 분리해 보고한다.
상태: partial — 특정 제어기·판본을 고정했을 때만 된다.
검증 단계: WBC를 넣은 시뮬레이션 — 시뮬레이션 재현 불가 요인: 구동기 응답·이득, 모터 발열 → 대체 벤치마크: [HUMANO](../synthesis/BENCHMARKS.md#bm-humano)·[LocoManiLab](../synthesis/BENCHMARKS.md#bm-locomanilab)(정책과 제어기의 교락을 봄)·[SIMPLE](../synthesis/BENCHMARKS.md#bm-simple)(시뮬레이션–실물 상관 주장, 2026-12-05 추가), 모두 [외부]
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-1204 | 36D 출력(상체 28D+하체 명령 8D)을 AMO로 실행 | G1 실물 8과제, 과제당 시연 80개, 10회 | [노트](../2026/RSS/2026_RSS_An-Open-Foundation-Model-Towards-Universal-Humanoid-Loco-M/04_evaluation.md) §IV-B |
| pr-0872 | motion token 인터페이스로 GR00T N1.5 전신 제어 | G1 실물, 궤적 200개로 학습해 70% | [노트](../2026/Science-Robotics/2026_Science-Robotics_SONIC-Supersizing-Motion-Tracking-for-Natural-Humanoid-Who/04_evaluation.md) 9쪽·11쪽 표 1 |
| pr-1197 | 이득 선택만으로 BC 성공률이 바뀜 | 시뮬레이션 BC 6과제, 온라인 RL(FR3·G1) | [노트](../2026/RSS/2026_RSS_Tune-to-Learn-How-Controller-Gains-Shape-Robot-Policy-Lear/04_evaluation.md) 표 I·II |

현재 최고 수준: G1 VLA 결과는 특정 하위 제어기(AMO, SONIC)를 고정하고 과제당 시연 80개 또는 궤적 200개를 쓴 조건에서만 있다 [관측].
2026-12-05 추가 [외부]: 같은 VLA 아래 WBC를 힘 인지 제어기로 바꾸면 시뮬레이션 카트 밀기·끌기 성공률이 최대 50%p 오른다([arXiv:2612.05666](https://arxiv.org/abs/2612.05666), 초록). 공유 WBC를 쓰지 않으면 기술 조합 손실의 상당 부분이 하위 제어기 전환에서 생긴다([arXiv:2602.13850](https://arxiv.org/abs/2602.13850), CoRL 2026, 초록). 과제당 같은 시연 100개로 미세조정한 공개 VLA 5개가 G1 5과제를 하나도 완료하지 못했다(진행률 13.3–23.2%, [arXiv:2611.02497](https://arxiv.org/abs/2611.02497), 초록).
2026-12-23 추가 [관측 실행]: 후보 1(저수준 제어가 바뀌면 같은 정책 출력이 다른 움직임이 된다)은 **이번 조건에서 효과 없음**이다. 정책 실행 중 OSC 영공간 목표만 어긋난 조건과 맞춘 조건의 성공률 차이는 +0.57%p(p = 0.87)다(Evo-1 SFT, LIBERO-Plus Spatial Robot 350개 과제, [결과](../../02_research/00_topics/t03/lp/nullspace/README.md#split-result)). 끌림이 작은 조건이고, 이득·WBC 변경은 재지 않아 이 노드의 상태는 바꾸지 않는다.
블라인드 스팟: 없음
병목: 예 — T3-C1·C5가 의존

#### T3-C3. (optional) 카메라·센서 배치 차이
의존: 없음
판정: 대상 기체의 카메라 시점·장착·높이를 바꿔도 학습 시점 대비 성공률 하락이 5%p 이하다(작업값).
상태: partial — 탁상 단일 팔·외부 카메라 시점 변화에서만 된다.
검증 단계: 시뮬레이션·벤치마크([LIBERO-Plus](../synthesis/BENCHMARKS.md#bm-libero-plus) 카메라 축, LIBERO-RIG 장착 교란(행 없음)) — 시뮬레이션 재현 불가 요인: 보행 중 머리 흔들림·센서 잡음·실물 보정 오차 → 대체 벤치마크: [HUMANO](../synthesis/BENCHMARKS.md#bm-humano)(카메라 시점 OOD 포함) [외부]
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0919 | 행동을 카메라 좌표로 예측해 시점 교란에 강건해짐(약 10%p 추가 향상) | Franka 실물 8과제, 카메라 1 시연 15개로 미세조정 | [노트](../2026/AAAI/2026_AAAI_Grounding-Actions-in-Camera-Space-Observation-Centric-Visi/04_evaluation.md) 5–6쪽 §IV |
| pr-0811 | 다시점 확산 사전학습으로 큰 시점 이동에서도 유지 | LIBERO-Spatial z축 회전 시점, 실물 Franka | [노트](../2026/CVPR/2026_CVPR_DiffuView-Multi-View-Diffusion-Pretraining-for-3D-Aware-Ro/04_evaluation.md) 6–7쪽 §4.3 |
| pr-0933 | cross-painting으로 팔 사이 zero-shot 전이 | Franka↔UR5 실물 4과제 | [노트](../2024/RSS/2024_RSS_MIRAGE-Cross-Embodiment-Zero-Shot-Policy-Transfer-with-Cro/04_evaluation.md) 2·5쪽 |
| pr-0984 (초록 확인) | 카메라 장착·보정을 포함한 하드웨어 교란 11축 | LIBERO 시뮬레이션 | [노트](../2026/arXiv/2026_arXiv_LIBERO-RIG-A-Hardware-Setup-Robustness-Benchmark-for-Visio/01_overview.md) |

현재 최고 수준: 고정 카메라에서 로봇 기준 행동의 평균은 66.3%이고 카메라 좌표 행동이 약 10%p를 더했으며(pr-0919), 시점 이동이 지나치게 크면 가림으로 성능이 떨어진다(pr-0811) [관측].
2026-12-05 추가 [외부]: LIBERO-Plus 카메라 변형 1,599개에서 학습 없는 관측 어댑터가 동결 VLA 4개의 성공률을 올렸다(π0.5 76.5→95.1%, OpenVLA 3.6→26.4%, [arXiv:2611.24455](https://arxiv.org/abs/2611.24455), 초록). 카메라 이동과 베이스 이동을 카메라–베이스 외부 파라미터 변화라는 한 현상으로 다룬 보고도 있다([arXiv:2611.24360](https://arxiv.org/abs/2611.24360), 초록).
블라인드 스팟: 없음
병목: 아니오

#### T3-C4. 사전학습 원천 구성이 대상 기체로의 전이에 주는 영향(negative transfer)
의존: T3-C1
판정: 원천 구성을 바꿨을 때 대상 기체 성능이 같은 방향으로 움직이는지 보고, 긍정 전이가 나는 조건을 분리한다.
상태: partial — 바퀴형·고정 기체 사이에서만 긍정 전이가 관측됐다.
검증 단계: 시뮬레이션·벤치마크([RoboTwin 2.0](../synthesis/BENCHMARKS.md#bm-robotwin2), [ManiSkill-HAB](../synthesis/BENCHMARKS.md#bm-maniskill-hab), [RoboCasa](../synthesis/BENCHMARKS.md#bm-robocasa)) — 시뮬레이션 재현 불가 요인: 없음 → 대체 벤치마크: 없음
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0061 | 교차 기체 자료를 빼면 이동 조작기 성능이 떨어짐 | 실물 4과제×10회 | [노트](../2025/CoRL/2025_CoRL_pi0.5-a-Vision-Language-Action-Model-with-Open-World-Gener/04_evaluation.md) 8쪽 그림 8 |
| pr-0934 | 조작+내비게이션 자료로 학습하면 조작 자료만보다 성공률 20% 높음 | 실물 탁상 5과제 | [노트](../2024/RSS/2024_RSS_Pushing-the-Limits-of-Cross-Embodiment-Learning-for-Manipu/04_evaluation.md) 5–6쪽 |
| pr-0574 | 정적 양팔 자료 공동학습이 7과제 중 5과제에서 향상 | Mobile ALOHA 실물 | [노트](../2024/CoRL/2024_CoRL_Mobile-ALOHA-Learning-Bimanual-Mobile-Manipulation-using-L/04_evaluation.md) 표 1·4, 9–10쪽 |
| pr-0626 | 기체 수가 늘수록 기울기 충돌이 늘어남 | 보행 16종 시뮬레이션, offline RL | [노트](../2026/ICLR/2026_ICLR_Cross-Embodiment-Offline-Reinforcement-Learning-for-Hetero/01_overview.md) §7 10쪽 |

현재 최고 수준: 바퀴형 이동 조작기는 고정 팔·교차 기체 자료에서 이득을 얻었다 [관측]. 이족 G1을 대상으로 한 전이는 레지스트리에 근거가 없다.
블라인드 스팟: 없음 (하위 T4-C4a에 BS-003)
병목: 아니오
하위 노드: T4-C4a(optional). C4의 나머지(로봇 자료 원천끼리의 구성)는 이 노드에 그대로 둔다.

##### T4-C4a. (optional) 재표적화한 사람 영상의 관측·행동·물체 관계가 어긋나도, 그 자료로 학습한 정책의 파지가 물체 기준으로 치우치지 않는다
의존: 없음 — T3-C1(행동 공간 정렬)과는 손목·손 목표 표현을 공유한다.
필요성: 사람 영상은 대상 기체 시연을 줄이는 사전학습 원천 후보다(T3-C4). 사람 영상을 robotization하면 렌더링한 로봇과 행동 라벨은 같은 재표적화 궤적에서 나오지만 물체는 원래 자리에 남아, 재표적화 잔차만큼 로봇–물체 관계가 어긋난다. 사람 영상 없이도 T1을 달성할 수 있으므로 optional이다.
판정: 정답 시연을 아는 시뮬레이션에서, 실제 재표적화 잔차 범위(손끝 오프셋 30 mm 이하)의 어긋남을 넣은 자료로 학습한 정책이 정렬된 자료로 학습한 같은 정책과 파지 성공률 차이 TOST ±5%p 안이고, 그리퍼를 닫는 순간의 물체 기준 평균 변위가 5 mm 미만이다.
상태: open — 어긋남의 크기를 잰 논문은 있지만(pr-1263), 그 크기가 시각 정책 성능에 주는 영향을 잰 논문은 없다.
검증 단계: 시뮬레이션([LIBERO](../synthesis/BENCHMARKS.md#bm-libero)의 LIBERO-Object, 상태 설정 렌더링) — 시뮬레이션 재현 불가 요인: 실제 영상의 인페인팅·렌더링 결함, 단안 깊이 오차의 구조 → 대체 벤치마크: 없음. 시뮬레이션은 기하 오프셋만 분리해 본다.
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-1263 | 사람 영상 다섯 원천을 관측·행동 공동 robotization해 63만 에피소드로 VLA(GR00T-N1.6-3B 구조)를 사전학습. 평균 완료 51.5→80.3%. IK 뒤 손끝 잔차 중앙값 21.2 mm, 비파지 자기접촉 없는 궤적 55.2% | 실물 ALLEX 4과제, OOD 58 rollout, 부분 점수, 변형마다 학습 1회(시드 미보고) | [노트](../2026/arXiv/2026_arXiv_HuRo-Robotizing-Human-Videos-for-Scalable-VLA-Pretraining/04_evaluation.md) · 원문 §4.2–§4.3, 부록 B 표 3, 부록 F.3 표 10, §6 |
| pr-0589 | 사람–물체–지형의 공간·접촉 관계를 보존하는 재표적화로 G1 장시간 loco-manipulation | 고유감각 RL 정책(시각 입력 없음) | [노트](../2026/ICRA/2026_ICRA_OmniRetarget-Interaction-Preserving-Data-Generation-for-Hu/04_evaluation.md) · 원문 1쪽 초록 |
| pr-0586 | 손 대신 물체 중심 3D 운동장을 행동으로 써 사람 영상만으로 정책 학습. 그리퍼 아래 물체 윤곽이 사람 손 아래와 달라 물체 masking 증강이 중요했다고 적음(표 1 제거 값은 노트 추출이 불분명) | XArm7 평행 그리퍼 실물 | [노트](../2025/NeurIPS/2025_NeurIPS_Object-centric-3D-Motion-Field-for-Robot-Learning-from-Hum/04_evaluation.md) · 원문 9쪽 §5, 표 1 |

현재 최고 수준: 관측·행동 공동 robotization은 사전학습 이득을 보이지만, 손끝 잔차(21.2 mm)는 재기만 하고 정책 성능과 잇지 않았다. 저자도 robotization 품질 수준의 영향을 미탐구 후속 과제로 적었다(pr-1263 §6) [관측]. 접촉 보존 재표적화는 시각을 쓰지 않는 RL 정책으로만 평가됐다(pr-0589) [관측].
2026-12-09–10 추가 [외부]: arXiv:2610.20351(물체 기준 재표적화, 정책 미학습), HOI-Retarget(2609.34674), OTRetarget(2609.36602), VICAR(2610.13079), H2R(2505.11920), Masquerade(2508.09976), Phantom(2503.00779) 모두 오프셋 크기를 바꿔 시각 정책 성능을 재지 않았다. 원문 위치는 [BS-003 §6](./blindspots/BS-003.md#6-새로움-검증)에 있다.
블라인드 스팟: [BS-003](./blindspots/BS-003.md) (motivation)
병목: 아니오 — 이 노드에 의존하는 노드가 없다.

#### T3-C5. 같은 시행 안에서 이동과 조작을 결합한다
의존: T3-C1·C2
판정: 잡은 채 이동하는 과제를 포함해 과제당 시연 50개 이하로 기준 1을 만족한다.
상태: partial — 이동한 뒤 조작하는 순차 구조만 된다.
검증 단계: 시뮬레이션·벤치마크([ManiSkill-HAB](../synthesis/BENCHMARKS.md#bm-maniskill-hab), [RoboCasa](../synthesis/BENCHMARKS.md#bm-robocasa), [BEHAVIOR-1K](../synthesis/BENCHMARKS.md#bm-behavior-1k)) — 시뮬레이션 재현 불가 요인: 바퀴 미끄러짐·이동 중 접촉 물리 → 대체 벤치마크: 없음
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0583 | Fetch 전신 저수준 하위 과제 벤치마크(4300 SPS 이상) | 물체당 시연 10/100/1000개에서 성공 0.02/0.27/0.62 | [노트](../2025/ICLR/2025_ICLR_ManiSkill-HAB-A-Benchmark-for-Low-Level-Manipulation-in-Ho/04_evaluation.md) 2쪽·부록 A.4.1 18쪽 |
| pr-0731 | 이동 베이스 부엌 과제 24개 | 사람 시연 50개+생성 3000개, 시뮬레이션·실물 공동학습 | [노트](../2024/RSS/2024_RSS_RoboCasa-Large-Scale-Simulation-of-Everyday-Tasks-for-Gene/04_evaluation.md) 6–7쪽 |

현재 최고 수준: 사전학습 없는 저수준 전신 IL은 물체당 시연 100개에서 성공 0.27에 그친다 [관측].
블라인드 스팟: 없음
병목: 아니오

### T2-D. 배포 중 자기 경험으로 정책을 개선한다(RL 계열)
필요성: 성공 기준 5이고, T1에서 "작아서 열리는 것"이다.
의존: T2-A(출발 정책), T2-B(같은 GPU 동시 실행) 선행
판정 기준: 성공 기준 5
Tier 3 형제 관계: T3-F5는 T3-D2의 물체 상태 분기다. 비동기 실행 중 정책이 낡는 문제(policy staleness)는 T3-B2가 아니라 T2-D에서 다룬다.

#### T3-D1. VLM 기반 1B 이하 VLA를 자기 경험 RL로 붕괴 없이 BC 위로 올린다
의존: T2-A(출발 정책), T3-D2(보상·성공 판정)
판정: 사람 개입 없이 자기 경험만으로 갱신해, 시드 5개 모두에서 BC 기준선을 넘고 적응 전의 절반 이하로 떨어진 과제가 없다.
상태: open — VLM 기반 1B 이하 VLA를 사람 개입 없는 자기 경험 RL로 BC 위로 올린 결과가 레지스트리에 없다.
검증 단계: 시뮬레이션·벤치마크([RoboTwin 2.0](../synthesis/BENCHMARKS.md#bm-robotwin2), [ManiSkill3](../synthesis/BENCHMARKS.md#bm-maniskill3), 병렬 환경 대신 과제당 72k step 제약) — 시뮬레이션 재현 불가 요인: 없음 → 대체 벤치마크: 없음
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0958 | OpenVLA·OFT용 VLA RL 프레임워크 | 7B급, LIBERO·ManiSkill·RoboTwin, 실물 1과제 SFT 8/10→RL 8/10 | [노트](../2026/RSS/2026_RSS_RLux-VLA-A-Unified-and-Efficient-Framework-for-Reinforceme/04_evaluation.md) PDF 9쪽 |
| pr-0627 | 반복 자기 개선에서 value 기반 RL이 필터링 IL보다 높음 | robomimic·MimicGen, 시드 3개 | [노트](../2026/ICLR/2026_ICLR_What-Matters-for-Batch-Online-Reinforcement-Learning-in-Ro/04_evaluation.md) 5쪽 그림 3 |
| pr-1261 | (실패 관측) VLM 기반 0.45B SmolVLA를 Flow-SDE PPO로 갱신하면 과제가 무너지고 어느 설정도 BC를 넘지 못함 | LIBERO-10 7과제, 환경 14개·200 iteration, arm당 시드 3개 | [노트](../2026/arXiv/2026_arXiv_Uncertainty-Gated-Exploration-Noise-Suppresses-Task-Collap/04_evaluation.md) 표 1·부록 E |
| pr-0885 | 오프라인 Cal-QL+BC 뒤 사람 개입 온라인 RL로 소형 정책 개선 | 기반 Octo-small(VLM 아님), 실물 8과제, 45–90분, 96.3% | [노트](../2025/RSS/2025_RSS_ConRFT-A-Reinforced-Fine-tuning-Method-for-VLA-Models-via/04_evaluation.md) 6쪽 · 기반 모델은 원문 §V(arXiv:2502.05450v2) |

현재 최고 수준: 소형 정책을 온라인 RL로 올린 등록 사례는 ConRFT인데, 기반이 VLM이 아닌 Octo-small이고 사람 개입을 썼다(기반 모델은 노트에 없어 원문 §V에서 확인) [관측]. 레지스트리의 VLA RL 결과는 7B OpenVLA·OFT와 3B π 계열이다 [관측]. VLM 기반 0.45B SmolVLA를 사람 개입 없이 PPO로 갱신한 유일한 등록 사례(pr-1261)는 고정 노이즈 시드 3개 중 2개에서 과제가 무너졌고 어느 설정도 BC 기준값 0.648을 넘지 못했다 [관측]. RIPT-VLA(arXiv:2505.17016)는 이진 성공 보상으로 경량 QueST를 올렸다고 하나 QueST는 VLM 기반이 아니다(미등록, [candidates.md](./candidates.md)) [외부]. 레지스트리 밖에는 VLM을 동결하고 action head만 갱신해 BC를 넘은 좁은 사례가 있다(VLA-RFT 0.5B, world model 안 GRPO; RLinf Evo-1 문서 약 1B; SPAR 1.12B PPO). 다만 셋 다 집계 성공률만 보고하고 과제별 붕괴·시드 분산이 없어 이 노드의 판정 기준을 만족하는지 알 수 없다 [외부].
2026-12-05 추가 [외부]: 무이득은 1B 이하에만 있지 않다. π0.5는 소량 실물 데이터에서 자기 rollout 갱신 4종(필터링 BC, RECAP식 advantage 조건화, 자동 코치 교정, residual RL) 모두 BC보다 측정 가능한 이득이 없었고([arXiv:2611.12676](https://arxiv.org/abs/2611.12676), 초록), GR00T N1.7은 시작 성공률 0 과제에서 RL 이득이 없었다([arXiv:2611.41235](https://arxiv.org/abs/2611.41235), 시드 1개, 초록). π0.5에서는 VLM을 동결하고 action expert만 학습한 정책이 RL로 가장 잘 조향되고 LoRA가 가장 나빴다([arXiv:2611.23676](https://arxiv.org/abs/2611.23676), 초록). 진단과의 대응은 [BS-001 갱신 기록](./blindspots/BS-001.md)에 있다.
블라인드 스팟: [BS-001](./blindspots/BS-001.md)
병목: 예 — T3-D4·D5가 의존

#### T3-D2. 배포 때도 쓸 수 있는 보상·성공 판정
의존: 없음
판정: 학습한 판정기의 위양성·위음성을 과제별로 보고하고, 시뮬레이터 정답 보상 대비 적응 이득을 비교한다. 시뮬레이터의 정답 성공 신호는 배포 때 없으므로, 그 신호로만 학습하면 배포 중 적응 주장을 넘는다 [추론].
상태: partial — 사람 라벨로 학습한 과제별 분류기만 쓸 만하고, 미세조정 VLM 보상은 과제마다 다르게 틀린다.
검증 단계: 시뮬레이션(렌더 영상 기반 판정기를 정답 성공과 대조) — 시뮬레이션 재현 불가 요인: 실물 카메라 조건 → 대체 벤치마크: 없음
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0914 | 과제별 이진 보상 분류기 | 실물, 분류기 자료 약 5분 수집과 오검출 보정 | [노트](../2025/Science-Robotics/2025_Science-Robotics_Precise-and-dexterous-robotic-manipulation-via-human-in-th/04_evaluation.md) §3.5 8쪽 |
| pr-0875 | 미세조정한 VLM 성공 보상 | 실물, 위음성 59.8–81.3%, 정밀도 15.3–92.0% | [노트](../2024/ICRA/2024_ICRA_Robot-Fine-Tuning-Made-Easy-Pre-Training-Rewards-and-Polic/04_evaluation.md) 6쪽 표 II |
| pr-1021 (초록 확인) | 범용 로봇 보상 모델 | — | [노트](../2026/RSS/2026_RSS_Robometer-Scaling-General-Purpose-Robotic-Reward-Models-vi/01_overview.md) |

현재 최고 수준: 과제별 분류기는 약 5분 분량의 라벨 자료로 실물 RL을 받쳤고(pr-0914), 미세조정 VLM 보상의 실물 위음성률은 과제마다 59.8–81.3%였다(pr-0875) [관측].
2026-12-05 추가 [외부]: 정답 보상 없이 video-language 진행도 하나를 보상으로 쓴 실물 RL이 나왔다([arXiv:2603.28730](https://arxiv.org/abs/2603.28730), NeurIPS 2026, 초록; 과제별 오탐·미탐률은 초록에 없음). 학습한 critic은 위험 상태 감지는 되지만(AUROC 최대 0.864) 한 상태 안의 후보 순위는 우연 근처(0.551–0.560)였다([arXiv:2611.29553](https://arxiv.org/abs/2611.29553), 초록). 시뮬레이션 성공 판정기 자체에도 위양성·위음성 결함이 흔하다([arXiv:2611.25179](https://arxiv.org/abs/2611.25179), 초록).
블라인드 스팟: 없음
병목: 예 — T3-D1·D5가 의존

#### T3-D3. (optional) 리셋·사람 개입 없는 연속 연습
의존: T3-D2
판정: 리셋·개입 횟수를 함께 보고하며 기준 5를 만족한다. 기준 5는 리셋이 공짜인 시뮬레이션에서 판정하므로 P3(실물)에서 필수가 된다.
상태: partial — 되돌리기(후진) 시연을 따로 모으는 조건에서만 된다.
검증 단계: 시뮬레이션 → 실물 — 시뮬레이션 재현 불가 요인: 실물 리셋 비용(시뮬레이터 리셋은 공짜) → 대체 벤치마크: [CRONOS](../synthesis/BENCHMARKS.md#bm-cronos)([외부], 2026-12-05 추가. 리셋 없는 시뮬레이션 벤치마크 EARL `pr-1023`은 행 없음)
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0875 | 전진·후진 정책으로 reset-free 온라인 RL | 실물 30k step(2–4시간), 전진·후진 시연 각 50개 | [노트](../2024/ICRA/2024_ICRA_Robot-Fine-Tuning-Made-Easy-Pre-Training-Rewards-and-Polic/04_evaluation.md) 5쪽 |
| pr-0914 | (비교 기준) 스크립트·수동 리셋 | 실물 | [노트](../2025/Science-Robotics/2025_Science-Robotics_Precise-and-dexterous-robotic-manipulation-via-human-in-th/04_evaluation.md) 9쪽 |

현재 최고 수준: 후진 시연을 더한 reset-free 학습이 30k step 뒤 오프라인 학습·BC보다 나아졌다 [관측].
2026-12-05 추가 [외부]: 사전학습 VLA를 비에피소드 설정에서 단순 미세조정하면 물체 배치·말단 자세 이동 때문에 실패하고, 리셋 할당과 사전학습 편향 보정으로 완화된다는 시뮬레이션 벤치마크 결과가 나왔다([arXiv:2611.05080](https://arxiv.org/abs/2611.05080), 초록).
블라인드 스팟: 없음
병목: 아니오

#### T3-D4. 적응 중 held-out 과제 성능 보존
의존: T3-D1
판정: 적응하지 않은 held-out 2과제의 하락이 5%p 이하이고, 적응 전의 절반 이하로 떨어진 과제가 없다.
상태: partial — 지도학습 기반 지속 학습에서만 측정됐고, 온라인 RL 적응 중의 보존은 측정되지 않았다.
검증 단계: 시뮬레이션·벤치마크([LIBERO](../synthesis/BENCHMARKS.md#bm-libero) 지속 학습 분할) — 시뮬레이션 재현 불가 요인: 없음 → 대체 벤치마크: 없음
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0869 | (실패 관측) 사후학습 자료에 없던 기존 행동이 사라짐 | GR-1 정성 사례 | [노트](../2025/arXiv/2025_arXiv_NVIDIA-Isaac-GR00T-N1-An-Open-Foundation-Model-for-Humanoi/04_evaluation.md) 16쪽 |
| pr-0274 | 어댑터 라우팅으로 ER보다 높은 AUC, ER은 일부 과제를 잊음 | LIBERO-Long, RTX 5090에서 과제당 약 1시간(시뮬레이션)·5시간(실물) | [노트](../2026/RA-L/2026_RA-L_CLARE-Continual-Learning-for-Vision-Language-Action-Models/04_evaluation.md) 5–7쪽 |
| pr-1172 (초록 확인) | 온라인 RL이 덜 잊는다는 주장 | — | [노트](../2026/ICLR/2026_ICLR_RL-s-Razor-Why-Online-Reinforcement-Learning-Forgets-Less/01_overview.md) |

현재 최고 수준: 지도학습 지속 학습에서는 어댑터 라우팅이 망각을 줄였다(pr-0274) [관측]. 온라인 RL 적응 중 held-out 보존을 잰 등록 결과는 없다.
2026-12-05 추가 [외부]: π0에 experience replay를 쓴 미세조정이 LIBERO 분포 안에서는 거의 잊지 않지만 LIBERO-Plus 교란에서는 이전 과제 성능이 빠르게 무너졌다([arXiv:2611.31511](https://arxiv.org/abs/2611.31511), 초록). [추론] 보존 판정에 교란 평가를 함께 넣어야 한다.
블라인드 스팟: 없음
병목: 아니오

#### T3-D5. 상호작용 72k step 안의 표본 효율
의존: T3-D1·D2
판정: 과제당 72k step 안에 기준 5의 성공률 상승과 대형 대비 조건(p<0.05 또는 목표 도달 상호작용 절반 이하)을 만족한다.
상태: partial — 사람 개입·단일 과제 조건에서만 예산 안에 들어온다. 기준 5의 "자기 경험만"은 사람 개입을 뺀다 [추론].
검증 단계: 시뮬레이션·벤치마크([RoboTwin 2.0](../synthesis/BENCHMARKS.md#bm-robotwin2), [ManiSkill3](../synthesis/BENCHMARKS.md#bm-maniskill3)) — 시뮬레이션 재현 불가 요인: actor–learner 지연(T2-B와 연결) → 대체 벤치마크: 없음
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0914 | 거의 모든 과제에서 100% | 실물 1–2.5시간, 사람 개입, 비VLA 소형 정책 | [노트](../2025/Science-Robotics/2025_Science-Robotics_Precise-and-dexterous-robotic-manipulation-via-human-in-th/04_evaluation.md) 15쪽 |
| pr-1094 | 사전학습 VLA를 함께 갱신해 8과제 각 30/30 | 실물, 과제당 평균 온라인 데이터 19.1분, 사람 개입 | [노트](../2026/CoRL/2026_CoRL_EXPO-FT-Sample-Efficient-Reinforcement-Learning-Finetuning/01_overview.md) PDF 9쪽 |
| pr-0875 | 사람 개입 없이 BC 대비 개선 | 실물 30k step(2–4시간), reset-free | [노트](../2024/ICRA/2024_ICRA_Robot-Fine-Tuning-Made-Easy-Pre-Training-Rewards-and-Polic/04_evaluation.md) 5쪽 |

현재 최고 수준: 실물 1–2.5시간 또는 평균 19.1분 안에 높은 성공률에 이른 사례는 사람 개입을 썼고(pr-0914, pr-1094), 개입 없는 사례(pr-0875)는 BC 대비 개선까지만 보고했다 [관측].
2026-12-05 추가 [외부]: 병렬 환경 10개에서 DPPO가 robomimic TRANSPORT 0.05로 무너지고, denoising chain 전이를 재사용하면 같은 예산에서 0.52가 된다([arXiv:2612.02746](https://arxiv.org/abs/2612.02746), 초록, VLA 아님).
블라인드 스팟: 없음
병목: 아니오

### T2-E. (optional) 장면 3D/4D 기하·시간 정보를 행동에 쓴다
필요성: optional. 2D VLA도 표준 벤치마크에서 높은 성공률을 내 필수인지 아직 모른다. 출력이 물체의 SE(3) 자세인 경우는 T2-F에서 다룬다.
의존: 없음. T2-A·C를 돕는다.
판정 기준: 2D 소형 정책이 기준 1·4를 만족하지 못하는 조건이 있고 그 원인이 기하·시간 정보 부재로 확인되면 필수로 올린다.
Tier 3 형제 관계: 시점·높이를 다양화한 2D 대조가 없어 실패를 기하 정보 부재로 돌릴 근거가 없으므로 T2-E·F는 optional로 둔다. 카메라 시점 강건성은 T3-C3에 합쳤다.

#### T3-E1. 3D 이득이 표현 자체에서 나오고 1B 이하에서도 남는지 가린다
의존: 없음
판정: [RoboTwin 2.0](../synthesis/BENCHMARKS.md#bm-robotwin2) Hard와 [LIBERO-PRO](../synthesis/BENCHMARKS.md#bm-libero-pro)·[LIBERO-Plus](../synthesis/BENCHMARKS.md#bm-libero-plus)에서, 같은 데이터·증강·크기로 학습한 2D 대조보다 1B 이하에서 유의하게 높은지 본다. 같은 조건의 대조는 이 노드에서만 판정한다(T3-C3·E2·E4의 이득 출처를 가르는 축).
상태: open — 같은 데이터·크기에서 3D만의 이득은 확인되지 않았고, 모델 크기 축은 통제되지 않았다.
검증 단계: 시뮬레이션·벤치마크([RoboTwin 2.0](../synthesis/BENCHMARKS.md#bm-robotwin2) — DP3의 Easy 수치는 완전한 점군·깨끗한 분할 덕이라 3D 비교 시 주의) — 시뮬레이션 재현 불가 요인: 없음 → 대체 벤치마크: 없음
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0168 | 같은 1.8B 모델에서 2D만 45.3%, 3D만 44.2%, 융합 61.1% | 자체 시뮬레이션 파지 과제 | [노트](../2026/ICML/2026_ICML_Any3D-VLA-Enhancing-VLA-Robustness-via-Diverse-Point-Cloud/04_evaluation.md) 4쪽 표 2, 8쪽 §6.4 |
| pr-0272 | 작업면 높이가 바뀌면 2D 정책(OpenVLA·DP·ScaleDP-1B·DexVLA)이 모두 실패 | 실물, few-shot | [노트](../2026/RA-L/2026_RA-L_PointVLA-Injecting-the-3D-World-into-Vision-Language-Actio/04_evaluation.md) 8쪽 §4.5 |
| pr-0097 | 추론 때 3D 입력 없이 VGGT 표현 정렬만으로 학습 3.8배 단축, 데이터 5%로 75.8% | LIBERO | [노트](../2026/ICLR/2026_ICLR_Spatial-Forcing-Implicit-Spatial-Representation-Alignment/04_evaluation.md) 7–8쪽 |
| pr-1226 (초록 확인) | GR00T-N1.5와 VGGT 결합 분석 | RoboCasa·LIBERO·G1 | [노트](../2026/ECCV/2026_ECCV_Understanding-the-Impact-of-Geometric-Foundation-Models-on/01_overview.md) |

현재 최고 수준: 같은 1.8B 모델에서 3D만 넣으면 2D와 비슷하고 융합에서만 이득이 났으며(pr-0168), 높이 변화에서 2D가 실패한 사례(pr-0272)에는 높이를 다양화한 2D 대조가 없다 [관측].
블라인드 스팟: 없음
병목: 예 — T3-E2·E3가 의존하고, T2-E를 필수로 올릴지가 이 노드에 달려 있다

#### T3-E2. 실제 깊이 입력 오류(구멍·잡음)에서도 3D 이득이 남는다
의존: T3-E1
판정: 학습과 배포의 깊이 원천(센서 깊이·추정 깊이)을 엇갈려도 RGB 전용 정책보다 나쁘지 않은지 본다.
상태: partial — 여러 원천을 섞어 학습하면 원천 차이를 일부 줄이고, 투명·반사 물체의 깊이 구멍 조건은 측정되지 않았다(open).
검증 단계: 테스트베드 — 시뮬레이션 재현 불가 요인: 센서 깊이 구멍·잡음 → 대체 벤치마크: 없음(레지스트리에 없음)
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0168 | 여러 원천의 점군을 섞어 학습하면 RealSense 단독 학습보다 높음 | 단일 실물 팔, zero-shot 시험 세트 4개 | [노트](../2026/ICML/2026_ICML_Any3D-VLA-Enhancing-VLA-Robustness-via-Diverse-Point-Cloud/04_evaluation.md) 7쪽 §6.1.3, 8쪽 §6.3 |
| pr-0926 | 단일 시점 점군으로 실물 4과제 85% | 과제당 시연 40개 | [노트](../2024/RSS/2024_RSS_3D-Diffusion-Policy-Generalizable-Visuomotor-Policy-Learni/04_evaluation.md) 1·7쪽 §V |

현재 최고 수준: 깊이 원천을 섞어 학습하면 원천 차이를 일부 줄인다(pr-0168) [관측]. 투명·반사 물체의 깊이 구멍에서 3D 이득을 잰 결과는 없다.
블라인드 스팟: 없음
병목: 아니오

#### T3-E3. 3D/4D 분기를 기준 2·3의 예산 안에서 돌린다
의존: T3-E1, T2-B
판정: 3D 분기를 포함해 1B 이하, 추론 메모리 8 GB 이하, 적응 학습과 동시에 돌 때 10 Hz 이상인지 본다. T2-B와 겹치는 부분 중 3D 분기가 더하는 비용만 다룬다.
상태: partial — 20–57 Hz 보고는 1B를 넘는 모델이고 학습을 함께 돌리지 않은 조건이다.
검증 단계: RTX 5090에서 시뮬레이션 실행 중 측정 — 시뮬레이션 재현 불가 요인: G1 탑재 실행 → 대체 벤치마크: 없음(실물에서 확인)
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0880 | 추론 8.5 GB, 약 20 Hz | RTX 4090 | [노트](../2025/RSS/2025_RSS_SpatialVLA-Exploring-Spatial-Representations-for-Visual-La/04_evaluation.md) 5쪽 |
| pr-0086 | 약 12.8 GB, 약 57 Hz | RTX 4090, 실물 평가 | [노트](../2026/ICLR/2026_ICLR_From-Spatial-to-Actions-Grounding-Vision-Language-Action-M/04_evaluation.md) 17쪽 |
| pr-0168 | 1.7–2.0 FPS | RTX 3090 | [노트](../2026/ICML/2026_ICML_Any3D-VLA-Enhancing-VLA-Robustness-via-Diverse-Point-Cloud/04_evaluation.md) 7–8쪽 표 4 |
| pr-0164 | 0.76B 4D 흐름 모델이 예측 1회를 1초 안에 | 실물 | [노트](../2026/ICML/2026_ICML_RoboFlow4D-A-Lightweight-Flow-World-Model-Toward-Real-Time/04_evaluation.md) 8쪽 |

현재 최고 수준: 3D 분기를 가진 VLA는 RTX 4090에서 약 20–57 Hz로 돌지만 메모리가 8.5–12.8 GB이고, 학습을 함께 돌린 측정은 없다 [관측].
2026-12-05 추가 [외부]: 기하 인지 시각 인코더를 비슷한 과제 성능에서 약 5배 빠르고 메모리 63% 적게 만든 결과가 있다(ACT·Diffusion Policy, [arXiv:2509.15880](https://arxiv.org/abs/2509.15880), 초록).
블라인드 스팟: 없음
병목: 예 — T3-E4가 의존

#### T3-E4. 관측 이력·4D 정보가 가림·시야 밖 상황에서 행동을 바꾼다
의존: T3-E3
판정: 이력을 가리거나 바꾸면 행동이 달라지고, 1B 이하에서 이력 없는 대조보다 높은지 본다. 장면 수준 기억만 다루고 물체 하나의 추적은 T3-F2에 둔다.
상태: partial — InternVL-4B·VGGT 기반 모델에서만 확인됐다.
검증 단계: 시뮬레이션·벤치마크([RoboCasa](../synthesis/BENCHMARKS.md#bm-robocasa) GR1 시야 밖 과제) — 시뮬레이션 재현 불가 요인: 없음 → 대체 벤치마크: 없음
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0119 | 이력이 없으면 장기 과제의 둘째 단계에서 실패, 기억 뱅크 샘플링이 0.866으로 최고 | InternVL-4B, LIBERO-Spatial | [노트](../2025/NeurIPS/2025_NeurIPS_4D-VLA-Spatiotemporal-Vision-Language-Action-Pretraining-w/04_evaluation.md) 8쪽, 15쪽 표 8 |
| pr-0156 | 고정 머리 카메라는 목표가 시야를 벗어나면 실패하고 공간 기억이 이를 해결 | 실물 시야 밖 과제, RoboCasa GR1 | [노트](../2026/ICML/2026_ICML_Spatial-Memory-for-Out-of-Vision-Manipulation-in-Vision-La/04_evaluation.md) 7쪽 §4.3, 20쪽 |

현재 최고 수준: 4B·VGGT 기반에서 이력·공간 기억이 시야 밖 조작 실패를 줄였다 [관측]. 1B 이하에서는 측정되지 않았다.
블라인드 스팟: 없음
병목: 아니오

### T2-F. (optional) 조작 대상 물체의 6D 자세를 추정·추적해 행동과 성공 판정에 쓴다
필요성: optional. 이유는 T2-E와 같다.
의존: 없음. T2-A·C·D를 돕는다.
판정 기준: 정밀 배치·대칭 물체·적응의 성공 판정에서 기준 1·5를 만족하지 못하고 그 원인이 물체 상태 부재로 확인되면 필수로 올린다.

#### T3-F1. CAD 없이 처음 보는 물체의 6D 자세를 추정한다
의존: 없음
판정: 추정 자세를 쓴 성공률이 정답 자세를 쓴 성공률보다 5%p 넘게 낮지 않다.
상태: partial — 추정 정확도는 올랐지만 과제 성공률과의 연결은 측정되지 않았다.
검증 단계: 추정기는 [YCB-Video·YCBInEOAT](../synthesis/BENCHMARKS.md#bm-ycb-pose), 정책 연결은 [RoboTwin 2.0](../synthesis/BENCHMARKS.md#bm-robotwin2)의 정답 자세 대조 — 시뮬레이션 재현 불가 요인: 실제 질감·재질 → 대체 벤치마크: [YCB-Video·YCBInEOAT](../synthesis/BENCHMARKS.md#bm-ycb-pose)(실물 RGB-D, 추정 지표만)
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-1210 | 부분 참조만으로 자세 추정과 형상 완성 | YCB-Video·YCBInEOAT·HO3D, ADD-S AUC, 과제 성공률은 재지 않음 | [노트](../2025/CVPR/2025_CVPR_UA-Pose-Uncertainty-Aware-6D-Object-Pose-Estimation-and-On/04_evaluation.md) PDF 7–8쪽 |
| pr-0177 | CAD 없이 물체 상태 갱신(초기 다시점 스캔은 필요) | 실물, Tier 1 24/25·Tier 2 20/25 | [노트](../2025/ICRA/2025_ICRA_Persistent-Object-Gaussian-Splat-POGS-for-Tracking-Human-a/04_evaluation.md) 6쪽 |
| pr-1207 (초록 확인) | CAD 또는 참조 영상으로 미지 물체 자세 추정·추적 | BOP류 데이터셋 | [노트](../2024/CVPR/2024_CVPR_FoundationPose-Unified-6D-Pose-Estimation-and-Tracking-of/01_overview.md) |

현재 최고 수준: CAD 없는 추정기는 추정 지표로만 평가됐고, 물체 상태 갱신을 정책에 쓴 사례(pr-0177)는 초기 다시점 스캔을 전제한다 [관측].
블라인드 스팟: 없음
병목: 예 — T3-F2·F3·F4가 의존

#### T3-F2. 손·그리퍼에 가려도 추적을 유지·회복하고 제어 주기 안에서 돈다
의존: T3-F1
판정: 가림 구간에서 성공률 하락이 5%p 이하이고, 추적기와 정책을 합쳐 10 Hz 이상이다.
상태: partial — 촉각을 더하면 가림을 견디지만, 시각만 쓰는 완전 가림과 추적기·정책을 같은 연산에서 함께 돌린 주기는 보고되지 않았다.
검증 단계: 시각 가림은 시뮬레이션, 촉각은 테스트베드 — 시뮬레이션 재현 불가 요인: 촉각 접촉 → 대체 벤치마크: [YCB-Video·YCBInEOAT](../synthesis/BENCHMARKS.md#bm-ycb-pose)(손에 든 물체 추적), HO3D·FeelSight(행 없음)
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0892 | 시각·촉각 추적이 FoundationPose보다 평균 성공률 40% 높음, 32 FPS | 실물 양팔 전달 | [노트](../2025/RSS/2025_RSS_V-HOP-Visuo-Haptic-6D-Object-Pose-Tracking/04_evaluation.md) 7쪽 그림 4, 8쪽 표 VI |
| pr-0177 | 가려진 부분도 이전에 본 기하로 파지, 추적 5 Hz | RTX 4090 | [노트](../2025/ICRA/2025_ICRA_Persistent-Object-Gaussian-Splat-POGS-for-Tracking-Human-a/04_evaluation.md) 4쪽 그림 3 |
| pr-1243 | 시뮬레이션에서 학습한 시각·촉각 손안 자세 추정 | 실물 촉각 영상 | [노트](../2025/CoRL/2025_CoRL_UniTac2Pose-A-Unified-Approach-Learned-in-Simulation-for-C/04_evaluation.md) PDF 7쪽 |

현재 최고 수준: 촉각을 더한 추적이 시각 전용 추적기보다 양팔 전달 성공률을 높였고(pr-0892), POGS의 시각 추적은 RTX 4090에서 5 Hz다(pr-0177) [관측].
블라인드 스팟: 없음
병목: 예 — T3-F4·F5가 의존

#### T3-F3. 대칭·다봉 자세를 행동 선택에 반영한다
의존: T3-F1
판정: 대칭 물체 부분집합에서 다봉 자세를 쓸 때와 단일 추정값을 쓸 때의 성공률을 비교한다.
상태: open — 관련 근거가 모두 초록 확인 수준이다.
검증 단계: 시뮬레이션 — 시뮬레이션 재현 불가 요인: 없음 → 대체 벤치마크: 없음
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-1220 (초록 확인) | 다봉 자세에서 과제 성공 평가 | YCB 물체 5종 | [노트](../2025/Industrial-Robot/2025_Industrial-Robot_Robotic-task-success-evaluation-under-multi-modal-non-para/01_overview.md) |
| pr-1211 (초록 확인) | 대칭에 따른 다중 해 생성 | Omni6DPose | [노트](../2025/NeurIPS/2025_NeurIPS_RFMPose-Generative-Category-level-Object-Pose-Estimation-v/01_overview.md) |

현재 최고 수준: 본문으로 확인한 결과가 레지스트리에 없다(두 논문 모두 초록 확인).
블라인드 스팟: 없음
병목: 아니오

#### T3-F4. 자세를 정책 입력에 쓰고, 자세 오차가 성공률로 어떻게 전파되는지 안다
의존: T3-F1·F2
판정: 자세에 잡음을 개입해 얻은 오차–성공률 곡선과, 2D 대조 대비 이득을 본다.
상태: partial — 단일 팔 실물에서 이득이 있고, 오차 전파 곡선은 측정되지 않았다.
검증 단계: 시뮬레이션·벤치마크([RoboTwin 2.0](../synthesis/BENCHMARKS.md#bm-robotwin2)) — 시뮬레이션 재현 불가 요인: 없음 → 대체 벤치마크: 없음
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-1092 | 자세를 관측하는 잔차 RL로 고정 VLA를 보정해 42%→76% | Franka FR3 5과제, 자세 오차를 모사한 시뮬레이션에서 학습 | [노트](../2026/CoRL/2026_CoRL_Object-Centric-Residual-RL-for-Zero-Shot-Sim-to-Real-VLA-E/01_overview.md) PDF 3–7쪽 |
| pr-0345 | 물체 중심 3D 의미 흐름으로 자세 인지 조작 | RoboTwin 5과제, 시드 3개, DP·DP3 대비 | [노트](../2025/CVPR/2025_CVPR_G3Flow-Generative-3D-Semantic-Flow-for-Pose-aware-and-Gene/04_evaluation.md) 6쪽 |
| pr-1212 (초록 확인) | 자세 토큰으로 사전학습한 VLA | RoboTwin 2.0·LIBERO | [노트](../2026/RSS/2026_RSS_Universal-Pose-Pretraining-for-Generalizable-Vision-Langua/01_overview.md) |

현재 최고 수준: 물체 자세를 관측하는 잔차가 단일 팔 실물 성공률을 42%에서 76%로 올렸지만, RL 잔차·시뮬레이션 학습의 효과와 섞여 있다 [관측].
블라인드 스팟: 없음
병목: 예 — T3-F5가 의존

#### T3-F5. 자세를 적응의 성공 판정·보상 신호로 쓴다
의존: T3-F1–F4 — T3-D2의 물체 상태 분기다.
판정: 시뮬레이션 정답 성공 대비 오검출률과, 그 신호로 갱신했을 때의 적응 이득을 본다.
상태: open — 자세를 적응 보상으로 쓴 직접 결과가 없고, 규칙 기반 사용 사례 하나뿐이다.
검증 단계: 시뮬레이션 → 테스트베드 — 시뮬레이션 재현 불가 요인: 실물 추정 오차에 따른 오검출 → 대체 벤치마크: 없음
대표 논문:
| ID | 해결한 것 | 검증 조건 | 근거 위치 |
|----|-----------|-----------|-----------|
| pr-0892 | 실시간 자세로 파지 실패를 감지해 재시도(규칙 기반) | 실물 양팔 전달 | [노트](../2025/RSS/2025_RSS_V-HOP-Visuo-Haptic-6D-Object-Pose-Tracking/04_evaluation.md) 7쪽 §B |
| pr-1025 (초록 확인) | 학습한 성공 분류기로 실물 자동 평가 | 실물 | [노트](../2025/CoRL/2025_CoRL_AutoEval-Autonomous-Evaluation-of-Generalist-Robot-Manipul/01_overview.md) |

현재 최고 수준: 자세로 실패를 감지해 재시도한 규칙 기반 사례 하나뿐이다(pr-0892) [관측].
블라인드 스팟: 없음
병목: 아니오 — T2-D는 T3-D2로 판정하고 F5는 그 한 분기다

---

## 변경 기록
- 2026-12-05: T1 잠정안을 기록했다(사용자 초안을 문제 방향과 성공 기준 수준으로 다듬음). Tier 2는 쓰지 않았다 — 사용자 확정 전.
- 2026-12-05: 사용자 결정 반영 — 작아서 열리는 능력을 로봇 위 적응으로 정함, RL·3D/4D는 Tier 2 후보로 내림, G1 하체 WBC 허용. 성공 기준 수치가 미정이라 잠정 유지.
- 2026-12-05: 성공 기준 1–5에 top-tier 평가 관행 기반 제안값과 실물 범위 제안을 넣음. 사용자 확정 전이라 잠정 유지.
- 2026-12-05: 사용자 확정 — T1 잠정 표시를 지움. 성공 기준 값은 작업값으로 두고 결과에 따라 조정. 실물 기준(시행 수·개입·리셋·통신 지연)은 L3 P3에서 정하기로 해 성공 기준에서 뺌. 물체 6D 자세를 Tier 2에 넣기로 함.
- 2026-12-05: Tier 2 확정 — T2-A–D(필수), T2-E·F(optional). Tier 3는 아직 쓰지 않음.
- 2026-12-05: 기준 2 조정 — 추론 8 GB와 학습 28 GB 상한을 합치면 RTX 5090(32 GB)을 넘어 기준 3의 동시 실행과 모순되어, 적응 중 합계 peak 30 GB 상한을 더함.
- 2026-12-05: Tier 3 확정 — T2-A 4, B 3, C 5, D 5, E 4, F 5개(사용자 확정). T2-E의 카메라 시점 노드를 T3-C3에 합치고 E 번호를 다시 매김. D1을 VLM 기반 1B 이하·사람 개입 없는 자기 경험 RL로 좁힘(ConRFT의 기반이 Octo-small임을 원문 §V로 확인).
- 2026-12-05: T3-D1에 pr-1261(arXiv:2609.28838 정식 등록)과 BS-001을 연결 — D1 블라인드 스팟 진단.
- 2026-12-05: synthesis 추가 조사 반영 — T3-A1·A2·A3·B2·C1·C2·C3·D1·D2·D3·D4·D5·E3의 현재 최고 수준에 [외부]·초록 근거 한 줄씩 추가, T3-C2 대체 벤치마크에 SIMPLE, T3-D3에 CRONOS 추가. 모두 미등록 초록 근거라 상태·병목 판정은 바꾸지 않음. 논문은 [candidates.md](./candidates.md)에 있다.
- 2026-12-07: T3-A5(optional)를 추가했다 — 같은 추론 지연 예산에서 소형 정책의 다중 표본·선택 대 대형 단발 추론. 두 번째 블라인드 스팟 후보 비교에서 사용자가 정했다. 상태는 open이고 BS-002(motivation)를 연결했다. 대표 논문 다섯 편의 지연·크기 조건은 원문에서 확인했다(노트에 없는 수치는 원문 위치로 적음).
- 2026-12-11: T4-C4a(optional)를 T3-C4 아래에 추가했다 — 재표적화한 사람 영상의 관측·행동·물체 정합. t03 단계 1′ 판정(5행) 뒤 사용자가 주 진단을 이 노드(B)로 정하고 위치를 C4 하위로 정했다. 상태는 open이고 BS-003(motivation)을 연결했다. 대표 논문 pr-1263(HuRo)을 같은 날 등록했다.
- 2026-12-16: T3-B1의 현재 최고 수준 아래에 자체 측정을 [관측 실행]·[추론] 두 줄로 더했다 — t04 단계 0 a와 이어 한 탐색 측정(실행 경로별 지연 분해, 사전 기록 없음). 위치는 사용자가 정했다. 정책 호출 지연만 재서 판정 기준(관측–명령 p95)에 답하지 않으므로 상태·병목은 그대로다.
- 2026-12-23: Tier 1 방향 결정을 보류했다(사용자 결정). 문장과 성공 기준은 바꾸지 않았고, 이유와 다시 볼 조건을 T1 아래에 적었다. T3-C2에 후보 1의 결과(이번 조건에서 효과 없음)를 한 줄 더했다. 상태·병목은 그대로다.
- 2026-12-24: T1을 새로 정하고(사용자 확정) T2-G~J를 더했다. 옛 T1과 T2-A~F는 "이전 트리"로 덮어 두었다. 노드 ID, 상태, 제목은 바꾸지 않았다. 이유: 옛 방향의 토픽(t03·t04·t05)이 모두 park됐고, 사용자가 주 진단을 휴머노이드 이동 조작에서 VLA의 실패 원인으로 정했다. 같은 날 앞선 안(VLA·WAM·agentic을 같은 장면에서 비교)은 VLA를 먼저 깊게 보고 WAM은 원인을 찾은 뒤 더하는 것으로 좁혔다. T3-H3은 범위 밖으로 표시하고 T3-J3을 더했다.
