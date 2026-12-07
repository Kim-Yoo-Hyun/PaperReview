# VLA 경량화와 실행 비용

2026-12-02 현재 원장 연결 교정. 가져온 비교 문서의 **32편**과 저자 보고값을 보존하고, [현재 원장](../work/sources/papers.json) 1,260편에서 기존 안정 ID 21개와 외부 문헌 11편의 구분을 대조했다. 원문 32편 전체의 재검토를 이번 정리에서 수행한 것은 아니다. 2024–2026년 연구를 중심으로 하되 SARA-RT의 최초 공개는 2023년이다. 방법·수치는 아래에 고정한 저자 원문 판본을 기준으로 하며, 발표 상태는 공식 게재처 또는 명시한 저자 배포처에서 확인했다. 수치는 모두 **저자 보고값**이고 이 저장소에서 재현한 결과는 아니다.

이 문서는 [통합 VLA의 행동 공간과 한계](./04-1_vla_action_space.md)를 비용 관점에서 보완한다. 경량화 비교에는 일반적인 위치·관절 명령 VLA도 포함한다. Consistency Policy·SAIL은 언어 조건이 없는 인접 기준선, RLinf-VLA는 학습 시스템, EXPO-FT·Real-Time EXPO-FT는 추가 정책·가치함수를 사용하는 학습 방법, E25–E27은 배포 성능 분석이다. A²C²도 별도 보정 헤드를 추가하므로 32편 모두를 단일 통합 제어 VLA로 분류하지 않는다. 외부 11편은 이 비교 문서에 수록했으며 레지스트리 등록·읽기 등급은 별도다.

## 핵심 흐름

**경량화는 모델 크기, 추론 연산, 행동 실행, 학습·운영 비용을 함께 보는 방향으로 확장되고 있다.** 작은 기반 모델과 행동 헤드의 연결, 필요한 시각·언어 연산의 선택, 수치 정밀도 축소, 행동 생성과 실행의 시간 배분을 함께 연구한다. [SmolVLA][E01] · [VLA-Adapter][E03] · [AC²-VLA][E08] · [QVLA][E11] · [OFT][E14] · [RTC][E19] · [PaceVLA][E20]

π₀·π₀.₅는 연속 행동 생성과 범용성의 핵심 기준선이다. 여기에 **OpenVLA-OFT, SmolVLA, TinyVLA, VLA-Adapter**를 더하면 크기·구조·학습 부담의 비교가 넓어진다. 힘·촉각 통합 연구와 연결할 때는 경량화 후 접촉 순간에 관측을 얼마나 자주 반영하는지, 힘에 민감한 행동 성분을 보존하는지까지 봐야 한다. 현재 조사된 효율화 논문의 상당수는 일반 조작 성공률을 검증하므로, 그 결과만으로 목표 힘·강성·전신 균형의 보존을 주장할 수는 없다. 이는 두 문헌군을 대조한 **종합 해석**이다.

## 비용의 측정 범위

| 비용·기능 | 함께 기록할 값 | 해석 기준 |
|---|---|---|
| 모델 규모 | 전체 파라미터, VLM 백본, 행동 헤드, 학습 가능한 파라미터 | 0.5B **백본**과 0.45B **전체 모델**은 분모가 다르다. LoRA는 학습 상태를 줄여도 전체 추론 가중치를 없애지는 않는다. |
| 메모리 | 가중치 저장량, 실행 시 최대 VRAM, KV·활성값·컴파일 작업 공간 | 저비트 가중치의 압축률과 전체 실행 메모리의 감소율을 구분한다. |
| 정책 지연 | 시각 인코더, VLM, 행동 헤드, 전체 정책 호출, 전처리·통신 | 행동 헤드의 가속률을 전체 로봇 시스템의 가속률로 옮기지 않는다. GPU·정밀도·batch·영상 수·청크 길이를 함께 본다. |
| 처리량과 반응성 | 초당 생성 행동 수, 정책 호출 빈도, 관측 갱신, 실제 제어기 주파수 | 길이 H인 청크를 T초에 생성하면 처리량은 H/T지만, 그 H개 행동이 모두 새로운 관측을 반영한 것은 아니다. |
| 실행 성능 | 성공률, 실패 유형, 과제 완료 시간, 성공/시간, 접촉·복구 지연 | 성공한 시행의 평균 시간만으로 실패·재시도 비용을 평가하지 않는다. |
| 학습 비용 | GPU 종류·대수·시간, 사전학습/미세조정/증류 구분, calibration·교사 생성 비용 | 공개 체크포인트 재사용 시의 비용과 처음부터 구축할 때의 비용을 나눈다. |
| 실물 데이터 | 시연·온라인 상호작용 시간, 사람 개입·리셋·평가 시간 | 로봇 상호작용 20분이 전체 준비·학습 20분이라는 뜻은 아니다. |
| 전력·운영 | 평균/최대 전력 W, 에너지 J/호출 또는 J/성공, 발열·전력 모드 | 메모리나 FLOPs 감소만으로 전력·배터리 개선을 확정하지 않는다. |
| 금전·센서 | GPU 사용료, 센서 구매·통합비, 인건비, 실패·리셋 비용 | 본 조사에서는 통화로 환산할 근거가 충분하지 않아 GPU-hour·시간·메모리·에너지로 기록한다. |

**세 개의 시간 길이도 구분한다.** 생성 청크 길이 H, 다음 관측을 반영하기 전 실제 실행하는 길이 E, diffusion/flow의 생성 반복 수 N은 서로 다른 변수다. H/T가 커져도 E가 길어지면 접촉·미끄러짐·장애물 변화에 대한 수정은 늦어질 수 있다. RTC의 겹친 청크 실행과 PaceVLA의 시간 해상도 선택은 이 문제를 서로 다른 방식으로 다룬다. [RTC §3–4][E19] · [PaceVLA §3][E20] · [Jetson 분석 §3.2][E27]

## 접근 방식

| 갈래 | 주로 줄이는 비용 | 추가로 필요한 것 | 기능과의 연결 |
|---|---|---|---|
| 작은 백본·행동 어댑터 | 모델 크기·메모리·학습·추론 | 작은 VLM에 맞는 학습과 행동 연결 | 언어 구분, 위치 정밀도, 일반화 |
| 토큰·깊이·시간별 연산 선택 | 중복 시각·언어 연산 | 캐시·선택 규칙 또는 router 학습 | 중요한 장면 변화와 접촉 단서 보존 |
| 양자화·저비트 학습 | 가중치·활성값 저장 및 일부 연산 | calibration/QAT, 실제 저비트 커널 | 작은 행동 오차의 폐루프 누적 |
| 행동 표현·생성 가속 | AR 순차 호출·denoising/flow 반복 | 토크나이저, 병렬 학습, 증류 또는 반복 수 변경 | 동작 다양성·정밀도·긴 태스크 성공 |
| 실행·추론 시간 배분 | 정책 대기·행동 실행·추론 토큰 | 비동기 실행, 시간 모드, 잠재 추론 학습 | 반응성, 청크 연결, 작업 속도 |
| 학습·상호작용·센서 비용 | GPU 유휴 시간·로봇 시행·센서 의존 | 시스템 구성, 사람 개입, 학습 시 추가 센서 | 샘플 효율, 복구, 접촉 정보 |
| 배포 측정·검증 | 잘못된 최적화 선택으로 드는 비용 | 같은 환경의 기준선과 폐루프 측정 | 메모리 이득이 실제 성공·시간·에너지로 이어지는지 |

### 1. 작은 백본과 행동 연결

| 논문·원문 위치 | 방법과 비용 | 기능적 결과·평가 | 저자 한계·후속 방향 또는 확인 범위 |
|---|---|---|---|
| **E01 SmolVLA** — v1 §3–5.1 | 약 **0.45B 전체 모델**. 작은 VLM, 시각 토큰·층 축소, flow 행동 전문가와 비동기 실행을 결합한다. | 시뮬레이션과 SO100 실물 조작. 저가 기체·공개 데이터에 기반한 접근성과 실행 속도를 함께 다룬다. | **저자:** 사전학습 기체·데이터 다양성, 짧은 태스크, OCR 중심 VLM의 제약. 다기체·다중 모달리티·장기 태스크·RL 확장이 후속 방향이다. [원문][E01] |
| **E02 TinyVLA** — v5 §III–V | 작은 VLM에 diffusion 행동 디코더와 LoRA. S/B/H 전체 크기는 **422M/740M/1.3B**. 대규모 로봇 사전학습 없이 적응하되 VLM 사전학습은 사용한다. | 시뮬레이션·실물. 실물 5개 과제 평균은 작은 모델부터 **23.3/77.4/94.0%**로 크기에 따른 기능 차이가 크다. | **저자 분석 §V-A:** 작은 모델의 언어 오해·위치 오류. 이 원문에서 독립적인 future-work 목록은 확인되지 않아 임의로 보충하지 않았다. [원문][E02] |
| **E03 VLA-Adapter** — v2 §3–4, §6, 부록 F | **0.5B 백본**의 여러 층 표현·action query를 Bridge Attention으로 행동 정책에 전달한다. 로봇 데이터 사전학습 의존을 줄인다. | LIBERO·실물; 백본 크기만으로 행동 품질이 결정되지 않는다는 비교. 백본 크기와 전체 파라미터 수는 다르다. | **저자 §6:** 작은 규모·제한된 로봇 사전학습으로 실물 일반화 개선 필요. VLM 조건 표현과 활용법, RL 등 학습 과정 확장을 제안한다. [원문][E03] |
| **E28 Knowledge Insulating VLAs** — v1 §5–7 | FAST 이산 행동·언어 예측과 연속 flow 행동 전문가를 공동 학습한다. **행동 전문가에서 VLM으로 가는 gradient만 차단**하며, VLM은 이산 행동·언어 손실로 계속 학습한다. | 학습 수렴·연속 행동 추론·언어 지식 보존을 함께 다룬다. 백본 전체를 동결하는 방법이나 파라미터 압축과 구별되는 π₀ 계열의 핵심 학습 기준선이다. | **저자 §7:** 이중 출력 학습의 계산 부담은 약 20% 늘지만 빠른 수렴으로 순수 diffusion VLA보다 총 학습 시간이 줄었다고 보고한다. 언어 지시 무시가 남으며 데이터 상관을 원인으로 추정한다. [원문][E28] |

### 2. 토큰·깊이·시간별 연산 선택

| 논문·원문 위치 | 방법과 비용 | 기능적 결과·평가 | 저자 한계·후속 방향 또는 확인 범위 |
|---|---|---|---|
| **E04 SARA-RT** — v1 §3–4.2 | 로봇 Transformer의 attention을 학습 가능한 효율적 kernel attention으로 바꾸는 **up-training**. | RT 계열의 영상 해상도·과거 프레임 활용과 연산량을 함께 다룬다. 같은 입력의 속도 비교와 더 풍부한 입력의 성공률 비교는 구별해야 한다. | **저자 §4.2.1·4.2.3:** 본 실험에서 ViT를 바꾸었으며 fuser 적용, 더 높은 해상도의 실제 활용을 후속으로 남겼다. [원문][E04] |
| **E05 DeeR-VLA** — v1 §3–5 | 여러 중간 층에서 행동을 예측하고 행동 일관성에 따라 조기 종료. 다중 exit 학습과 임계값 설정이 필요하다. | CALVIN에서 장기 명령 수행과 계산 예산을 비교한다. 어려운 상태에 깊은 계산을 배정하는 기준선이다. | **저자 §5:** 실물 검증이 남아 있고 시각 인코더 비용은 충분히 줄이지 못한다. 전체 모델 효율화·실물 확장이 후속이다. [원문][E05] |
| **E06 VLA-Cache** — v2 §3–5, 부록 A | 학습 없이 덜 변한 시각 토큰의 KV를 재사용하고 과제 관련 토큰·층별 갱신을 보존한다. | OpenVLA/LIBERO 및 Jaco2 실물. 반복 관측의 중복 계산을 줄인다. | **저자 부록 A:** 배경·물체가 많이 움직이면 재사용 가능 토큰이 줄어든다. 평가된 LLaMA2 계열 이외 구조로의 확장도 남는다. [원문][E06] |
| **E07 EfficientVLA** — v1 §3–4, 부록 C | 학습 없이 VLM 층·MLP 축소, 과제 관련성과 다양성을 고려한 시각 토큰 선택, 행동 생성기 중간 특징 캐시를 결합한다. | CogACT/SIMPLER에서 단일 부품 최적화보다 전체 병목을 함께 줄이는 접근. | **저자 부록 C:** 고정 캐시 간격의 속도–정확도 절충, CogACT 중심 검증. 적응적 캐싱과 다른 구조 확장이 후속이다. [원문][E07] |
| **E08 AC²-VLA** — v1 §3.2–3.4, §4–5 | 시각·언어·이전 행동 문맥으로 **학습한 router**가 토큰, 실행 층, 시간적 재사용을 공동 선택한다. 배포 시 토큰을 실제 제거하고 층을 건너뛴다. | SIMPLER의 행동 문맥 기반 연산 배정. FLOPs와 실제 지연을 함께 보고한다. | **확인 범위:** 시뮬레이션 결과이며, 실물 접촉·긴 운영 시간·전력까지 검증했다는 근거는 없다. 독립된 future-work 항목 대신 이 범위를 남긴다. [원문][E08] |
| **E09 APS-VLA** — v2 §3–5 | 행동 모방과 미래 시각 특징 예측으로 토큰 scorer를 학습한다. 배포 시 현재 관측에서 토큰을 고르며 미래 정답을 사용하지 않는다. | LIBERO 및 π₀.₅ 기반 실물 양팔·이동 조작 설정. 더 강한 pruning에서 성공률이 떨어지고 속도 이득은 포화된다. | **저자 §5:** 카메라별 적응적 예산과 시간적 재사용을 후속으로 제시한다. **확인 범위:** 실물 지연 측정은 2×RTX4090 워크스테이션이다. [원문][E09] |

### 3. 양자화와 저비트 학습

| 논문·원문 위치 | 방법과 비용 | 기능적 결과·평가 | 저자 한계·후속 방향 또는 확인 범위 |
|---|---|---|---|
| **E10 QuantVLA** — **v4** §3–4, 부록 E | 소량의 무라벨 calibration으로 attention 온도와 출력 스케일을 맞추는 PTQ. **LLM의 모든 linear와 DiT의 MLP**를 양자화하고, **DiT의 Q/K/V/O projection**은 부동소수점에 둔다(§4.2). | LIBERO에서 행동 품질을 보존하는 scale calibration을 검증한다. 약 70% 메모리 절감의 분모는 **양자화한 구성요소**다. | **확인 범위:** 전체 메모리·로봇 전력의 70% 절감으로 확대할 수 없다. v4를 사용하며 이전 초록의 수치와 섞지 않는다. 별도 저자 future-work 목록은 확인하지 못했다. [원문][E10] |
| **E11 QVLA** — v1 §3–4 | 채널별 최종 행동 오차 민감도로 **0/2/4/8/16bit**를 배분한다. 0bit pruning도 통합한다. projector·행동 헤드는 BF16으로 보존한다. | OpenVLA/OFT/UniVLA와 π₀ 실물. 로봇 행동을 기준으로 정밀도를 할당한다는 점이 일반 LLM 양자화와 다르다. | **확인 범위:** W4 설정도 모든 층·채널이 일률적 4bit라는 뜻은 아니다. calibration 분포·배포 커널이 결과에 영향을 준다. 후자는 방법의 적용 조건이며 저자의 명시적 미래 과제로 단정하지 않는다. [원문][E11] |
| **E12 BitVLA** — **v2** §III–VI | native 저비트 LLM과 시각 encoder의 quantize-then-distill, QAT를 사용한다. 주요 linear의 **삼진 가중치 W1.58·활성값 A8**; §III-A에는 입출력 embedding 예외가 있다. | v1보다 시각부까지 저비트화한 범위가 넓다. 시뮬레이션·Franka 실물; 학습을 포함한 저비트 설계의 기준선이다. | **저자 §VI:** 임의 FP 모델을 즉시 변환하는 PTQ로 쓰기 어렵고 더 큰 로봇 사전학습이 필요하다. 삼진×INT8 커널·하드웨어 공동 설계를 제안한다. [원문][E12] |

### 4. 행동 표현과 생성 가속

| 논문·원문 위치 | 방법과 비용 | 기능적 결과·평가 | 저자 한계·후속 방향 또는 확인 범위 |
|---|---|---|---|
| **E13 FAST** — v1 §4–7 | 연속 행동을 DCT와 BPE로 압축해 AR 모델에 적합한 토큰으로 표현한다. 시간적으로 상관된 행동을 덜 중복되게 학습한다. | 고주파·양팔 조작 및 큰 데이터에서 학습 수렴을 개선한다. **π₀-FAST의 학습 효율과 π₀의 추론 효율은 별개**다. | **저자 §7:** 정적 조작 중심 평가; 실물 이동 조작·손·휴머노이드 확장과 AR 추론 가속이 남는다. [원문][E13] |
| **E14 OpenVLA-OFT** — v2 §IV–V, §VIII | 병렬 행동 디코딩, 청크, 연속 L1 행동 헤드의 조합. 추가 영상·proprioception과 FiLM도 분석한다. | LIBERO와 양팔 ALOHA에서 성공률·속도를 함께 비교한다. diffusion을 반드시 사용해야 빠르고 정확한 것은 아니라는 직접 기준선이다. | **저자 §VIII:** 주로 과제당 한 행동 전략인 시연에서 검증했다. 다양한 해법의 분포 보존과 사전학습 단계의 적용 범위는 추가 확인이 필요하다. [원문][E14] |
| **E15 PD-VLA** — v2 §3.2–3.3, §4.4–5 | 청크 예측과 양방향 attention 학습을 결합하고 Jacobi 고정점 반복으로 여러 행동 토큰을 병렬 갱신한다. | CALVIN·실물 조작에서 안정적 청크와 생성 속도를 비교한다. AR 생성 순서를 줄이되 토큰 처리량과 실행 빈도는 다르다. | **저자 §5:** 병렬 디코딩의 불필요한 반복을 줄이고 고정점 수렴을 더 빠르게 하는 알고리즘·모델 개선을 제안한다. [원문][E15] |
| **E16 Consistency Policy** — v2 §3–5, 부록 A | diffusion 교사를 consistency student로 증류해 적은 호출로 행동 청크를 생성한다. **언어 VLA 자체는 아닌 기반 알고리즘**이다. | 시각 조작·실물 과제. 관측 처리부터 controller 전달까지의 지연도 측정한다. | **저자 §5:** 다중 행동 모드가 줄 수 있고 어려운 과제에서 정확도 저하가 남는다. 교사에 더해 학생을 학습하는 비용도 있다. 풍부한 분포의 표본화가 후속 방향이다. [원문][E16] |
| **E17 When One Step Is Enough** — v1 §3–5 | 기존 flow 정책 체크포인트에서 Euler step을 1회로 줄이는 **무재학습 기준선**. | 여러 VLA·시뮬레이터·실물에서 반복 수를 대조한다. 모델 크기·학습 성숙도·태스크 길이에 따라 성립 조건이 다르다. | **저자 §5:** 공개 체크포인트 선택 범위, 실물 동등성 검정의 한계, RL 미검증. 성공률이 유사해도 행동 다양성이 감소할 수 있다. [원문][E17] |
| **E18 VLA-SSD** — v1 §3–6 | Brownian 조건의 Itô flow map으로 한 번에 행동을 만드는 확률적 self-distillation 후 GRPO. 한 번 생성하면서 탐색을 유지하려는 방법이다. | LIBERO·MetaWorld; 행동 전문가 호출을 줄이고 RL에 쓸 근사 likelihood를 구성한다. | **저자 §6:** log-determinant 1차 근사, critic 기반 PPO 대비 최고 샘플 효율의 한계. 실물 RL 이전과 정밀 구간의 적응적 step 수를 후속으로 제안한다. [원문][E18] |

### 5. 실행 시간과 추론 시간의 배분

| 논문·원문 위치 | 방법과 비용 | 기능적 결과·평가 | 저자 한계·후속 방향 또는 확인 범위 |
|---|---|---|---|
| **E19 RTC** — v2 §3–4, §6 | 실행이 확정된 청크 앞부분을 고정하고 다음 청크를 inpainting으로 비동기 생성한다. 전환의 연속성과 통신·추론 지연을 함께 다룬다. | π₀.₅ 실물 과제에서 지연이 있어도 동작을 이어간다. 정책 한 번의 계산이 늘어도 작업 대기를 줄일 수 있다. | **저자 §6:** diffusion/flow 정책에 적용 범위가 한정된다. 다리 로봇 등 동적 실물 확장이 남는다. 별도 전신 균형 정책을 내재화했다는 증거는 아니다. [원문][E19] |
| **E20 PaceVLA** — v2 §3–4, 부록 C–D | 행동의 시간 해상도와 horizon을 여러 모드 중 선택한다. judge/router·모드별 decoder를 학습해 정밀 구간과 빠르게 이동할 구간을 구분한다. 여기서 quantization은 **시간적 행동 병합**이다. | Franka·OpenArm·ALLEX 상체 조작. 실행 속도·성공률을 평가하며, 성공한 시행의 시간과 실패를 반영한 처리량을 구별한다. | **저자 부록 D.3:** 시각 정렬 오류·가림은 시간 해상도만으로 해결되지 않아 깊이·촉각 확장을 제안한다. **조건:** 부록 C의 제어 gain·그리퍼 속도 설정까지 재현해야 한다. [원문][E20] |
| **E21 Fast-ThinkAct** — v2 §3–5 | 긴 언어 추론을 잠재 계획으로 증류하고 행동 정책을 조건화한다. 설명용 verbalizer와 실행에 쓰는 잠재 계획을 구분한다. | 조작·추론 과제에서 텍스트 사고 과정의 비용을 줄인다. 줄이는 대상은 reasoning 경로이며 모든 행동 헤드·제어 비용이 동일하게 줄지는 않는다. | **저자 §5:** 잠재 계획을 설명하는 텍스트의 환각 가능성. 더 grounded한 설명이 후속 방향이며, verbalizer의 오류가 행동에 직접 입력되는 구조는 아니다. [원문][E21] |
| **E29 SAIL** — v2 §4–5·7 | 행동 추론의 시간적 일관성, 제어기 변화에 덜 의존하는 목표, 적응적 실행 속도, 지연을 고려한 스케줄링을 결합한다. **비언어 IL 기준선**이며 실행·제어기 설정도 방법에 포함된다. | Diffusion Policy·ACT의 시연보다 빠른 실행을 시뮬레이션과 두 실물 로봇에서 평가한다. 모델 호출 가속과 로봇 동작 가속을 구분하는 기준선이다. | **저자 §7:** 제어기 동역학 변화는 다루지만 고속에서 바뀌는 로봇–물체 상호작용은 명시적으로 다루지 않는다. 알려진/학습한 동역학의 통합과 저수준 제어·행동의 동시 최적화를 후속으로 제시한다. [원문][E29] |
| **E30 Leave No Observation Behind — A²C²** — v1 §3–5·7 | 고정된 기본 정책의 청크·특징, **매 제어 단계의 최신 관측**, 청크 내 위치를 받아 잔차 행동을 출력한다. 기존 시연과 기본 정책의 예측으로 **보정 헤드를 추가 학습**하며 RL은 쓰지 않는다. | Kinetix·LIBERO-Spatial 시뮬레이션. RTC와 결합 가능하며 긴 청크 안에서도 새 관측을 반영한다. 추가 학습이 없는 방식이나 단일 VLA 내부의 제어 학습으로 분류하지 않는다. | **저자 §7:** 더 풍부한 언어, 분포 밖 조건, 더 동적인 과제의 확장 검증이 남는다. **조건 §3.1:** 보정 헤드 추론이 한 제어 간격 안에 끝나야 한다. 실물 검증은 보고하지 않았다. [원문][E30] |
| **E31 Same Path, Less Time — PTS** — v1 §4–6 | 고정 VLA에 결정론적 one-step 생성, 추론 중 진행한 만큼의 청크 진입, 이동 증분 합산, 그리퍼 동기화, 실행 속도 상한을 적용한다. **정책 재학습은 없지만** 액추에이터 특성 확인과 개발 세트의 속도 상한 선택이 필요하다. | π₀.₅·SmolVLA의 LIBERO 평가. 보존 대상은 우선 **명령 누적량**이며 실제 자세 경로의 보존은 액추에이터 선형성 등의 가정에 의존한다. | **저자 §6:** 주입 지연을 사용한 시뮬레이션만 평가했다. 서로 다른 행동 모드의 평균이 부적절할 수 있고, 이동 표적에서는 비동기 1배속보다 개선되지 않았다. 동적 과제의 속도 상한 선택·적응이 남는다. [원문][E31] |
| **E32 Real-Time EXPO-FT** — v1 §IV-B·V·VI, 부록 VII-E.2 | 비동기 VLA가 후보 청크를 만들고, **청크 실행 직전** 최신 관측으로 edit policy와 critic이 보정·선택한다. VLA도 prefix 조건을 포함해 갱신한다. | 동적 실물 조작과 시뮬레이션. 추가 actor·critic의 기여를 분리할 강한 기준선이다. 실물 설정은 VLA 후보 32개와 수정 후보 32개를 평가하므로 작은 editor만으로 전체 추론 비용을 설명할 수 없다. | **저자 §VI:** 사람 리셋과 과제별 성공 검출기 구축 부담이 남는다. 자동 리셋과 보상 설계가 후속이다. **구조:** 매 servo 단계의 보정이나 하나의 VLA 출력으로 모든 제어를 통합한 방법은 아니다. [원문][E32] |

### 6. 학습·상호작용·센서 비용

| 논문·원문 위치 | 방법과 비용 | 기능적 결과·평가 | 저자 한계·후속 방향 또는 확인 범위 |
|---|---|---|---|
| **E22 RLinf-VLA** — v3 §4–5, §9.2 | 시뮬레이션·rollout 추론·학습의 GPU 배치와 파이프라인을 공동 조절한다. 분리 배치와 동거 배치의 절충을 사용하는 시스템이다. | ManiSkill·LIBERO에서 RL 처리량·학습 시간을 비교한다. **모델 파라미터를 줄이는 알고리즘과는 측정 목표가 다르다.** | **확인 범위:** simulator·CPU/GPU 병목, GPU 대수에 따라 이득이 달라진다. 다중 H100 결과를 단일 소비자 GPU의 시간·금액으로 환산할 근거는 없다. [원문][E22] |
| **E23 EXPO-FT** — v2 §4–6, 부록 B.2 | 사전학습 VLA를 함께 갱신하며 residual edit policy, Q 기반 후보 선택, 사람 개입을 사용한다. 로봇 상호작용을 절약하는 RL 미세조정이다. | 정밀 삽입·동적 조작 등 8개 실물 과제에서 각 30/30 성공, 평균 온라인 데이터 19.1분. 독립적인 edit/Q 모듈이 있으므로 엄격한 단일 정책 비교에서는 별도 표시한다. | **저자 §6:** 사람이 수행하는 환경 리셋, 큰 VLA의 고빈도 학습·추론 비용. 자동 리셋과 계산 효율화가 후속이다. **해석:** 30/30이 모든 조건의 100% 성공을 보장하지는 않는다. [원문][E23] |
| **E24 FD-VLA** — v2 §III–V | 학습할 때 실제 힘으로 감독하고 배포 때 시각·상태에서 힘 표현을 추정하는 Force Distillation Module. 추가 force token을 행동 전문가에 통합한다. | 접촉 조작에서 **배포 시 힘 센서 의존**을 낮추는 기능·하드웨어 비용의 연결 사례다. | **저자 §V:** 다중 로봇 협력·범용 조작 확장. **종합 해석:** 추정 힘과 측정 힘의 정보량은 다르며, 실제 센서 구매·통합비 절감액이나 모든 미관측 접촉의 대체 가능성은 입증하지 않았다. [원문][E24] |

### 7. 실제 배포 비용의 검증

| 논문·원문 위치 | 분석 범위 | 주요 관찰 | 저자 한계·적용 범위 |
|---|---|---|---|
| **E25 LoopQ** — v1 §3–9, 부록 J | VLA 양자화의 성공률·분포 이동·지연·메모리·에너지를 엔진과 하드웨어별로 비교한다. | H100의 batch 1에서는 메모리를 줄인 양자화가 지연·에너지를 오히려 늘릴 수 있다. L4의 INT8 경로에서는 이득이 관찰되어 결과가 하드웨어에 의존한다. | **저자 §9.1:** 선택한 모델·커널·플랫폼·설정의 범위. 공개 구현 감사도 이 논문의 조사 시점에 대한 보고이며 현재 모든 배포 코드의 상태를 대신하지 않는다. [원문][E25] |
| **E26 Where Is VLA Inference Time Spent?** — v1 §3–6 | 7개 VLA, H100 NVL·A10G·Jetson Thor·RTX4090의 병목과 최적화 조합을 분석한다. | pruning, 캐시, 컴파일의 개선율을 단순 곱하면 실제 지연을 잘못 예측할 수 있다. 이미 줄어든 구성요소의 추가 개선 효과가 작아진다. | **측정 범위 §3.1:** CPU 전처리 이후부터 행동 출력까지의 시간이다. 로봇 폐루프 성공·접촉 안정성까지 실험한 논문으로 읽지 않는다. [원문][E26] |
| **E27 Do Inference Optimisations Survive the Closed Loop?** — v1 §3–5 | 한 SmolVLA 체크포인트의 부품→정책 호출→PC–Jetson 요청→LIBERO-Spatial 시행을 연결한다. | 생성·실행 스케줄 변경과 PTQ가 다른 결과를 낸다. PC 메모리 절감이 Jetson 요청 지연 개선으로 이어지지 않은 사례다. | **저자 §5.4:** 설정당 50시행, 한 체크포인트, 일부 장치·전력 모드 메타데이터 누락, 발열·전력 미측정. PC 시뮬레이터+Jetson 추론의 **HIL**이며 실물 로봇 전체의 온보드 배포가 아니다. [원문][E27] |

## 정량 비교의 기준점

다음은 **각 논문 내부의 비교**다. 행 사이에는 입력·체크포인트·제어기·GPU·타이밍 경계가 달라 속도 순위를 매기지 않는다. `pp`는 성공률의 퍼센트포인트 차이이고, `×`는 논문이 정의한 해당 측정량의 비율이다.

| 근거 | 조건·측정 경계 | 보고 수치 | 함께 볼 기능·비용 |
|---|---|---|---|
| [SmolVLA v1 §4.5–4.6][E01] | SO100, 동기/비동기, Pick-Place 10시행의 움직임 시작 이후 시간 | 평균 **13.75→9.70초** | 별도 3과제 평균 성공률은 **78.3→73.3%**. 시간 이득과 동일 성공률을 동시에 확정하지 않는다. |
| [TinyVLA v5 §V-C][E02] | NVIDIA A6000, 단일 추론 | 논문 표기의 TinyVLA-1B **14ms**, OpenVLA-7B **292ms** | 논문의 모델 호칭 1B와 전체 H 모델 1.3B를 구분한다. 같은 기능·데이터·모델 크기의 절제 비교는 아니다. |
| [SARA-RT v1 §4.2.3][E04] | TPU, 196 vision tokens, history 없음, 같은 기존 토크나이저 | forward **53.2→45.7ms** | 고해상도·history를 추가한 정확도 실험은 다른 입력 조건이다. |
| [VLA-Cache v2 §5.3.1][E06] | RTX4090, OpenVLA, LIBERO | 지연 **1.63×** 개선, FLOPs **27.31% 감소** | 성공률 **0.3pp 감소**. 동적인 배경에서는 캐시 적중률이 달라질 수 있다. |
| [EfficientVLA v1 §4.1–4.2][E07] | A40, CogACT/SIMPLER, 22층·56 visual tokens 구성 | **1.93×** 가속, FLOPs **71.1% 감소** | 평균 성공률 **0.6pp 감소**. 캐시·pruning 조합의 해당 operating point다. |
| [APS-VLA v2 §4.2.1][E09] | OpenVLA-OFT/LIBERO, 2개 시점·512개 토큰. 이 표의 GPU는 해당 절에서 확인되지 않음 | 128개: **68.75ms, SR 95.75%**; 64개: **66.21ms, SR 93.92%** | dense SR **97.0%**. 별도 실물 실험의 2×RTX4090을 이 표의 조건으로 대입하지 않는다. |
| [QVLA v1 §4.1][E11] | RTX4090, OpenVLA-OFT, nominal W4A4 혼합 정밀도 | VRAM **15.4→4.5GB**, **1.49×** 가속 | LIBERO SR **97.1→96.0%**. projector·행동 헤드의 BF16 보존과 채널별 bit 예산을 포함한 조건이다. |
| [BitVLA v2 §IV-C][E12] | A100, 100 queries, 224² 영상 3장+14D 상태, H=25 | **73ms, 341.1 actions/s**; 논문이 인용한 OFT+는 **321ms, 77.9 actions/s** | 기준선 수치는 OFT 논문에서 가져왔다. 동일 실행 환경에서 직접 재측정한 절제 결과로 간주하지 않는다. |
| [FAST v1 §6.5][E13] | 큰 데이터의 학습 수렴; 추론은 RTX4090, 1초 청크 | 약 **3배 적은 학습 step**; π₀-FAST **약 750ms**, π₀ **약 100ms** | 학습 수렴의 이득과 AR 추론의 비용이 함께 존재한다. step 감소를 전체 사전학습 비용 감소로 환산하지 않는다. |
| [OFT v2 §V-C, 표 II][E14] | A100, 224² 영상 1장, 100 queries | OpenVLA **239.6ms, 4.2 actions/s** → OFT **72.9ms, 109.7 actions/s**, H=8 | 약 **26×는 행동 처리량**. 같은 표의 LIBERO-Long SR은 **53.7→90.7%**. 관측 갱신이 109.7Hz라는 뜻은 아니다. |
| [Consistency Policy v2 부록 A][E16] | RTX3070Ti laptop, 관측→controller 전달 | 15-step DDIM **192ms** → CP **21ms** | 네트워크만은 **179→13.5ms**. 전체 경로와 network-only 가속률을 구별한다. |
| [One Step v1 §3.3·4, 부록 B][E17] | 같은 체크포인트의 step 비교; 36개 시뮬레이션 model–benchmark 조건. TOST 허용 범위: SR **±3pp**, CALVIN 평균 chain length **±0.15**, 차이의 **90% CI** | **23개 동등, 4개 다단계 우세, 2개 한 단계 우세, 7개 미결론** | 지정 범위 안의 실용적 동등성이다. 유의한 차이 부재나 모든 과제에서의 동일 성능을 뜻하지 않는다. |
| [VLA-SSD v1 §4.4, 표 4][E18] | π₀/LIBERO, 10-step 교사 vs 1-step Itô-LSD 학생의 action expert | **58.4→7.6ms, 7.7×**; SR **94.15→88.95%** | **−5.20pp = 약 −5.5% 상대 감소**. 전체 정책 가속률이 아니며 다른 π₀.₅ 체크포인트의 증류·RL 결과와 구별한다. |
| [RTC v2 §4.2][E19] | π₀.₅, H=50·dt=20ms·5 denoising steps | 기본 추론 **76ms**, RTC **97ms** | 호출은 더 비싸지만 실행과 추론을 겹친다. LAN **10–20ms**와 추가 지연 조건을 포함한 실물 평가다. |
| [PaceVLA v2 §4.2–4.3, 부록 C][E20] | RTX5090 100회 호출; 실물 Air Fryer는 별도 평가 | 호출 **40.07→42.15ms**; 성공 시행 평균 **24.6→14.6초**, SR **81.3→81.3%** | 네트워크 가속과 로봇 동작 가속의 차이를 보여준다. 해당 과제의 32시행과 제어기 설정에 한정한다. |
| [EXPO-FT v2 §5.4, 표 2·§6][E23] | 8개 실물 과제, 과제당 30회 평가 | 평균 온라인 로봇 데이터 **19.1분**, 각 **30/30 성공** | 사전학습·초기 시연·사람 리셋·학습 GPU 시간까지 합산한 총 비용은 아니다. |
| [LoopQ v1 §6][E25] | H100, π₀.₅, batch 1, 같은 GGML 엔진의 F16 vs AWQ W4/cuBLAS. **격리된 GPU 추론**: warm-up 10회 뒤 50회 측정 | **66.8→74.9ms**, **7.04→3.36GiB**, **13.8→15.9J/호출** | 이 행은 로봇 폐루프의 시간·에너지가 아니다. 메모리는 줄었지만 지연·에너지는 늘었다. §8의 L4에서는 일부 저비트 경로가 빨라졌다. |
| [Jetson 분석 v1 §4.2][E27] | PC 시뮬레이션+Jetson Orin Nano 추론, FP16 vs 혼합 PTQ 요청 | **825.1→1012.5ms**, SR **72→66%**, episode **36.2→38.9초** | PC policy-only에서 관찰한 저장량·peak memory 감소와 다른 측정 경계다. 설정당 50시행으로 기능 동등성을 확정하기 어렵다. |

**VLA-SSD의 체크포인트도 나눠 읽어야 한다.** 위 π₀ 결과와 별도로, full-demonstration π₀.₅는 증류 전후 **96.85→96.55%**로 0.30pp 감소한다. few-shot π₀.₅는 **77.1→68.6%**로 8.5pp 감소한 뒤, 추가 GRPO 학습을 거쳐 **93.0%**가 된다. 작은 증류 손실과 큰 RL 개선은 서로 다른 비교 조건이므로 하나의 무비용 가속 결과로 합치지 않는다. [VLA-SSD v1 §4.2·4.4][E18]

**학습 비용의 예외도 중요하다.** BitVLA v2는 VLM 학습에 8×H800×7일, VLA 사전학습에 16×H800×14일을 보고한다. 두 단계의 단순 합은 **6,720 GPU-hour**이며, 이는 본 문서의 계산값이다. 기반 LLM 사전학습과 후속 과제 미세조정 비용은 포함하지 않는다. 작은 배포 메모리와 작은 개발 비용은 별도로 평가해야 한다. [BitVLA §IV-A][E12]

<a id="feedback-cost"></a>
## 통합 제어와 피드백 비용

**생성 속도, 동작 속도, 새 관측에 대한 반응 속도는 각각 비교해야 한다.** 다음은 실행 구조를 읽기 위한 구분이다. 여기서 한 모델 내부의 행동 전문가와 별도 보정 정책의 차이는 [통합의 판정 기준](./04-1_vla_action_space.md#integration-criteria)을 따른다.

| 기준선 | 새 관측이 행동에 반영되는 경로 | 추가로 계산·기록할 비용 |
|---|---|---|
| [Knowledge Insulation §5–7][E28] | VLM과 연속 행동 전문가를 함께 학습한다. gradient 차단 자체가 더 잦은 실행 피드백을 만들지는 않는다. | 이산·연속 공동 학습의 비용과 수렴 시간. **VLM 동결**과 구별한다. |
| [RTC §3–4][E19] | 새 관측으로 다음 청크를 만들고, 이미 실행할 prefix는 고정한다. | 겹친 실행의 지연·청크 전환·취소할 수 없는 행동 길이. |
| [A²C² §3][E30] | 기본 청크를 유지하면서 매 제어 단계의 관측으로 별도 헤드가 잔차를 더한다. | 기본 정책의 학습 데이터에 대한 예측 생성, 보정 헤드 학습·실행, 최신 관측 처리. |
| [PTS §4–6][E31] | 새 청크 도착 시 경로와 진행도를 갱신하고, 그 사이의 시간 배분을 바꾼다. | 액추에이터 특성 확인·속도 상한 선택. 더 빠른 이동이 곧 더 빠른 폐루프 보정은 아니다. |
| [Real-Time EXPO-FT §IV-B·VI][E32] | 청크 실행 직전에 최신 관측으로 여러 후보를 보정하고 critic으로 선택한다. | 후보 생성·edit·Q 평가·온라인 RL·리셋·성공 검출기. 매 제어 단계의 보정과 구별한다. |

힘·강성·균형을 출력하는 정책에 적용할 때는 일반 성공률 외에 **어느 센서 경로를 압축했는지, 접촉 변화부터 첫 수정 명령까지의 지연, 힘 오차·최대 접촉력·균형 손실**을 확인해야 한다. 이는 조사 결과를 통합 제어에 연결한 **비교 기준**이며, 위 방법들이 이미 이 물리량의 보존을 입증했다는 뜻은 아니다. SAIL의 고속 로봇–물체 동역학 한계와 PTS의 액추에이터 가정은 실행 시간을 줄여도 접촉 결과는 달라질 수 있음을 보여준다. [SAIL §7][E29] · [PTS §6][E31] · [행동의 시간 범위](./04-1_vla_action_space.md#action-timing)

**배포 비교에서는 FP 기준선도 같은 엔진·컴파일 조건으로 맞춘다.** 학습 없는 pruning·PTQ·one-step도 calibration, 임계값 선택, 커널 변환·컴파일 비용은 별도로 남을 수 있다. 지연에는 전처리·전송 포함 여부를, 작업 효율에는 실패 시행·timeout·리셋 포함 여부를 명시한다. 메모리 감소율이나 이론 연산량에서 지연·전력·금액을 바로 환산하지 않는다는 것이 배포 분석 세 편을 함께 읽은 결론이다. [LoopQ §6–9][E25] · [병목 분석 §3–6][E26] · [Jetson 분석 §3–5][E27]

## 2026-12-05 추가 조사

### 범위와 검색

- 기간: 2026-12-02 정리 이후. arXiv 공개·갱신 2026-11-20~12-05를 중심으로 하고, 그 이전 공개라도 NeurIPS·CoRL 2026 채택이 OpenReview에서 확인된 미수록 논문을 더했다. 조사일 2026-12-05.
- arXiv API(제출일 2026-11-20~12-05): `(abs:"vision-language-action" OR abs:VLA) AND (abs:quantization OR abs:pruning OR abs:distillation OR abs:lightweight OR abs:efficient OR abs:compact OR abs:edge)` 93건, 같은 앞부분 `AND (abs:asynchronous OR abs:"real-time" OR abs:latency OR abs:streaming OR abs:"action chunk")` 86건, `AND (abs:"reinforcement learning" OR abs:RL) AND (abs:online OR abs:"real-world" OR abs:GPU OR abs:"on-robot")` 28건. cs.RO 목록(2026-11 전체, 2026-11-30~12-04)의 제목도 훑었다.
- OpenReview 검색(각 25건): `vision-language-action quantization`·`pruning`·`distillation efficient`·`lightweight VLA`·`asynchronous vision-language-action`·`real-time chunking`·`VLA inference latency`, 그리고 본문 외부 문헌의 이름별 게재 상태. arXiv ID는 WebSearch로 대응시켰다. CoRL 2026 공식 채택 페이지는 내장 문서라 읽지 못해 OpenReview 표기를 따랐다. arXiv MCP와 Semantic Scholar는 rate limit으로 쓰지 못했다.
- 아래 arXiv ID·제목은 export API `id_list`로 대조했다. 모두 원장 미등록 [외부]이며, 따로 적지 않은 수치는 초록 기준이다.

### 새로 확인한 흐름

- **작은 VLA의 성능 차이를 크기 대신 학습 조건으로 나눠 보는 통제 연구가 늘었다.** SimVLA는 한 번에 한 변수만 바꾼 절제에서 학습 동역학이 성능을 Δ≈54–94% 흔들고 구조 효과는 작으며, 작은 백본으로 LIBERO 98.6%를 보고했다(초록). What Makes an Efficient VLA는 백본 계열을 고정하고 행동 헤드를 바꿨을 때 언어 백본 마지막 층을 헤드에 복사하는 초기화가 가장 큰 요인이고, 규모 확장의 수익이 π 계열 크기 근처에서 급감한다고 보고했다(초록). When Does a Small VLA Pay Off는 PushT에서 같은 step이면 SmolVLA가 42% 대 10%로 앞서지만 같은 연산이면 Diffusion Policy와 같고, 기본 설정의 동결 시각 인코더가 픽셀 잡음·지시 제거에서 무너진다고 보고했다(초록). [외부] [SimVLA](https://arxiv.org/abs/2602.18224) · [What Makes an Efficient VLA](https://arxiv.org/abs/2609.13984) · [When Does a Small VLA Pay Off](https://arxiv.org/abs/2612.05650) · [SimVLA 2.0](https://arxiv.org/abs/2611.39682)
- **양자화는 2 bit 이하에서의 회복과 폐루프 calibration으로 옮겨 갔다.** ActQuant는 backbone 가중치만 3.0 bpw로 낮춰 OFT 95.0%·π₀.₅ 94.8%를 유지했고 projector·행동 헤드는 고정밀로 둔다(초록). Quantizing in the Loop는 양자화된 정책 자신의 rollout 상태로 calibration해 2 bit GR00T N1.7이 LIBERO-Plus 60.4%(FP 61.8%)라고 보고했다(초록). Two Bits per Weight는 W2A4 OFT를 RTX 3090 한 장 13.9시간, 과제당 시연 1개로 36.50%에서 74.67%까지 회복했다(초록). 반대로 [LoopQ][E25] 초록은 4 bit에서 RTN·AWQ·GPTQ가 VLA 전용 PTQ와 같거나 높다고 보고한다. [외부] [ActQuant](https://arxiv.org/abs/2605.24011) · [Quantizing in the Loop](https://arxiv.org/abs/2611.30178) · [Two Bits per Weight](https://arxiv.org/abs/2611.41603)
- **압축 대상을 정하는 기준이 오프라인 점수에서 폐루프 짝 시행으로 바뀌고 있다.** PruneCheck는 LLM 가지치기에서 가져온 Block Influence 선택이 한 과제군의 성공률을 100%에서 0%로 떨어뜨렸다고 보고하고, 같은 초기 상태의 짝 시행 검정으로 남길 연결을 고른다(초록). MOSAIC-VLA는 토큰 병합이 남은 시각 정보의 attention 질량을 줄이는 readout dilution을 분리했다. π₀.₅에서 카메라당 16토큰으로 균일 병합하면 12.0%이고, 병합 수의 로그를 attention logit에 더하면 67.5%였다(초록). [외부] [PruneCheck](https://arxiv.org/abs/2611.40453) · [MOSAIC-VLA](https://arxiv.org/abs/2611.40787)
- **청크를 하나씩 따로 디코딩하지 않는 스트리밍 실행이 등장했다.** FlashVLA는 노이즈 수준이 다른 청크 여러 개를 버퍼에 두고 함께 디코딩해, 한 step 비동기 지연에서 π₀.₅ 성공률을 유지하거나 높이며 소비자 GPU에서 30 Hz를 유지한다고 보고했다(초록, CoRL 2026). Realtime-VLA FLASH는 draft 모델과 행동 전문가 병렬 검증으로 평균 추론 58.0 ms를 19.1 ms로 줄였다(초록, NeurIPS 2026). Reflex는 KV cache를 정적·슬라이딩·동적 영역으로 나눠 50 Hz와 반응 지연 최대 54% 감소를 보고했다(초록). [외부] [FlashVLA](https://arxiv.org/abs/2608.27384) · [Realtime-VLA FLASH](https://arxiv.org/abs/2605.13778) · [Reflex](https://arxiv.org/abs/2607.14695)
- **개방루프 청크의 실패 위치가 접촉·분기 경계로 좁혀졌다.** Boundary Fragility는 매끄러운 구간보다 접촉 경계와 결정 분기 경계에서 실패가 몰린다고 보고했다. 경계에서만 개입해 비동기 완료율을 41.4%에서 90.6%로, 최대 반력을 452.9 N에서 183.6 N으로 바꿨다(초록). SPINDLE은 고정 VLA를 다시 부르지 않고 고유감각 오차로 다음 명령을 보정하며 step당 CPU 0.4 ms를 쓴다(초록). 두 방법 모두 VLA 밖의 실행 계층이다. [외부] [Boundary Fragility](https://arxiv.org/abs/2611.35684) · [SPINDLE](https://arxiv.org/abs/2611.41225)
- **실물 온라인 RL 시스템은 rollout과 학습을 겹치지만, GPU 한 장을 공유한 VLA 사례는 여전히 없다.** RAPolicy는 rollout과 학습을 동시에 돌려 1–2시간 안에 다과제 성공률을 52%에서 88%로 올렸지만(초록), 배치는 RTX 3090 8장 중 rollout 1장·학습 7장이다(HTML §IV-A3). D-VLA는 다중 GPU 비동기 RL 프레임워크다. ARISE는 고정 VLA 위에 작은 actor-critic을 두는 공개 RL Token 구현이 critic hacking으로 학습에 실패할 수 있다고 보고했다(초록). [외부] [RAPolicy](https://arxiv.org/abs/2609.22888) · [D-VLA](https://arxiv.org/abs/2605.13276) · [ARISE](https://arxiv.org/abs/2612.05720)

### 기존 서술의 보완·정정

- [판본과 레지스트리 연결](#판본과-레지스트리-연결)의 E12 BitVLA "arXiv 2025, 사용 판본 2026": OpenReview에 CoRL 2026 Spotlight로 표기돼 있다. [OpenReview](https://openreview.net/forum?id=mHCqiRUiHi)
- 같은 표의 E20 PaceVLA와 E18 VLA-SSD: 둘 다 OpenReview에 ICLR 2027 심사 중 제출본이 있어 게재처는 arXiv로 둔다. VLA-SSD의 제출본 제목은 "Stochastic Self-Distillation for Vision-Language-Action Models"로 arXiv 제목과 다르다. [PaceVLA](https://openreview.net/forum?id=aL4SasjCZg) · [VLA-SSD](https://openreview.net/forum?id=agAYrWnnN9)
- [§7](#7-실제-배포-비용의-검증)의 E25 LoopQ: 이름이 같은 별개 논문이 2026-11-23 공개됐다. arXiv:2611.30178 "Quantizing in the Loop"는 방법 이름이 LoopQ인 on-policy 2 bit 양자화이며 E25 벤치마크와 합치지 않는다. E25 행에는 4 bit에서 일반 PTQ가 VLA 전용 PTQ와 같거나 높다는 초록 결론이 빠져 있다. [E25 초록](https://arxiv.org/abs/2611.05093)

### 추가 비교표

| 논문 | 공개·게재 | 바꾼 것 | 평가 조건 | 근거 |
|---|---|---|---|---|
| SimVLA | arXiv 2602.18224v3 · NeurIPS 2026 poster(OpenReview) | 작은 VLM과 경량 연속 행동 헤드에서 한 번에 한 변수만 바꾼 절제 | LIBERO·CALVIN·WidowX·Google Robot, 실물 held-out 장면 | [외부] [초록](https://arxiv.org/abs/2602.18224) |
| What Makes an Efficient VLA? | arXiv 2609.13984v2 | SigLIP2·Qwen2.5 백본과 학습 파이프라인을 고정하고 행동 헤드 설계·모듈 규모를 장치 지연과 짝지어 비교 | LIBERO·LIBERO-Plus, 실물 SO-ARM101 | [외부] [초록](https://arxiv.org/abs/2609.13984) |
| When Does a Small VLA Pay Off? | arXiv 2612.05650 | SmolVLA(450M)와 Diffusion Policy를 같은 step·같은 연산으로 비교, 시각 인코더만 적응 | PushT 고정 시작 100회, 학습 시드 3, 소비자 GPU | [외부] [초록](https://arxiv.org/abs/2612.05650) |
| SimVLA 2.0 | arXiv 2611.39682v2 | 언어 모델·텍스트 인코더를 싣지 않고 지시를 학습 임베딩으로만 조건화 | LIBERO-PRO 의미 지시 교란 96.5%, RoboTwin 2.0 Easy/Hard 94.0/87.2% | [외부] [초록](https://arxiv.org/abs/2611.39682) |
| HR-AH | arXiv 2611.29813 | 소형 VLA에 갱신 주기가 다른 두 잠재 상태의 22.5M 순환 행동 헤드 | LIBERO 97.0%, CALVIN ABC→D 4.40 | [외부] [초록](https://arxiv.org/abs/2611.29813) |
| ActQuant | arXiv 2605.24011v4 · NeurIPS 2026 poster(OpenReview) | 행동 기여로 tensor별 bit를 배분하고 블록 scale을 조정, C/C++ 저비트 런타임 | LIBERO, UR3 실물 단팔·양팔 | [외부] [초록](https://arxiv.org/abs/2605.24011) |
| Quantizing in the Loop | arXiv 2611.30178 | 양자화 정책의 rollout 상태로 calibration하고 backbone readout만 정렬 | LIBERO·LIBERO-Plus, Jetson AGX Thor 정수 커널, AgileX Piper 3과제 | [외부] [초록](https://arxiv.org/abs/2611.30178) |
| Two Bits per Weight | arXiv 2611.41603v2 | W2A4에 저랭크 보정을 접어 넣고 W4A4 교사로 행동 정렬, 융합 커널 | LIBERO, RTX 3090 13.9시간, peak 15.83→4.99 GB | [외부] [초록](https://arxiv.org/abs/2611.41603) |
| PruneCheck | arXiv 2611.40453 | 가지치기 후보를 점수 대신 사전 등록한 짝 시행 검정으로 선택 | VLA-Adapter 공개 체크포인트 8개, 500회, 체크포인트당 6–9 GPU-시간 | [외부] [초록](https://arxiv.org/abs/2611.40453) |
| MOSAIC-VLA | arXiv 2611.40787 | 병합 토큰 수의 로그를 모든 시각 readout 경로의 attention logit에 더함 | π₀.₅·OpenVLA-OFT, LIBERO, 시각 토큰 75% 감소 | [외부] [초록](https://arxiv.org/abs/2611.40787) |
| FlashVLA | arXiv 2608.27384 · CoRL 2026 poster(OpenReview) | 청크 단위 인과 attention으로 여러 청크를 함께 디코딩 | LIBERO·RoboTwin 2.0·실물, 한 step 비동기 지연 | [외부] [초록](https://arxiv.org/abs/2608.27384) |
| Realtime-VLA FLASH | arXiv 2605.13778 · NeurIPS 2026 poster(OpenReview) | draft 모델 제안과 행동 전문가 병렬 검증, 단계 인식 fallback | LIBERO, 실물 컨베이어 분류 | [외부] [초록](https://arxiv.org/abs/2605.13778) |
| Reflex | arXiv 2607.14695v2(저자 표기 ICML 2026, 공식 미확인) | KV cache 영역 분할, AdaRMSNorm, 시각 인코딩과 행동 생성의 비동기 분리 | LIBERO·Kinetix | [외부] [초록](https://arxiv.org/abs/2607.14695) |
| Boundary Fragility | arXiv 2611.35684 | 접촉·분기 경계에서만 이득 제한·재계획·감독 절단 | LIBERO-SelfTest, 실물 | [외부] [초록](https://arxiv.org/abs/2611.35684) |
| SPINDLE | arXiv 2611.41225 | 고정 VLA 아래에서 명령–운동 모델과 0.18M 잔차로 다음 명령 보정 | LIBERO-Object 300 문맥, myCobot 320 실물 240회 | [외부] [초록](https://arxiv.org/abs/2611.41225) |
| RAPolicy | arXiv 2609.22888 | rollout·학습 동시 실행, replay 기반 critic, one-step flow actor | 실물 단일 과제 4개·다과제 1개, 온라인 1–2시간, 사람 교정 포함 | [외부] [초록](https://arxiv.org/abs/2609.22888) · [HTML §IV-A3](https://arxiv.org/html/2609.22888v1) |
| ARISE | arXiv 2612.05720 | RL Token의 실패(critic hacking, 능력 계승 실패)를 분리하고 학습 기법 5개를 더함 | 정밀 조작 벤치마크 3개 | [외부] [초록](https://arxiv.org/abs/2612.05720) |
| CRC | arXiv 2612.00984 | 서버 VLM이 압축한 잠재 토큰을 로봇 위 소형 VLA에 주고 지연을 넣어 함께 학습 | LIBERO-Long, 네트워크 지연 에뮬레이션, 초당 1회 질의 91% | [외부] [초록](https://arxiv.org/abs/2612.00984) |

## 열린 질문

한계·후속 과제·공백 서술은 [VLA 경량화와 실행 비용 gap 신호](../research/gaps/04-2_vla_efficiency_gaps.md)로 옮겼다.

- [한계와 후속 방향의 종합](../research/gaps/04-2_vla_efficiency_gaps.md#한계와-후속-방향의-종합)
- 학습 동역학·행동 헤드 초기화·시각 인코더 동결을 맞추면 1B 이하 VLA와 대형 VLA의 성공률 차이는 얼마나 남는가? [vla_efficiency 신호](../research/gaps/04-2_vla_efficiency_gaps.md#신호) (2026-12-05)
- 2 bit 이하 회복 학습과 전용 커널 비용까지 넣으면 저비트 VLA는 batch 1 로봇 추론에서 BF16보다 빨라지는가? [vla_efficiency 신호](../research/gaps/04-2_vla_efficiency_gaps.md#신호) (2026-12-05)
- 개방루프 청크의 실패가 접촉·분기 경계에 몰린다면, 경계 밖의 긴 청크는 지연 아래에서도 성공률을 지키는가? [vla_efficiency 신호](../research/gaps/04-2_vla_efficiency_gaps.md#신호) (2026-12-05)
- 같은 GPU에서 VLA를 갱신하는 동안 관측 갱신 주기와 반응 지연 p95는 얼마나 나빠지는가? [vla_efficiency 신호](../research/gaps/04-2_vla_efficiency_gaps.md#신호) (2026-12-05)

## 기준선의 읽기 묶음

1. **기본 구조와 접근성:** π₀/π₀.₅를 바탕으로 Knowledge Insulation → OFT → SmolVLA → TinyVLA → VLA-Adapter. 학습 gradient·행동 헤드·전체 크기·사전학습 부담을 비교한다.
2. **추가 정책 학습 없이 적용할 방법:** VLA-Cache → EfficientVLA → 기존 flow의 one-step 평가 → PTS. 조건부 연산의 학습형 비교로 DeeR-VLA·AC²-VLA·APS-VLA를 붙인다. calibration·실행 파라미터 선택 비용은 따로 남긴다.
3. **메모리 예산:** QuantVLA → QVLA → BitVLA를 LoopQ와 함께 읽는다. PTQ와 QAT, 가중치 크기와 실제 실행 비용을 분리한다.
4. **행동 생성과 반응성:** FAST → OFT/PD-VLA → Consistency Policy/VLA-SSD → RTC/A²C² → SAIL/PaceVLA. 생성 단계 수, 피드백 경로, 실행 시간 해상도를 구분한다.
5. **학습·운영 접근성:** RLinf-VLA → EXPO-FT/Real-Time EXPO-FT → FD-VLA. GPU 배치, 후보 생성, 로봇 시행, 사람·센서 부담을 각각 기록한다.
6. **최종 배포 판단:** GPU 병목 분석과 Jetson 폐루프 분석을 대조한다. 실제 사용할 기체·GPU·입력·제어 주기를 정한 뒤에야 비용–기능 우열을 판단한다.

위 순서는 이 문서의 탐색 경로이며 레지스트리의 CORE/NEXT 등급을 변경하지 않는다. 시뮬레이션 성공률, 실물 성공률, 힘·균형 보존, 저전력 배포까지 모두 확인된 단일 승자는 이 조사로 선정하지 않았다.

## 판본과 레지스트리 연결

표의 원문 링크는 분석한 판본으로 고정했다. `기존`의 안정 ID는 현재 원장의 논문별 개요로 연결한다. `외부`는 조사 시점에 정확한 제목·식별자로 대응하는 등록 항목을 찾지 못한 문헌이다. QVLA와 VQ-VLA, VLA-Adapter와 CLARE의 adapter routing처럼 비슷한 용어를 쓰는 별개 논문은 합치지 않았다.

| 번호·제목 | 분석 판본·발표 상태 | 원장 연결 |
|---|---|---|
| [E01 SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics][E01] | 2506.01844v1; arXiv 2025 | 기존 [pr-0915](../2025/arXiv/2025_arXiv_SmolVLA-A-Vision-Language-Action-Model-for-Affordable-and/01_overview.md) |
| [E02 TinyVLA: Towards Fast, Data-Efficient Vision-Language-Action Models for Robotic Manipulation][E02] | 2409.12514v5; [RA-L 2025](https://doi.org/10.1109/LRA.2025.3544909) | 기존 [pr-0268](../2025/RA-L/2025_RA-L_TinyVLA-Towards-Fast-Data-Efficient-Vision-Language-Action/01_overview.md) |
| [E03 VLA-Adapter: An Effective Paradigm for Tiny-Scale Vision-Language-Action Model][E03] | 2509.09372v2; [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/view/38931) | 외부 |
| [E04 SARA-RT: Scaling up Robotics Transformers with Self-Adaptive Robust Attention][E04] | 2312.01990v1; ICRA 2024 | 기존 [pr-0567](../2024/ICRA/2024_ICRA_SARA-RT-Scaling-up-Robotics-Transformers-with-Self-Adaptiv/01_overview.md) |
| [E05 DeeR-VLA: Dynamic Inference of Multimodal Large Language Models for Efficient Robot Execution][E05] | 2411.02359v1; [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/67b0e7c7c2a5780aeefe3b79caac106e-Abstract-Conference.html) | 기존 [pr-1228](../2024/NeurIPS/2024_NeurIPS_DeeR-VLA-Dynamic-Inference-of-Multimodal-Large-Language-Mo/01_overview.md) |
| [E06 VLA-Cache: Efficient Vision-Language-Action Manipulation via Adaptive Token Caching][E06] | 2502.02175v2; [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/118121) | 기존 [pr-0118](../2025/NeurIPS/2025_NeurIPS_VLA-Cache-Efficient-Vision-Language-Action-Manipulation-vi/01_overview.md) |
| [E07 EfficientVLA: Training-Free Acceleration and Compression for Vision-Language-Action Models][E07] | 2506.10100v1; [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3a2ef31a1e45908901adc0ca853a8faf-Abstract-Conference.html) | 외부 |
| [E08 AC²-VLA: Action-Context-Aware Adaptive Computation in Vision-Language-Action Models for Efficient Robotic Manipulation][E08] | 2601.19634v1; [IJCAI 2026](https://ijcai.org/proceedings/2026/228) | 기존 [pr-1199](../2026/IJCAI/2026_IJCAI_AC2-VLA-Action-Context-Aware-Adaptive-Computation-in-Visio/01_overview.md) |
| [E09 APS-VLA: Action-Guided and Future-Aware Token Pruning for Efficient Vision-Language-Action Models][E09] | 2611.13030v2; arXiv 2026 | 외부 |
| [E10 QuantVLA: Scale-Calibrated Post-Training Quantization for Vision-Language-Action Models][E10] | 2602.20309v4; [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_QuantVLA_Scale-Calibrated_Post-Training_Quantization_for_Vision-Language-Action_Models_CVPR_2026_paper.html) | 외부 |
| [E11 QVLA: Not All Channels Are Equal in Vision-Language-Action Model's Quantization][E11] | 2602.03782v1; [ICLR 2026 발표 자료](https://iclr.cc/media/iclr-2026/Slides/10009282.pdf) | 외부 |
| [E12 BitVLA: 1-bit Vision-Language-Action Models for Robotics Manipulation][E12] | 2506.07530v2; arXiv 2025, 사용 판본 2026 | 외부 |
| [E13 FAST: Efficient Action Tokenization for Vision-Language-Action Models][E13] | 2501.09747v1; [RSS 2025](https://www.roboticsproceedings.org/rss21/p012.html) | 기존 [pr-0749](../2025/RSS/2025_RSS_FAST-Efficient-Action-Tokenization-for-Vision-Language-Act/01_overview.md) |
| [E14 Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success][E14] | 2502.19645v2; [RSS 2025](https://www.roboticsproceedings.org/rss21/p017.html) | 기존 [pr-0750](../2025/RSS/2025_RSS_Fine-Tuning-Vision-Language-Action-Models-Optimizing-Speed/01_overview.md) |
| [E15 PD-VLA: Accelerating Vision-Language-Action Model Integrated with Action Chunking via Parallel Decoding][E15] | 2503.02310v2; IROS 2025 | 기존 [pr-0278](../2025/IROS/2025_IROS_PD-VLA-Accelerating-Vision-Language-Action-Model-Integrate/01_overview.md) |
| [E16 Consistency Policy: Accelerated Visuomotor Policies via Consistency Distillation][E16] | 2405.07503v2; [RSS 2024](https://www.roboticsproceedings.org/rss20/p071.html) | 기존 [pr-0930](../2024/RSS/2024_RSS_Consistency-Policy-Accelerated-Visuomotor-Policies-via-Con/01_overview.md) |
| [E17 When One Step Is Enough: An Empirical Study of Euler Integration in Flow-Matching Policies][E17] | 2610.30735v1; CoRL 2026 채택, [저자 프로젝트 확인](https://onestepflow.github.io/) | 외부 |
| [E18 Stochastic Self-Distillation for Flow-Based Vision-Language-Action Models][E18] | 2611.20460v1; arXiv 2026 | 외부 |
| [E19 Real-Time Execution of Action Chunking Flow Policies][E19] | 2506.07339v2; NeurIPS 2025 | 기존 [pr-1002](../2025/NeurIPS/2025_NeurIPS_Real-Time-Execution-of-Action-Chunking-Flow-Policies/01_overview.md) |
| [E20 PaceVLA: Adaptive Temporal Action Quantization in Vision-Language-Action Models][E20] | 2610.25961v2; arXiv 2026 | 기존 [pr-1001](../2026/arXiv/2026_arXiv_PaceVLA-Adaptive-Temporal-Action-Quantization-in-Vision-La/01_overview.md) |
| [E21 Fast-ThinkAct: Efficient Vision-Language-Action Reasoning via Verbalizable Latent Planning][E21] | 2601.09708v2; CVPR 2026 | 기존 [pr-1151](../2026/CVPR/2026_CVPR_Fast-ThinkAct-Efficient-Vision-Language-Action-Reasoning-v/01_overview.md) |
| [E22 RLinf-VLA: A Unified and Efficient Framework for Reinforcement Learning of Vision-Language-Action Models][E22] | 2510.06710v3; [RSS 2026](https://www.roboticsproceedings.org/rss22/p089.html) | 기존 [pr-0958](../2026/RSS/2026_RSS_RLux-VLA-A-Unified-and-Efficient-Framework-for-Reinforceme/01_overview.md) |
| [E23 EXPO-FT: Sample-Efficient Reinforcement Learning Finetuning for Vision-Language-Action Models][E23] | 2605.25477v2; CoRL 2026 | 기존 [pr-1094](../2026/CoRL/2026_CoRL_EXPO-FT-Sample-Efficient-Reinforcement-Learning-Finetuning/01_overview.md) |
| [E24 FD-VLA: Force-Distilled Vision-Language-Action Model for Contact-Rich Manipulation][E24] | 2602.02142v2; [ICRA 2026](https://doi.org/10.1109/ICRA57385.2026.11695889) | 기존 [pr-0185](../2026/ICRA/2026_ICRA_FD-VLA-Force-Distilled-Vision-Language-Action-Model-for-Co/01_overview.md) |
| [E25 LoopQ: Fair, Closed-Loop Evaluation of Quantized Vision-Language-Action Models][E25] | 2611.05093v1; arXiv 2026 | 외부 |
| [E26 Where Is VLA Inference Time Spent? Bottlenecks and Optimization Interactions Across GPUs][E26] | 2611.06710v1; arXiv 2026 | 외부 |
| [E27 Do Inference Optimisations Survive the Closed Loop? A Cross-Layer Time-Budget Analysis of SmolVLA with Jetson Orin Nano Inference][E27] | 2611.36267v1; arXiv 2026 | 외부 |
| [E28 Knowledge Insulating Vision-Language-Action Models: Train Fast, Run Fast, Generalize Better][E28] | 2505.23705v1; [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/94e936034d12bcd04834ec2773f02aff-Abstract-Conference.html) | 기존 [pr-0117](../2025/NeurIPS/2025_NeurIPS_Knowledge-Insulating-Vision-Language-Action-Models-Train-F/01_overview.md) |
| [E29 SAIL: Faster-than-Demonstration Execution of Imitation Learning Policies][E29] | 2506.11948v2; [CoRL 2025](https://proceedings.mlr.press/v305/arachchige25a.html) | 기존 [pr-1003](../2025/CoRL/2025_CoRL_SAIL-Faster-than-Demonstration-Execution-of-Imitation-Lear/01_overview.md) |
| [E30 Leave No Observation Behind: Real-time Correction for VLA Action Chunks][E30] | 2509.23224v1; arXiv 2025 | 기존 [pr-1005](../2025/arXiv/2025_arXiv_Leave-No-Observation-Behind-Real-time-Correction-for-VLA-A/01_overview.md) |
| [E31 Same Path, Less Time: Training-Free Fast Execution of Vision-Language-Action Models under Inference Latency][E31] | 2611.01390v1; arXiv 2026 | 기존 [pr-1177](../2026/arXiv/2026_arXiv_Same-Path-Less-Time-Training-Free-Fast-Execution-of-Vision/01_overview.md) |
| [E32 Reinforcement Learning for Real-Time Vision-Language-Action Policies][E32] | 2609.18207v1; arXiv 2026 | 기존 [pr-1201](../2026/arXiv/2026_arXiv_Reinforcement-Learning-for-Real-Time-Vision-Language-Actio/01_overview.md) |

저자 배포 진입점: [SmolVLA/LeRobot](https://github.com/huggingface/lerobot) · [TinyVLA](https://tiny-vla.github.io/) · [VLA-Adapter](https://github.com/OpenHelix-Team/VLA-Adapter) · [DeeR-VLA](https://github.com/yueyang130/DeeR-VLA) · [AC²-VLA](https://github.com/TJ-Spatial-Intelligence-Lab/AC-2-VLA) · [QuantVLA](https://quantvla.github.io/) · [QVLA](https://github.com/AutoLab-SAI-SJTU/QVLA) · [BitVLA](https://github.com/ustcwhy/BitVLA) · [OFT](https://openvla-oft.github.io/) · [One Step](https://onestepflow.github.io/) · [VLA-SSD](https://github.com/llexieguo/VLA-SSD) · [RTC](https://www.pi.website/research/real_time_chunking) · [PaceVLA](https://pacevla.github.io/) · [RLinf](https://github.com/RLinf/RLinf) · [EXPO-FT](https://pd-perry.github.io/expo-ft/). 링크 존재와 해당 하드웨어에서의 재현 성공은 별도 증거다.

[E01]: https://arxiv.org/html/2506.01844v1
[E02]: https://arxiv.org/html/2409.12514v5
[E03]: https://arxiv.org/html/2509.09372v2
[E04]: https://arxiv.org/html/2312.01990v1
[E05]: https://arxiv.org/html/2411.02359v1
[E06]: https://arxiv.org/html/2502.02175v2
[E07]: https://arxiv.org/html/2506.10100v1
[E08]: https://arxiv.org/html/2601.19634v1
[E09]: https://arxiv.org/html/2611.13030v2
[E10]: https://arxiv.org/html/2602.20309v4
[E11]: https://arxiv.org/html/2602.03782v1
[E12]: https://arxiv.org/html/2506.07530v2
[E13]: https://arxiv.org/html/2501.09747v1
[E14]: https://arxiv.org/html/2502.19645v2
[E15]: https://arxiv.org/html/2503.02310v2
[E16]: https://arxiv.org/html/2405.07503v2
[E17]: https://arxiv.org/html/2610.30735v1
[E18]: https://arxiv.org/html/2611.20460v1
[E19]: https://arxiv.org/html/2506.07339v2
[E20]: https://arxiv.org/html/2610.25961v2
[E21]: https://arxiv.org/html/2601.09708v2
[E22]: https://arxiv.org/html/2510.06710v3
[E23]: https://arxiv.org/html/2605.25477v2
[E24]: https://arxiv.org/html/2602.02142v2
[E25]: https://arxiv.org/html/2611.05093v1
[E26]: https://arxiv.org/html/2611.06710v1
[E27]: https://arxiv.org/html/2611.36267v1
[E28]: https://arxiv.org/html/2505.23705v1
[E29]: https://arxiv.org/html/2506.11948v2
[E30]: https://arxiv.org/html/2509.23224v1
[E31]: https://arxiv.org/html/2611.01390v1
[E32]: https://arxiv.org/html/2609.18207v1

이 비교 이후 후보 심사에서 확인한 HoloQ-VLA·GRASP·ActTune·BiCAT과 공개 코드의 실제 저비트 실행 범위는 [양팔 관계 보존 후보](../../02_research/00_topics/t02/01_contents/README.md)에 기록했다. 진입 기준을 재검토해 가중치 수치 오차 탐색을 재개했으며, 관계 항의 효용과 실제 커널의 비용 이득은 아직 미검증이다. 추가 선행은 위 32편의 비교 수와 원장 등록 수에 합산하지 않았다.
