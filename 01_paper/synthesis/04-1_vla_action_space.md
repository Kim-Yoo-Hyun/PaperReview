# 통합 VLA의 행동 공간과 한계

2026-12-02 보강·현재 원장 연결 교정. 시각·언어 정책이 이동, 조작, 접촉, 단계 전환 중 무엇을 직접 결정하는지 비교한다. 같은 행동 벡터로 베이스와 팔을 동시에 구동하는 방법, 한 모델이 중간 목표에 이어 동작을 생성하는 방법, 별도 제어기가 전신 균형을 맡는 방법을 배포 경로에 따라 구분했다. 기존 59편은 2026-11-26 검토를 보존하고, 이번에 배포 구조·접촉 후속 학습·실행 시점을 비교하는 10편을 보강했다. **현재 비교 범위는 69편**이며 비언어 정책·외부 제어기 대조군도 포함한다. [문서 내 행동·제어 비교](../research/gaps/04-1_vla_action_space_gaps.md#shared-limitations)

**π0와 π0.5는 핵심 기준선이다.** π0에서는 시각·언어 표현에서 연속 운동을 생성하는 방법을, π0.5에서는 한 모델이 하위 지시를 만들고 이동 베이스와 양팔을 함께 구동하는 방법을 볼 수 있다. 접촉 조작에서도 목표 힘·강성을 생성하는 흐름과 촉각·힘 피드백으로 운동을 수정하는 흐름이 모두 관찰된다. Tactile-VLA는 두 접근을 함께 쓴다. 독립적인 감쇠, 관절 토크 참조, 모터 전류는 각각 근거를 따로 확인해야 할 물리량이다. [π0](https://www.roboticsproceedings.org/rss21/p010.html) · [π0.5](https://proceedings.mlr.press/v305/black25a.html) · [Tactile-VLA](https://arxiv.org/html/2507.09160v1#S2) · [Bi-LAT의 전류 계산](https://arxiv.org/html/2504.01301v2#S3)

[접근별 대표 논문과 기준선 15편](#unified-baselines) · [통합의 판정 기준](#integration-criteria) · [배포·후속 학습 보강 10편](#deployment-update) · [행동의 시간 범위](#action-timing) · [기존 44편의 한계와 후속 과제](../research/gaps/04-1_vla_action_space_gaps.md#paper-limitations) · [여러 논문에서 반복된 한계](../research/gaps/04-1_vla_action_space_gaps.md#shared-limitations) · [경량화·실행 비용](./04-2_vla_efficiency.md)

<a id="unified-baselines"></a>

## 통합 VLA의 비교 기준

같은 ‘통합’이라는 표현 아래에서도 로봇이 실제로 수행하는 행동은 다르다. RT-1은 매 순간 팔과 베이스 중 무엇을 움직일지 고른다. PanoVLA는 같은 순간에 둘을 얼마나 움직일지 정한다. HumanVLA에서는 보행과 운반에 필요한 전신 관절 목표까지 정책이 고른다. 이 세 설계는 각각 **모드 선택, 동시 운동 출력, 균형을 포함한 관절 제어**의 기준이 된다. [RT-1 행동 정의](https://arxiv.org/html/2212.06817v2#S5.SS1) · [PanoVLA 행동 정의](https://arxiv.org/html/2608.02257v1#S4.SS1) · [HumanVLA의 관절 추종](https://arxiv.org/html/2406.19972v2)

| 비교할 능력 | 함께 보면 차이가 드러나는 대표 연구 | 행동을 판별하는 근거 |
|---|---|---|
| 환경 탐색·이동과 조작 | Mobile ALOHA, RT-1, SPOC, FLaRe, π0.5, PanoVLA, UniWAM, ABot-M0.5 | 한 스텝에 이산 행동 하나를 고르는지, 베이스와 팔에 동시 명령을 보내는지, 같은 궤적에서 둘을 검증했는지 |
| 장기 태스크의 분해·진행·복구 | RT-H, ECoT, CoT-VLA, OneTwoVLA, π0.5, G0.5, MOST | 중간 출력이 언어 지시·이미지·행동 모드·기억 중 무엇인지, 실행 중 언제 다시 추론하고 그동안 로봇이 무엇을 하는지 |
| 힘·임피던스가 포함된 행동 | ForceVLA2, CompVLA, Tabero, Tactile-VLA, Compliance for Free, TAO-Force, PaCo-VLA | 명령의 단위와 축, 강성·감쇠의 독립성, 접촉 단계의 출처, 하위 힘 제어기나 필터가 최종 적용값을 바꾸는지 |
| 촉각·힘에 반응하는 행동 | ForceVLA, AT-VLA, TA-VLA, TaF-VLA, FTP-1, N₀-VTLA, HapticVLA | 접촉을 실행 중 측정하는지, 과거 관측으로 추정하는지, 학습할 때만 쓰는지, 움직임을 갱신할 수 있는 주기가 얼마인지 |
| 관절 명령·전신 균형 | Bi-LAT, Bi-VLA, OpenVLA-OFT, HumanVLA, LHM-Humanoid, Uni-VLaT, FWBC-VLA, Opt2VLA | 실제 출력이 관절 목표·토크 참조·잠재 동작·손발 waypoint 중 무엇인지, 균형을 정책과 외부 제어기 중 누가 결정하는지 |
| 기체 간 행동 표현과 전이 | OpenVLA, Octo, FAST, RDT-1B, UniVLA, X-VLA, GR00T N1 | 공통 토큰·벡터에서 각 기체가 실제로 쓰는 축, 새 기체에 필요한 시연·디코더, 실물에서 실행한 행동 |

이 문서의 기존 검토 범위와 저자 보고값을 보존했다. **2026-12-02 현재 작업 원장은 1,260편**이다. 가져온 문서에 적힌 1,280/1,289편과 `pr-1281`–`pr-1289` 등록 주장은 이 원장과 일치하지 않아 제거했다. RT-1, Mobile ALOHA, OpenVLA-OFT, CoT-VLA, UniVLA, GR00T N1의 기존 등록과 구분하여 FLaRe, PanoVLA, UniWAM, ABot-M0.5, ECoT, X-VLA, TANGO, Uni-VLaT, FWBC-VLA는 외부 비교 문헌으로 둔다. 동명의 FLARE 실패 복구 논문과 FLaRe 이동 조작 논문을 합치지 않는다. **평가 범위**와 **미명시**는 가져온 원문 검토의 범위이며, 이번 경로 정리에서 69편을 전부 재감사한 것은 아니다. [등록 원장](../work/sources/papers.json)

### 이동·조작과 중간 목표

| 연구 | 정책 출력과 배포 | 저자가 보고한 한계·평가 범위 | 저자가 제시한 후속 방향과 근거 |
|---|---|---|---|
| **RT-1** · RSS 2023 | 영상 이력과 언어를 받는 Transformer가 팔·그리퍼 7축, 베이스 3축과 모드 토큰을 낸다. 모드가 팔·베이스·종료 중 하나를 선택한다. | 새로운 지시의 일반화가 익숙한 개념·운동의 조합에 국한됐다. 최대 50단계 시연에서 상위 과제 순서는 SayCan이 정했다. | 시연 환경·기술의 다양화, 비전문가의 지시 기반 데이터 수집, 반응 속도와 기억을 개선하는 어텐션. [RSS](https://www.roboticsproceedings.org/rss19/p025.html) · [행동 정의](https://arxiv.org/html/2212.06817v2#S5.SS1) · [논의](https://arxiv.org/html/2212.06817v2#S7) |
| **Mobile ALOHA** · CoRL 2024 · 비언어 비교군 | 양팔·그리퍼의 관절 위치 14개와 바퀴 베이스 선속도·각속도를 16차원 벡터로 묶어 시연으로 학습한다. 조리·수납장·엘리베이터 조작에서 팔과 베이스를 쓰는 실물 행동의 기준이다. | 과제별 모방학습과 숙련 조작자 2명의 시연에 의존했다. 고정된 팔 높이로 낮은 수납장에 접근하기 어려웠다. | 더 작은 기체와 팔 높이 조절 자유도, 숙련도가 섞인 시연에서의 학습. [CoRL 게재본](https://proceedings.mlr.press/v270/fu25b.html) · [16차원 출력](https://arxiv.org/html/2401.02117v1#S1) · [한계](https://arxiv.org/html/2401.02117v1#S9) |
| **FLaRe** · ICRA 2025 | SPOC 이동·조작 정책을 시뮬레이션에서 PPO로 후속 학습한다. 탐색·팔·그리퍼·종료가 한 이산 정책에 속한다. 실물 Stretch의 집기 실행에는 휴리스틱을 썼다. | 후속 학습에는 신뢰할 수 있는 시뮬레이터가 필요하다. 액체나 연성 물체는 해당 조건을 갖추기 어렵다. | 시뮬레이션 환경의 생성 개선, 충분한 시뮬레이션이 어려운 과제의 실물 후속 학습. [IEEE 게재본](https://ieeexplore.ieee.org/document/11127934) · [실물 설정](https://arxiv.org/html/2409.16578v2#S5.SS3) · [논의](https://arxiv.org/html/2409.16578v2#S6) |
| **PanoVLA** · arXiv 2026 | π0.5에 파노라마 전문가를 더해 주변과 손 근처 영상을 함께 본다. 플로 매칭으로 이동 베이스·양팔·양쪽 그리퍼 명령을 한 청크에 낸다. 실물 이동 조작 4과제에서 평가했다. | 구조 변경 비교는 펜 옮기기 한 과제에서 변형당 15회다. 제한된 미세조정 데이터에서 전문가를 1억 파라미터보다 키웠을 때 이득이 일관되지 않았다. | 미명시. [행동 정의](https://arxiv.org/html/2608.02257v1#S4.SS1) · [구조·학습](https://arxiv.org/html/2608.02257v1#S4.SS2) · [구조 비교](https://arxiv.org/html/2608.02257v1#S5.SS3) |
| **UniWAM** · arXiv 2026 | 같은 비디오·행동 Transformer가 이동과 조작을 두 출력 경로로 함께 실행한다. 하나는 베이스의 상대 평면 경로를 내고 제어기가 속도로 바꾼다. 다른 하나는 양팔의 말단·그리퍼 20차원을 낸다. 실물 4종 기체에서 평가했다. | 인접한 두 물체 사이의 빈 곳을 집거나, 조작 중 이동 명령이 정확히 0이 되지 않아 베이스가 조금 움직였다. 작은 명령을 0으로 만드는 실행 규칙을 적용했다. | 실물 시연과 조작 위치 접근 데이터(MAP-Data)의 대규모 공동 사전학습, 데이터 규모에 따른 두 경로의 성능 검증. [출력 정의](https://arxiv.org/html/2609.39388v1#S3.SS2.SSS1) · [실패 사례](https://arxiv.org/html/2609.39388v1#S4.SS7) · [후속 연구](https://arxiv.org/html/2609.39388v1#S5) |
| **ABot-M0.5** · arXiv 2026 | 언어·영상으로 미래 장면의 잠재 표현과 중간 동작을 예측한 뒤 이동·조작용 두 헤드가 실행 행동을 낸다. Dream Forcing은 모델이 스스로 예측한 미래를 조건으로 행동 생성을 학습한다. | **평가 범위.** 이동·조작을 함께 평가한 주된 벤치마크는 시뮬레이션 RoboCasa365다. 실물 검증은 Agilex Piper 단팔 조작이었다. | 비정형 실물 이동 조작과 다른 기체, 장기 기억, 현장 연산 장치에서의 추론 가속, 모델·데이터 규모의 효과. [출력 구조](https://arxiv.org/html/2607.00678v2#S3.SS3.SSS0.Px2) · [실물 기체](https://arxiv.org/html/2607.00678v2#S5.SS5.SSS0.Px1) · [후속 연구](https://arxiv.org/html/2607.00678v2#S6) |
| **ECoT** · CoRL 2024 | OpenVLA가 계획, 물체 위치, 그리퍼 위치, 다음 동작을 텍스트와 행동 토큰으로 생성한다. 비동기 배포에서는 같은 가중치의 두 인스턴스가 추론과 행동을 나눠 실행한다. | 쉬운 상황에도 정해진 추론 단계를 같은 순서로 거쳐 제어 빈도가 낮다. | 장면·로봇 상태에 맞는 추론 단계 선택, 더 다양한 Open X-Embodiment 데이터로 전이, 추론 가속. [CoRL 게재본](https://proceedings.mlr.press/v270/zawalski25a.html) · [비동기 실행](https://arxiv.org/html/2407.08693v3#S4.SS3) · [한계](https://arxiv.org/html/2407.08693v3#S6) |
| **CoT-VLA** · CVPR 2025 | VILA-U가 미래의 하위 목표 이미지를 먼저 생성하고 그 장면에 도달할 조작 행동 청크를 생성한다. | 이미지 토큰 256개를 먼저 생성해 10스텝 청크에서 직접 행동 생성보다 평균 7배 느렸다. 청크 경계에서 운동이 불연속일 수 있고 청크 실행 중에는 빠른 피드백이 없다. | 빠른 이미지 생성, 시간축 평활화와 스텝별 예측, 비디오·월드 모델을 활용한 시각 추론. [CVPR 게재본](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_CoT-VLA_Visual_Chain-of-Thought_Reasoning_for_Vision-Language-Action_Models_CVPR_2025_paper.html) · [한계와 후속 연구](https://arxiv.org/html/2503.22020v1#S5) |

### 관절 명령과 기체 간 전이

| 연구 | 정책 출력과 배포 | 저자가 보고한 한계·평가 범위 | 저자가 제시한 후속 방향과 근거 |
|---|---|---|---|
| **OpenVLA-OFT** · RSS 2025 | 병렬 디코딩과 L1 회귀로 연속 청크를 낸다. OFT+는 언어 조건화(FiLM)와 로봇 상태를 써서 실물 ALOHA 양팔의 절대 관절 목표 14개를 25 Hz로 실행했다. | 과제마다 시연 전략이 하나였다. FiLM이 없는 OpenVLA는 LIBERO와 달리 실물 ALOHA에서 언어 조건을 잘 따르지 못했다. | 여러 행동이 모두 정답인 시연, 사전학습에서도 OFT가 유효한지, 실물과 시뮬레이션의 언어 따르기 차이. [RSS](https://www.roboticsproceedings.org/rss21/p017.html) · [실물 관절 명령](https://arxiv.org/html/2502.19645v2#S6.SS1) · [한계](https://arxiv.org/html/2502.19645v2#S8) |
| **X-VLA** · ICLR 2026 | 기체별 소프트 프롬프트와 공통 행동 생성기를 쓴다. 말단 위치·회전과 그리퍼로 시연을 정렬하고 실물 양팔 조작으로 전이를 평가했다. 기체 간 표현을 비교하는 기준이다. | 저차원 행동 라벨로는 의도와 여러 단계의 의존 관계를 충분히 지도하기 어렵고, 새 기체에는 통상 추가 시연이 필요하다. | 3D·동역학·하위 목표를 학습 신호로 활용하고, 기체의 기구학적 특성과 물리 사전지식을 공통 형식으로 표현. [ICLR 게재본](https://proceedings.iclr.cc/paper_files/paper/2026/hash/630d293833e09e1ecd892a898a20b074-Abstract-Conference.html) · [행동 표현](https://arxiv.org/html/2510.10274v1#S4.SS2.SSS2) · [부록 한계](https://arxiv.org/html/2510.10274v1#A14) |
| **UniVLA** · RSS 2025 | 비디오에서 과제에 관련된 잠재 행동을 배우고 기체별 디코더를 맞춘다. 후속 학습에서는 동일 정책의 잠재 토큰 예측과 실행 행동 회귀를 함께 최적화한다. | 내비게이션과 조작은 별도 벤치마크에서 시험했다. 조작 평가는 단팔 중심이며 잠재 행동의 시간 단위와 코드북 크기가 고정돼 있다. | 상황에 따라 시간 단위·코드북을 조절하는 방법, 양팔 휴머노이드·다지 손으로의 확장. [RSS](https://www.roboticsproceedings.org/rss21/p014.html) · [디코더](https://arxiv.org/html/2505.06111v3#S3.SS3.SSS0.Px1) · [한계](https://arxiv.org/html/2505.06111v3#S6.SS0.SSS0.Px1) |
| **GR00T N1** · NVIDIA 기술보고서 2025 | 시각언어 인코더와 플로 매칭 행동 Transformer를 공동 학습하고 기체별 입출력층을 쓴다. 실물 양팔 동작을 비교할 수 있다. | 저자가 보고한 범위는 주로 짧은 탁상 조작이다. 합성 데이터에서 물리 법칙을 지키면서 다양한 대안 궤적을 만드는 데 한계가 있었다. | 장기 이동 조작, 공간 추론을 개선하는 시각언어 백본, 물리적으로 일관된 합성 데이터. [저자 보고서](https://research.nvidia.com/publication/2025-03_nvidia-isaac-gr00t-n1-open-foundation-model-humanoid-robots) · [논의](https://arxiv.org/html/2503.14734v2#S4.SS6) |

### 촉각과 전신 제어의 배포 경계

| 연구 | VLA의 출력과 외부 제어기가 맡는 일 | 저자가 보고한 한계·평가 범위 | 저자가 제시한 후속 방향과 근거 |
|---|---|---|---|
| **TANGO** · CoRL 2026 Spotlight | RGB·언어·자기 상태를 받는 플로 정책이 장애물을 피해 걸을 전신 29자유도 관절 기준 궤적을 생성한다. 실물 G1에서는 SONIC이 그 궤적을 추종하며 약 200 Hz로 제어한다. | 계단 등에서는 하위 추종기의 능력이 제약이다. RGB만 사용해 혼잡하거나 어두운 장면에서 기하 구조를 판별하기 어렵다. | 깊이 센서·LiDAR 활용, 전신을 능동적으로 쓰는 이동 조작으로 확장. [실물 배포](https://arxiv.org/html/2609.09158v2#S3.SS4) · [한계](https://arxiv.org/html/2609.09158v2#S5) · [BAIR 발표 일정](https://bair.berkeley.edu/blog/2026/11/09/bair-at-corl-2026/) |
| **Uni-VLaT** · arXiv 2026 | 전신 촉각·시각·자기 상태를 결합해 64차원 SONIC 동작 토큰 40개를 낸다. 배포 시 새 정책 요청은 명목상 2.5 Hz, 토큰 소비는 50 Hz다. 사전학습된 SONIC이 관절 목표를 만들고 모터 루프가 500 Hz로 추종한다. | 실물 5과제에서 촉각 배열의 잡음과 장착 편차가 문제였다. 전신 촉각 시뮬레이션이 제한돼 대규모 강건성 검증이 어려웠다. | 장착·센서 조건을 넘는 촉각 표현, 더 섬세하고 지속적인 접촉 조절이 필요한 과제. [배포 부록](https://arxiv.org/html/2609.35450v2#A2.SS3) · [한계](https://arxiv.org/html/2609.35450v2#S6) |
| **FWBC-VLA** · arXiv 2026 | 관절 토크 잔차에서 추정한 하중을 VLA에 넣어 팔·그리퍼와 명목 베이스 명령을 낸다. 별도 모듈이 베이스 속도 보정량을 더하고 전신 제어기(WBC)가 균형을 맞춘다. | 바퀴·다리형 로봇에서 추정 힘의 유용성을 보였지만 힘 추정 오차가 과제 성능을 얼마나 바꾸는지는 정량화하지 않았다. | 접촉 인식 범위 확대, 휴머노이드와 바퀴형 로봇의 복잡한 이동 조작으로 확장. [보정 모듈·WBC](https://arxiv.org/html/2609.03889v2#S4.SS4) · [한계와 후속 연구](https://arxiv.org/html/2609.03889v2#S6.SS0.SSS0.Px1) |

<a id="integrated-vla-registrations"></a>

이 절의 외부 비교 9편은 현재 원장에 신규 등록하지 않았다. 원문 링크를 근거로 비교하며 안정 ID를 임의로 부여하지 않는다.

## π0와 π0.5의 역할

후속 연구와의 계보는 모델을 어떻게 초기화했는지에서 확인된다. CompVLA의 강성 전문가는 π0의 행동 전문가에서 출발했고, FTP-1은 π0.5의 기존 전문가를 가져와 촉각 전문가를 추가했다. [CompVLA 부록 A](https://arxiv.org/html/2609.23614v2#A1) · [FTP-1 부록 D](https://arxiv.org/html/2606.13102v4#A4)

| 기반 | 원문에서 확인한 설계 | 후속 연구에서 무엇을 이어받았나 |
|---|---|---|
| **π0** · 2024년 10월 첫 공개, RSS 2025 | 다중 RGB·언어·관절 상태를 받아 PaliGemma와 조건부 플로 매칭 행동 전문가가 50스텝의 연속 행동 청크를 생성한다. 청크 길이는 한 번에 예측하는 스텝 수다. | **CompVLA**는 공개 `pi0_base`로 초기화하고 행동 전문가의 가중치를 복사해 강성을 내는 전문가를 만든다. **Tactile-VLA**도 공통 부품을 π0 가중치로 초기화하고 촉각·힘 출력을 붙인다. [π0 §IV](https://arxiv.org/html/2410.24164#S4) · [CompVLA 부록 A](https://arxiv.org/html/2609.23614#A1) · [Tactile-VLA 방법](https://arxiv.org/html/2507.09160#S2) |
| **π0.5** · 2025년 4월 첫 공개, CoRL 2025 | 표준 사전학습 VLM에서 시작해 서로 다른 로봇·의미 과제를 이산 토큰으로 공동 학습하고, 후속 학습에서 연속 플로 행동 전문가를 갖춘다. 같은 모델이 생성한 하위 지시를 조건으로 양팔·그리퍼·몸통과 3축 베이스 속도를 함께 출력한다. 기체별 18~19차원, 50 Hz 추종이다. | **FTP-1**은 시각 인코더·언어 토크나이저·시각언어 전문가·행동 전문가를 π0.5에서 초기화하고 촉각 전문가를 더한다. **N₀-VTLA**도 공개 π0.5 가중치에서 시작한다. π0.5는 이동 조작의 기준인 동시에 촉각 정책의 실제 출발점이다. [π0.5 §IV–V](https://arxiv.org/html/2504.16054#S4) · [FTP-1 부록 D](https://arxiv.org/html/2606.13102#A4) · [N₀-VTLA §5](https://arxiv.org/html/2607.23782#S5) |

두 모델 앞에는 별개의 기술 계보가 있다. **RT-2**는 웹 지식을 배운 VLM의 토큰 공간으로 로봇 행동을 예측했고 **Diffusion Policy**는 실행할 연속 행동열을 시각 조건부로 생성했다. **Octo**는 여러 기체에 전이하는 범용 정책에 확산 행동 헤드를 썼다. 힘과 운동을 나눠 제어하는 원리는 Raibert·Craig의 혼합 위치·힘 제어와 Hogan의 임피던스 제어로 거슬러 올라간다. [RT-2](https://proceedings.mlr.press/v229/zitkovich23a.html) · [Diffusion Policy](https://diffusion-policy.cs.columbia.edu/) · [Octo](https://octo-models.github.io/) · [Raibert·Craig, 1981](https://doi.org/10.1115/1.3139652) · [Hogan, 1985](https://doi.org/10.1115/1.3140702)

## 정책이 결정하는 물리량

| 갈래 | 정책에서 하드웨어까지 | 대표 사례와 확인 범위 |
|---|---|---|
| **목표 힘·강성·감쇠** | 목표 손목 힘·모멘트, 손끝 힘, 강성 또는 감쇠가 출력에 있다. 하위 제어기는 힘 오차나 위치 오차를 줄인다. | **ForceVLA2**는 자세·목표 손목 wrench·접촉 단계 진행도를 함께 낸다. 단계 목록은 주어진다. **CompVLA**는 6축 강성과 가상 변위를 출력하고 감쇠는 강성에서 계산한다. **PaCo-VLA**는 질량·감쇠·강성을 각각 제안하며 별도 수동성 필터가 최종 적용값을 정한다. [ForceVLA2 §3](https://arxiv.org/html/2603.15169#S3) · [CompVLA §4](https://arxiv.org/html/2609.23614#S4) · [PaCo-VLA §IV](https://arxiv.org/html/2606.00515#S4) |
| **촉각·힘 피드백** | 현재 접촉을 읽고 다음 운동을 고른다. 반응 주기는 센서가 값을 내는 빈도와 정책이 새 값을 읽어 행동을 바꾸는 빈도에 좌우된다. | **ForceVLA**는 측정한 손목 힘·모멘트를 행동 생성에 넣는다. **AT-VLA**는 촉각 변화에 빠른 경로를 열어 느린 시각·언어 추론 한 번당 최대 세 번 행동을 갱신하는 설정을 평가한다. 손목의 순힘과 손가락의 국소 미끄러짐은 서로 다른 정보를 준다. [ForceVLA §3](https://arxiv.org/html/2505.22159#S3) · [AT-VLA §3](https://arxiv.org/html/2605.07308#S3) |
| **관절 속도·토크와 전신 균형** | 손목의 목표 모멘트, 관절의 목표 토크, 모터가 받는 전류는 서로 다른 명령이다. 전신 정책이 관절 목표를 정하고 단순 PD가 이를 추종하는 구조도 있다. | **Bi-LAT/Bi-VLA**는 관절각·각속도·토크 참조를 예측하고 양방향 제어기가 모터 전류를 계산한다. **HumanVLA**는 시뮬레이션에서 단일 정책이 28개 관절 목표를 30 Hz로 내며 걷고 운반한다. 실물 **Opt2VLA**의 VLA는 손발 waypoint·목표 법선력을 내고 균형은 별도 RL 제어기가 맡는다. [Bi-LAT](https://arxiv.org/html/2504.01301#S3) · [Bi-VLA](https://arxiv.org/html/2509.18865#S3) · [HumanVLA](https://arxiv.org/html/2406.19972) · [Opt2VLA](https://arxiv.org/html/2609.23968#S3) |
| **이동·태스크 전환** | 상위 지시와 운동을 같은 모델에서 차례로 생성하는 것, 같은 시점에 베이스와 팔을 움직이는 것, 이산 행동 중 하나를 고르는 것은 서로 다른 능력이다. | **π0.5**는 하위 지시를 생성한 뒤 베이스·팔을 함께 명령한다. **SPOC**는 매 스텝 이동·조작·완료 중 하나를 택하며 실물 마지막 집기는 휴리스틱이 보조한다. **OneTwoVLA**는 추론/행동 시점을 선택하지만 실물 평가에서 베이스는 고정했다. [π0.5 §V](https://arxiv.org/html/2504.16054#S5) · [SPOC](https://arxiv.org/html/2312.02976) · [OneTwoVLA](https://arxiv.org/html/2505.11917) |

**힘을 예측한다는 말에는 세 가지 뜻이 있다.** 측정한 힘은 지금 무슨 일이 일어나는지 알려주는 **입력**이다. 예측한 미래 힘은 이 동작을 하면 어떤 힘이 생길지 나타내는 **예상 결과**다. 목표 힘은 추종 제어기에 보내는 **명령**이다. ForceVLA, Facet-0, ForceVLA2가 각각의 사례다. 코드에서도 플로 헤드가 출력한 수치의 물리적 단위는 배포 인터페이스가 정한다. 예를 들어 openpi의 DROID 예제는 관절 속도와 그리퍼 위치 모드로 로봇을 연다. [ForceVLA](https://arxiv.org/html/2505.22159#S3) · [Facet-0 §4.2·5.3](https://arxiv.org/html/2609.01596#S4.SS2) · [ForceVLA2](https://arxiv.org/html/2603.15169#S3) · [공식 DROID 실행 코드](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/droid/main.py#L79-L80)

**모터까지의 경로.** 이 표본에서 Bi-LAT·Bi-VLA의 정책 출력에는 관절 토크 **참조**가 있고, TANGO의 VLA 출력은 별도 추종기에 줄 전신 **기준 궤적**이다. 실물 한 정책이 장기 단계 선택, 보행 균형, 손의 목표 접촉력, 모터 전류까지 함께 생성한 평가는 확인하지 못했다. 관절 가속도나 마찰계수를 그런 정책의 실행 명령으로 사용한 사례도 이 표본에서는 미확인이다. [Bi-LAT 제어식](https://arxiv.org/html/2504.01301v2#S3) · [Bi-VLA 제어식](https://arxiv.org/html/2509.18865v1#S3) · [TANGO 배포](https://arxiv.org/html/2609.09158v2#S3.SS4) · [Opt2VLA 제어기](https://arxiv.org/html/2609.23968v1#S3)

**강성의 학습에는 별도의 식별 문제가 있다.** 한 축에서 천천히 누르면 힘의 크기는 대략 강성과 평형점에서 벗어난 거리의 곱이다. 팔이 실제로 멈춘 위치와 힘만 기록했다면, 같은 접촉을 높은 강성·작은 변위와 낮은 강성·큰 변위가 모두 설명할 수 있다. CompVLA는 측정 힘에 따른 규칙으로 강성 시연값을 구성한다. **Compliance for Free**는 양방향 시연에서 조작자가 움직인 쪽의 자세를 의도한 평형점으로 간주하고, 변위·힘이 충분해 강성을 식별할 수 있는 축과 시점에만 학습 손실을 준다. 두 정책 모두 강성을 내지만 그 값에 대해 시연이 주는 근거가 다르다. [CompVLA 부록 B.2](https://arxiv.org/html/2609.23614#A2.SS2) · [Compliance for Free §III-A–C](https://arxiv.org/html/2609.19976#S3.SS1)

<a id="integration-criteria"></a>

## 통합의 판정 기준

**공동 학습하는 모듈, 정책이 선택하는 물리량, 배포 시 이를 수정하는 제어기를 각각 기록한다.** 하나의 체크포인트·Transformer·학습 손실을 쓴다는 사실만으로 전체 제어가 한 정책 안에 있다고 판정하지 않는다. 반대로 관절 목표를 추종하는 고정 PD가 있다는 이유만으로 전신 의사결정이 외부에 있다고 판정하지도 않는다. 아래는 문헌을 대조하기 위한 분류 기준이며 저자들이 공통으로 사용하는 등급 체계는 아니다.

| 판별 항목 | 확인할 내용 | 구분되는 사례 |
|---|---|---|
| 관측의 통합 | 촉각·힘이 현재 실행의 입력인지, 미래 예측·학습 감독인지 | ForceVLA의 실행 시 힘 입력, Facet-0의 미래 wrench, FD-VLA·HapticVLA의 학습 시 감독은 서로 다른 역할이다. |
| 행동의 통합 | 운동과 목표 힘·강성을 같은 정책이 선택하는지 | CompVLA의 운동·강성 출력과 별도 VLM·VIC가 강성을 정하는 CompliantVLA-adaptor를 구분한다. |
| 전신 의사결정 | 다리 관절 목표까지 고르는지, 몸통·속도·동작 모드를 별도 정책에 보내는지 | HumanVLA의 전신 관절 목표와 WholeBodyVLA·Ψ₀·QuadArm-VLA의 하위 RL 제어기 인터페이스는 다르다. |
| 후속 학습의 대상 | 원래 VLA의 가중치가 바뀌는지, 고정 VLA 옆의 보정 actor만 바뀌는지 | ForceRFT·TORL-VLA는 고정된 VLA와 학습하는 보정 정책을 구분해야 한다. Real-Time EXPO-FT는 VLA도 갱신하지만 배포 시 edit policy·critic이 남는다. |
| 명령의 최종 결정 | 제안값이 그대로 실행되는지, filter·safety shield·상태 기반 보정이 바꾸는지 | PaCo-VLA의 임피던스 제안과 수동성 필터의 적용값, ForceRFT의 residual 제안과 controller가 받아들인 목표를 나눈다. |
| 평가의 결합 | 이동·팔·힘·상태 전환이 같은 시행에서 함께 검증됐는지 | 같은 행동 벡터에 필드가 있어도 다른 벤치마크·기체에서 따로 검증했다면 동시 수행의 증거는 아니다. |

기존 사례의 원문은 위 [물리량 비교](#정책이-결정하는-물리량)와 아래 논문별 표를 따른다. 새 경계 사례는 [CompliantVLA-adaptor v2 §III-C](https://arxiv.org/html/2601.15541v2#S3.SS3), [WholeBodyVLA v2 부록 A.1](https://arxiv.org/html/2512.11047v2#A1.SS1), [ForceRFT v1 §IV-C/D](https://arxiv.org/html/2609.22840v1#S4.SS3), [Real-Time EXPO-FT v1 §IV-B](https://arxiv.org/html/2609.18207v1#S4.SS2)에서 확인했다.

이 구분을 적용하면 **엄격한 단일 정책 후보**, **일부 물리량을 직접 정하는 통합 후보**, **별도 제어기를 둔 비교군**을 같은 표에 두면서도 기여를 혼동하지 않을 수 있다. 여러 헤드를 쓴다는 사실 자체보다, 실행 중 접촉·균형·태스크 전환을 누가 최종 결정하는지가 중요하다.

## 추가 조사

접촉 관련 아홉 편의 비교를 보존한다. ACP·FTP-1·HapticVLA·N₀-VTLA는 현재 원장에서 대응 항목이 확인되지 않아 외부 문헌으로 표시한다. [ACP 원문](https://arxiv.org/abs/2410.09309) · [FTP-1 원문](https://arxiv.org/abs/2606.13102) · [HapticVLA 원문](https://arxiv.org/abs/2603.15257) · [N₀-VTLA 원문](https://arxiv.org/abs/2607.23782)

| 연구 | 원문에서 확인한 내용 | 이 방향에 주는 근거 |
|---|---|---|
| **Adaptive Compliance Policy (ACP)** · ICRA 2025 | RGB·말단 자세·힘 이력으로 확산 정책이 참조 행동과 강성을 생성한다. 시연에서 모든 축의 강성을 복원하기 어려워, 힘 방향에서 순응성을 근사한다. 물체 뒤집기 5조건, 방법당 총 100회에서 ACP는 96/100, 균일 강성의 compliant policy는 23/100이었다. | 가변 강성을 학습한 시각운동 정책의 직접 선행이다. 첫 공개는 **2024년 10월 12일**, π0는 **10월 31일**이다. CompVLA의 기여를 볼 때는 언어·범용 정책에 추가한 부분과 시연에서 강성을 정한 방법을 따로 봐야 한다. [ACP §III–IV](https://arxiv.org/html/2410.09309#S3) · [ACP 공개일](https://arxiv.org/abs/2410.09309) · [π0 공개일](https://arxiv.org/abs/2410.24164) |
| **Reactive Diffusion Policy (RDP)** · RSS 2025 | 느린 확산 정책이 잠재 행동 청크를 만들고, 빠른 디코더가 청크 실행 중 새 촉각을 20~30 Hz로 읽어 동작을 수정한다. | 시각·촉각 모방학습만으로 비교할 수 있는 기준이다. Fast–Slow VLA의 이득 중 얼마가 빠른 접촉 피드백에서 오는지 분리할 수 있다. [RSS 논문](https://www.roboticsproceedings.org/rss21/p052.html) · [제어 구조 §IV-B](https://arxiv.org/html/2503.02881#S4.SS2) |
| **Force Policy** · RSS 2026 | 접촉면에서 힘을 조절할 방향과 움직일 방향을 나타내는 국소 좌표계를 시연에서 추출한다. 전역 시각 정책과 빠른 국소 힘 정책이 비동기로 실행된다. 실물 Flexiv에서 연마·삽입 계열 세 과제를 평가했다. | 같은 일을 분리된 두 정책이 얼마나 잘하는지 보여주는 대조군이다. 접촉면 좌표계와 빠른 힘 제어를 제공하는 기준선을 함께 두어야 단일 모델 통합의 이득을 판단할 수 있다. [RSS 논문](https://www.roboticsproceedings.org/rss22/p128.html) · [정책과 스케줄러 §IV-B/C](https://arxiv.org/html/2602.22088#S4.SS2) |
| **FTP-1** · CoRL 2026 | π0.5에 센서별 인코더와 공통 촉각 전문가를 붙여 서로 다른 형태의 촉각 데이터를 함께 학습한다. 처음 보는 센서 조합 두 곳에서 삽입·닦기 세 과제로 미세조정했다. | 센서 한 종류의 단순 추가에서 **다른 센서로 전이하는 접촉 표현**까지 질문이 넓어졌다. 같은 구조로 대규모 촉각 사전학습의 기여를 비교한 결과가 아래에 있다. [구조 §2.3](https://arxiv.org/html/2606.13102#S2.SS3) · [전이 실험 §4.1](https://arxiv.org/html/2606.13102#S4.SS1) · [CoRL 채택 목록](https://2026.corl.org/program/accepted-papers/) |
| **N₀-VTLA** · arXiv 2026 | π0.5의 상태·행동 표현을 계승하고 미래 촉각을 예측하는 잠재 표현을 행동 전문가에 연결한다. 배포 궤적의 상대적 진행도와 물체를 떨어뜨린 사건 등으로 좋은 행동을 표시하고, 같은 정책을 오프라인에서 개선한다. | 촉각은 정책의 관측이면서 학습한 행동을 평가하는 근거가 된다. 저자 코드의 촉각 제거·교환 검사는 표현이 입력에 의존하는지 진단한다. 실물 행동 개선은 별도의 롤아웃 결과에서 확인해야 한다. [학습 §4.4](https://arxiv.org/html/2607.23782#S4.SS4) · [저자 코드의 촉각 개입 검사](https://github.com/neoteai/N0-VTLA/blob/4e3174d6a54d9618c67728d8a2973b2b9cf05ace/docs/TACTILE_CAUSAL_PROBE.md) |
| **HapticVLA** · IROS 2026 | 과도한 파지력에 불이익을 주는 촉각 보상으로 교사를 학습하고, 교사의 행동을 촉각 인코더가 없는 학생에 증류한다. 배포 시 학생은 시각·언어·로봇 상태를 사용한다. | 훈련에 촉각을 써서 익힌 조작 습관과 이번 접촉에서 관측한 미끄러짐에 즉시 반응하는 능력을 분리할 수 있다. [IEEE 게재본](https://doi.org/10.1109/IROS61738.2026.11777360) · [학생 정책 §III-B](https://arxiv.org/html/2603.15257#S3.SS2) |
| **Facet-0** · arXiv 2026 | 플로 헤드가 운동과 그 운동이 유발할 미래 손목 wrench를 공동 예측한다. 배포 후 RL에서 평가·수정하는 것은 실행 가능한 Cartesian 행동이며, 예상 wrench는 보조 출력이다. | ‘action–wrench 공동 예측’이라는 표현만으로 목표 힘 명령으로 분류하면 혼동이 생긴다. 힘을 **예측해 움직임을 평가**하는 접근과 힘을 **선택해 제어기에 전달**하는 접근을 직접 비교할 수 있다. [공동 예측 §4.2](https://arxiv.org/html/2609.01596#S4.SS2) · [실행·적응 §5.3](https://arxiv.org/html/2609.01596#S5.SS3) |
| **ContactBench 1.0** · arXiv 2026 | 생활 접촉 과제 중 여섯 개를 골라 시각 정책 DP·π0.5와 시촉각 정책 RDP·FTP-1을 평가했다. 과제당 시연 100개를 수집했고, 실제 평가한 정책·과제 조합당 30회 시행했다. | 성공률, 진행도, 최대 손목 힘, 완료 시간을 함께 보고한다. 손가락 뒷면의 충돌은 손끝 촉각 센서의 관측 영역 밖이었고, 도구가 손 안에서 미끄러지는 신호는 일부 과제에서 조기 종료를 유발했다. [평가 §V-A](https://arxiv.org/html/2610.24512#S5.SS1) · [실패 분석 §V-C](https://arxiv.org/html/2610.24512#S5.SS3) |
| **Tune to Learn** · RSS 2026 | 같은 위치 명령도 하위 제어 이득에 따라 시연자가 기록하는 행동과 배포 시 예측 오차에 대한 응답이 달라진다. 행동 복제 실험에서 수집 이득과 실행 이득의 효과를 분리했다. | 목표 강성을 추가한 모델을 비교할 때 **데이터 수집 시 이득과 평가 시 이득**을 모두 기록해야 한다. 관측한 성능차를 정책 출력과 추종 제어기 중 어디에 귀속할지 판단하는 근거다. [RSS 논문](https://www.roboticsproceedings.org/rss22/p139.html) · [행동 복제 실험 §V-A](https://arxiv.org/html/2604.02523#S5.SS1) |

<a id="deployment-update"></a>

## 배포 구조와 후속 학습의 보강

2026-12-02에 **10편**을 추가 대조했다. 아래 9편은 기존 원장에 있었으나 이 문서의 59편 비교에는 없었다. **QuadArm-VLA**는 2026-11-30 공개된 외부 문헌으로, 원장 제목·별칭·arXiv ID 대조에서 대응 항목을 찾지 못했다. 이 절에 비교 근거를 보관하며 등록·등급 변경은 수행하지 않았다. 기술적 설명은 각 행의 판본·절에 한정한다.

### 전신 행동과 외부 추종기

| 연구·수록 상태 | 행동 출력과 실행 경계 | 저자 한계·후속 방향 및 비교 역할 |
|---|---|---|
| **WholeBodyVLA** · [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ff7373914a96956f2a7cacbdf3b0b8d8-Abstract-Conference.html) · 기존 `pr-0987` | VLA가 조작·이동 잠재 행동을 예측하고 decoder가 상체 관절각과 LMO RL용 이동 명령으로 바꾼다. LMO는 전후·좌우·회전의 삼진 지시와 높이를 받아 균형·시작·정지를 담당한다. | **저자:** 긴 태스크·정교한 조작의 한계; 경량 mapping·기억·능동 지각이 후속 방향. 통합 잠재 표현의 사례이며 실물 단일 VLA의 다리 관절 직접 제어로 분류하지 않는다. [v2 §3.2·5](https://arxiv.org/html/2512.11047v2#S3.SS2) · [부록 A.1 실행](https://arxiv.org/html/2512.11047v2#A1.SS1.SSS0.Px3) |
| **Ψ₀ / Psi-Zero** · [RSS 2026](https://www.roboticsproceedings.org/rss22/p021.html) · 기존 `pr-1204` | VLM+flow MM-DiT가 **36차원: 상체 28+하체 명령 8**을 생성한다. 하체 8축은 몸통 자세·높이·베이스 속도·yaw 관련 명령이며, **AMO**가 하체 15개 관절 목표로 바꾼다. 시스템 전체의 43관절과 VLA 출력 36차원은 다르다. | **저자:** 연산·시간에 따른 학습 데이터 확장 제약과 기체 적재량 제약. v1의 AMO 구성과 이후 공개 저장소의 다른 controller 구성을 섞지 않는다. [v1 §III-A·V](https://arxiv.org/html/2603.12263v1#S3.SS1) · [기존 판본·배포 노트](../2026/RSS/2026_RSS_An-Open-Foundation-Model-Towards-Universal-Humanoid-Loco-M/03_method.md) |
| **QuadArm-VLA** · arXiv 2026-11-30 · 외부 | π₀.₅가 팔 관절 목표, 팔 장착부 roll/pitch, 베이스 속도, 그리퍼를 한 청크로 낸다. 팔은 PD가 추종하고 학습한 하체 정책이 다리 접촉·안정화를 맡는다. training-time action conditioning으로 청크 사이 명령 공백을 줄인다. | **저자 §5·7:** 기체별 데이터 의존, 다른 사족 기체 적응 효율 미검증; 로봇 없는 영상 활용이 후속 방향. 서랍 단계 순서와 작은 지우개 잔여 흔적에서 기억·지각의 한계도 보고했다. 별도 전신 제어기를 쓰는 최신 경계 사례다. [v1 §3.3–3.4](https://arxiv.org/html/2611.40244v1#S3.SS3) · [한계](https://arxiv.org/html/2611.40244v1#S5) |
| **FLoRe — Learning Force-Reactive Humanoid Loco-Manipulation** · arXiv 2026 · 외부 · **비언어 비교군** | diffusion 정책이 양손 자세·그리퍼·**손별 3축 목표 힘**과 몸통 자세를 공동 생성하며, Push Gantry에서는 발 자세도 예측한다. 측정 wrench는 입력이다. 하위 전신 정책은 힘 오차 적분으로 옮긴 기준 위치를 추종하도록 학습하며 최종 관절 위치를 출력한다. | **평가 범위:** 언어 조건 VLA가 아니며 상위 정책과 전신 제어기는 별도다. 하위 훈련의 가상 접촉면은 마찰이 없고, 실물 측방·하향 힘 추종은 더 약했다. 명시적 future-work 목록은 없다. 힘과 운동의 공동 출력 및 관측/명령 제거 비교가 유용하다. [v1 §III-A/C](https://arxiv.org/html/2610.35862v1#S3.SS1) · [§IV-C/F](https://arxiv.org/html/2610.35862v1#S4.SS3) |

### 접촉 후속 학습과 보정 정책

| 연구·수록 상태 | 학습하는 부분·실제 실행 행동 | 저자 한계·후속 방향 및 비교 역할 |
|---|---|---|
| **CompliantVLA-adaptor** · arXiv v2, under review · 기존 `pr-1170` | VLA의 목표 운동 옆에서 **별도 VLM**이 임피던스 prior를 제안한다. 힘 기반 scaling으로 강성을 바꾸고 최종 감쇠는 강성·유효 질량·감쇠비에서 계산한다. | **저자 §VI:** VLM 지연, API 비용·온보드 연산 부담, 미관측 물체·환경 일반화. VLA 내부에서 운동·강성을 함께 학습하는 CompVLA와 구분하는 모듈형 기준선이다. [v2 §III-B/C](https://arxiv.org/html/2601.15541v2#S3.SS2) · [한계](https://arxiv.org/html/2601.15541v2#S6) |
| **TORL-VLA** · arXiv 2026 · 기존 `pr-1164` | tactile-derived wrench를 넣은 VLA가 행동과 **예상 미래 wrench**를 공동 예측한다. 온라인 단계에서는 그 VLA를 고정하고 stage estimator가 고른 actor-critic head로 실행 청크를 보정한다. 사람 개입 경계를 value 학습에 반영한다. | **저자 §6:** latch-box의 제한된 접촉 병목, 센서 잡음·보정·좌표 오차, 사람이 개입하는 시점의 신뢰성. 다른 물체·접촉·기체 검증이 필요하다. 미래 wrench를 곧바로 목표 힘 명령으로 분류하지 않는다. [v3 §3.1–3.2](https://arxiv.org/html/2606.09337v3#S3.SS1) · [한계](https://arxiv.org/html/2606.09337v3#S6) |
| **ForceRFT** · arXiv 2026 · 기존 `pr-1165` | force-conditioned **SmolVLA prior는 고정**하고 손목 wrench·변화량·선택된 기본 운동을 받는 actor가 **6축 TCP 자세 residual**을 학습한다. 사람 교정은 모방 손실, 검증된 자율 구간은 critic/actor 갱신에 쓴다. | **저자 §VI:** 다단계 조작에서 국소 접촉 복구와 태스크 진행의 조정이 후속 방향. 힘을 읽는 위치 보정 정책이며 독립적인 목표 힘·강성 출력은 아니다. 청크 실행 중 최신 피드백을 사용하는 별도 actor의 기준선이다. [v1 §IV-B–D](https://arxiv.org/html/2609.22840v1#S4.SS2) · [결론](https://arxiv.org/html/2609.22840v1#S6) |

### 청크 실행과 반응성

RTC(`pr-1002`), PaceVLA(`pr-1001`), Real-Time EXPO-FT(`pr-1201`)의 방법·평가·저자 한계는 [VLA 경량화와 실행 비용의 실행 시간 배분](./04-2_vla_efficiency.md#5-실행-시간과-추론-시간의-배분)에 한 번만 정리했다. 행동 공간 관점에서 덧붙일 점은 세 가지다. RTC는 청크 연결과 지연 처리를 바꾸며 힘·토크 차원을 추가하는 방법이 아니다. PaceVLA의 quantization은 시간적 행동 병합이고, 실물 ALLEX 평가는 상체 조작이라 보행 균형 내재화의 근거가 아니다. Real-Time EXPO-FT는 VLA를 함께 학습해도 배포 때 editor·critic이 남으므로 단일 actor로 적지 않는다. [RTC v2 §3–4·6](https://arxiv.org/html/2506.07339v2#S3) · [PaceVLA v2 §3·부록 C–D](https://arxiv.org/html/2610.25961v2#S3) · [Real-Time EXPO-FT v1 §IV-B·VI](https://arxiv.org/html/2609.18207v1#S4.SS2)

## 수치로 본 효과와 한계

| 확인하려는 효과 | 같은 논문 안의 비교 | 해석 가능한 범위 |
|---|---|---|
| 정책이 강성을 선택할 때 | CompVLA의 실물 Pivot에서 예측한 가상 변위를 유지하고 강성을 고정하면 성공 **4/10**, 학습한 강성을 쓰면 **7/10**이었다. | 같은 과제에서 강성 선택이 행동을 바꾼 근거다. 10회 규모이며 독립적인 감쇠 출력은 이 비교의 변수가 아니다. [CompVLA 표 3](https://arxiv.org/html/2609.23614#S5) |
| 촉각 사전학습을 추가할 때 | FTP-1의 미관측 센서 두 설정, 세 과제에서 평균 성공률은 **46.6%**였다. 같은 촉각 구조에 FTP-1 사전학습을 생략한 비교군은 **15.0%**였다. 두 삽입 과제는 각각 100개, 닦기는 50개 시연으로 미세조정했다. | **31.6%p**는 이 미세조정 조건에서 사전학습을 추가한 차이다. 새 센서에 학습 없이 배포한 수치로 읽을 수 없다. [FTP-1 표 3](https://arxiv.org/html/2606.13102#S4.SS1) |
| 촉각이 실제 접촉을 더 잘 다루게 했는지 | 독립 연구인 ContactBench의 실물 너트 체결에서 **π0.5와 FTP-1 모두 14/30 성공**이었다. 최대 손목 힘이 40 N을 넘은 시행은 각각 **27%와 83%**였다. | 성공률만 쓰면 두 모델이 동률이다. 힘까지 보면 물체에 가한 부하가 달랐다. 40 N은 이 벤치마크에서 정한 관측 기준이다. 두 정책은 구조와 사전학습 이력도 달라, 촉각만의 효과를 알려면 같은 정책에서 센서 입력을 바꾼 비교가 필요하다. [ContactBench 표 III·실패 분석](https://arxiv.org/html/2610.24512#S5) |
| 힘을 읽는 것과 목표 힘을 보내는 것 | FLoRe의 3과제 합계에서 전체 방법은 **24/30**, 예측 힘을 하위 제어기에 전달하지 않는 변형은 **11/30**이었다. 힘 관측을 제거한 변형은 **20/30**이었다. | 이 실험에서는 힘 명령을 제거한 손실이 더 컸다. 비언어 diffusion+별도 전신 제어기에서의 결과이며 VLA 일반의 우열로 확대하지 않는다. [FLoRe v1 표 II·§IV-F](https://arxiv.org/html/2610.35862v1#S4.SS6) |
| 이동·접촉 과제의 부분 진행 | QuadArm-VLA는 실물 5과제, 과제당 10시행에서 평균 **91% task progress**를 보고했다. | 단계별 부분 점수를 포함하므로 **91% 전체 성공률**로 적지 않는다. 제어기 실험의 추종 정확도와 최종 시스템의 진행도도 서로 다른 측정량이다. [v1 §4.1·4.4](https://arxiv.org/html/2611.40244v1#S4.SS1) · [진행도 정의 §6.2](https://arxiv.org/html/2611.40244v1#S6.SS2) |

<a id="action-timing"></a>

## 행동의 시간 범위와 실행 비용

행동 벡터가 풍부해져도 **새 접촉 관측이 언제 다음 명령에 반영되는지**는 별도로 확인해야 한다. H는 예측 청크 길이, E는 새 계획을 반영하기 전 실행하는 길이, N은 diffusion/flow 생성 반복 수로 구분한다. 모델의 행동 시간 간격이 Δt이면 HΔt는 예측 범위지만, 실제 관측 갱신 간격은 추론·통신·스케줄링에 따라 달라진다. 처리량 H/T와 servo 주파수도 같은 값이 아니다. [경량화 문서의 측정 범위](./04-2_vla_efficiency.md#비용의-측정-범위)

| 시간에 관한 주장 | 원문에서 구분되는 실행 경로 | 비교에 주는 의미 |
|---|---|---|
| **고주파 힘 제어** | CompliantVLA-adaptor는 VLM 약 **1 Hz**, VLA 약 **3 Hz**, 힘 조절 VIC **1000 Hz**로 구분한다. [v2 §III-C](https://arxiv.org/html/2601.15541v2#S3.SS3) | 1000 Hz는 VLA의 새 관측 추론 빈도가 아니다. 접촉 급변 대응의 주체는 하위 VIC다. |
| **고주파 전신 실행** | Ψ₀의 **60 Hz**는 버퍼를 읽어 RL 제어기로 보내는 control thread다. VLA inference thread는 더 느리다. [v1 부록 IX-C](https://arxiv.org/html/2603.12263v1#S9.SS3) | 다리 관절 명령의 공급 주기와 시각언어 관측의 갱신을 나눠 기록한다. |
| **청크 내부의 접촉 수정** | ForceRFT는 요청 시점의 기본 청크를 현재 실행 시점에 맞춰 선택하고, 그때의 손목 피드백으로 residual을 정한다. **30 Hz는 모델 시간축**이다. [v1 §IV-C](https://arxiv.org/html/2609.22840v1#S4.SS3) | 명목 action rate를 실제 피드백 빈도로 읽지 않는다. 관측·선택·controller 수락 시각을 확인해야 한다. |
| **추론 중 계속 움직이기** | RTC는 실행 확정 prefix를 보존해 다음 청크를 잇는다. Real-Time EXPO-FT는 추가로 최신 관측을 받는 editor·critic으로 후보를 수정·선택한다. [RTC v2 §3](https://arxiv.org/html/2506.07339v2#S3) · [Real-Time EXPO-FT v1 §IV-B](https://arxiv.org/html/2609.18207v1#S4.SS2) | 대기 제거, 청크 연속성, 새 관측에 대한 보정은 각각 다른 기능이다. 비동기 실행만으로 청크 내부의 모든 행동이 최신 관측을 사용하지는 않는다. |
| **더 빠른 작업 완료** | PaceVLA는 행동을 시간적으로 병합하며, 실물 제어기의 강성·속도 설정을 함께 사용한다. [v2 부록 C.4](https://arxiv.org/html/2610.25961v2#A3.SS4) | 모델 연산 감소와 움직임 자체의 가속을 분리하고, 접촉력·정밀도·실패를 함께 비교한다. |

**비용과 물리 기능의 연결은 아직 확인할 항목이 많다.** 경량화 문헌의 메모리·지연·일반 조작 성공률은 유용하지만, 그 자체로 목표 힘·강성·발 접촉·균형의 보존을 입증하지 않는다. 토큰 pruning·양자화·생성 반복 감소를 통합 VLA에 적용한 결과를 읽을 때는 같은 정책의 원래 행동 차원, 힘 오차·최대 힘·접촉 손실, 외란 뒤 최초 수정 시각을 함께 확인해야 한다. 이는 문헌 간 **비교 해석**이며 새로운 실험 결과가 아니다. [비용·기능·한계 비교 32편](./04-2_vla_efficiency.md) · [보정 주기와 추가 비용](./04-2_vla_efficiency.md#feedback-cost)

## 2026-12-05 추가 조사

### 범위와 검색

- 기간: 2026-12-02 보강 이후. arXiv 공개·갱신 2026-11-20~12-05를 중심으로 하고, 그 이전 공개라도 CoRL 2026 채택이 OpenReview에서 확인된 미수록 논문을 더했다. 조사일 2026-12-05.
- arXiv API(제출일 2026-11-20~12-05): `(abs:"vision-language-action" OR abs:VLA) AND (abs:humanoid OR abs:"whole-body" OR abs:"loco-manipulation" OR abs:"mobile manipulation" OR abs:legged)` 28건, 같은 앞부분 `AND (abs:"cross-embodiment" OR abs:"action space" OR abs:"action representation" OR abs:tokenizer OR abs:embodiment)` 103건(100건 확인), `AND (abs:force OR abs:tactile OR abs:impedance OR abs:compliance OR abs:torque)` 22건. cs.RO 목록(2026-11 전체, 2026-11-30~12-04)의 제목도 훑었다.
- OpenReview 검색(각 25건): `humanoid vision-language-action whole-body`·`cross-embodiment action space`·`action tokenizer vision-language-action`·`vision-language-action latency humanoid`, 그리고 본문 외부 문헌(PanoVLA·UniWAM·ABot-M0.5·Uni-VLaT·FWBC-VLA·QuadArm-VLA·Opt2VLA·CompVLA·N₀-VTLA·Facet-0·ContactBench·Compliance for Free·ForceVLA2·PaCo-VLA)의 이름별 게재 상태. Humanoids 2026 채택 목록은 찾지 못했다. arXiv MCP와 Semantic Scholar는 rate limit으로 쓰지 못했다.
- 아래 arXiv ID·제목은 export API `id_list`로 대조했다. 모두 원장 미등록 [외부]이며, 수치는 초록 기준이다.

### 새로 확인한 흐름

- **휴머노이드 VLA는 하위 전신 제어기를 유지한 채, 그 실행 특성을 상위 정책 학습에 넣는 쪽으로 움직였다.** DiffGR00T는 학습한 world model을 거쳐 고정 SONIC의 실행 손실을 GR00T N1.7 행동 헤드로 역전파해 HumanoidArena 4과제를 59.2%에서 71.7%로 올렸다(초록, 시뮬레이션). CHAMP는 대상 제어기로 생성한 replay 자료로 action expert를 학습해 G1 실물 7과제 91.4%를 보고했다(초록). DQ-Flow는 RL이 몸통·무릎·발목 기준을 추종하고 허리·팔·그리퍼는 직접 명령하는 혼합 인터페이스를 비동기 재계획에서 동기화한다(초록, 비언어 비교군). [외부] [DiffGR00T](https://arxiv.org/abs/2611.32665) · [CHAMP](https://arxiv.org/abs/2611.30449) · [DQ-Flow](https://arxiv.org/abs/2612.01427)
- **전신 행동을 한 번에 내지 않고 몸의 부분별로 차례로 생성하는 설계가 나왔다.** HAF-VLA는 π₀.₅ 가중치에서 시작해 같은 전신 행동 공간을 이동·머리, 허리, 전신 조작 순으로 denoise하고 앞 단계 행동을 KV cache로 넘긴다(초록, CoRL 2026). OpenHLM은 관절 기반 전신 원격조작과, 고정·바퀴형 양팔 기체에서 사전학습한 VLA를 휴머노이드 전체 행동 공간으로 옮기는 recipe로 GR00T N1.6·Ψ₀를 시연 시간 절반 이하로 앞섰다고 보고했다(초록, CoRL 2026 Spotlight). [외부] [HAF-VLA](https://arxiv.org/abs/2610.26584) · [OpenHLM](https://arxiv.org/abs/2606.22174)
- **하위 추종기도 힘과 기체 차이를 직접 다루기 시작했다.** Thor2는 동작–손 힘 정렬 시연으로 학습한 force-aware WBC로 G1 시뮬레이션 부하 추종 85.3%를 보고했고, VLA 아래에 두면 카트 밀기·당기기 성공률이 최대 50%p 올랐다(초록, 시뮬레이션). Zero-Tracker는 관절 setpoint 대신 동작–wrench 이중 공간 임피던스로 상용 휴머노이드 33종을 zero-shot 추종한다(초록, 시뮬레이션). [추론] 같은 VLA 출력이라도 하위 추종기 선택이 성공률을 바꾸는 축이 커졌다. [외부] [Thor2](https://arxiv.org/abs/2612.05666) · [Zero-Tracker](https://arxiv.org/abs/2612.05294)
- **기체 간 행동 표현은 운동학 구조를 정책 입력으로 넣는 방향으로 갔다.** OmniAct는 장면 속 운동학 그래프에 조건화해 노드별 상대 관절 운동을 생성하고, 절차 생성한 기체 100만 개로 학습해 held-out 2,000회에서 63.0%(π₀.₅ 17.8%)를 보고했다(초록). HoloBrain-0.5는 URDF의 관절 축·좌표계·TCP를 표준화한 공유 행동 공간을 쓰고, 시뮬레이션 6설정에서 이산 정책이 연속 정책보다 높았다(56.77% 대 49.71%, 초록). Being-H0.5는 사람 손 동작과 로봇 30종의 제어를 의미가 정렬된 슬롯에 매핑한다(초록, CoRL 2026 Oral). [외부] [OmniAct](https://arxiv.org/abs/2611.33158) · [HoloBrain-0.5](https://arxiv.org/abs/2611.34449) · [Being-H0.5](https://arxiv.org/abs/2601.12993)
- **행동 토크나이저가 기체와 사람 자료를 잇는 공통 인터페이스로 쓰인다.** NAT는 49k시간 자료로 학습한 인과 토크나이저가 미관측 기체에서 FAST보다 낫고, 사람 손 동작만으로 학습해도 로봇 자료 토크나이저에 가깝다고 보고했다(초록). X-Tokenizer는 첫 잔차 단계를 의미 학습에 쓰는 토크나이저를 VLA 사전학습의 감독으로 썼다(초록, CoRL 2026). [외부] [NAT](https://arxiv.org/abs/2611.28873) · [X-Tokenizer](https://arxiv.org/abs/2606.14752)
- **새 기체 전이 실패의 원인을 분리하는 진단이 나왔다.** Robot-to-Robot Transfer는 공개 VLA 체크포인트 5종에서 그리퍼의 외형과 물리를 따로 바꿔 정책별 주원인을 찾았고, 기저 좌표계를 15° 돌리면 상대 행동 정책 성공이 120회 중 18–74회였다가 probe 동작 6개로 보정하면 87–114회가 됐다(초록). How Force Enters Matters는 손목 wrench를 상태에 넣어도 BC 미세조정 VLA가 힘에 행동을 묶지 못하고 접촉 뒤에도 계속 누르는 실패를 보고했다(초록). [외부] [Robot-to-Robot Transfer](https://arxiv.org/abs/2611.41730) · [How Force Enters Matters](https://arxiv.org/abs/2611.36786)

### 기존 서술의 보완·정정

- [추가 조사](#추가-조사) 표의 Tune to Learn 행: 원장에 `pr-1197`(FULL_TEXT_CHECKED, RSS 2026)로 등록돼 있다. 행에 안정 ID가 없고, 짝 gap 신호 표의 "[외부] Tune to Learn"도 이 ID로 읽는다.
- [정책이 결정하는 물리량](#정책이-결정하는-물리량)과 [통합의 판정 기준](#integration-criteria)의 CompVLA는 OpenReview에서 CoRL 2026 Poster로, ForceVLA2(arXiv:2603.15169)는 CVPR 2026으로 표기된다. 본문에는 게재처가 없다. [CompVLA](https://openreview.net/forum?id=9SnXCYklB0) · [ForceVLA2](https://openreview.net/forum?id=UcpJvt4fkj)
- [전신 행동과 외부 추종기](#전신-행동과-외부-추종기)의 QuadArm-VLA(arXiv:2611.40244): 같은 시스템(Go2와 ARX X5)이 OpenReview에 ICLR 2027 desk-rejected 제출본 "Bridging Vision-Language-Action Models and Whole-Body Controller via Structured Action Interfaces"로도 있다. 두 제목을 별개 문헌으로 세지 않는다. [OpenReview](https://openreview.net/forum?id=zcdBoTcon2)

### 추가 비교표

| 논문 | 공개·게재 | 바꾼 것 | 평가 조건 | 근거 |
|---|---|---|---|---|
| OpenHLM | arXiv 2606.22174v2 · CoRL 2026 Spotlight(OpenReview) | 관절 기반 전신 원격조작, 양팔 기체 사전학습 VLA를 휴머노이드 전체 행동 공간으로 전이, HuMI 공동 학습 | 실물 휴머노이드 장기 과제, GR00T N1.6·Ψ₀ 대비 | [외부] [초록](https://arxiv.org/abs/2606.22174) |
| HAF-VLA | arXiv 2610.26584 · CoRL 2026 poster(OpenReview) | 공유 전신 행동 공간을 이동·머리→허리→전신 조작 순으로 단계 denoise | 실물 휴머노이드 이동 조작 6과제 | [외부] [초록](https://arxiv.org/abs/2610.26584) |
| CHAMP | arXiv 2611.30449 | 사람·로봇 2,298시간으로 VLM이 몸·손 동작을 예측하도록 사전학습하고, 대상 제어기 replay 자료로 action expert 학습 | 시뮬레이션 7과제 84.8%, G1 실물 7과제 91.4% | [외부] [초록](https://arxiv.org/abs/2611.30449) |
| DiffGR00T | arXiv 2611.32665v2 | world model을 거쳐 고정 SONIC의 실행 손실을 VLA 행동 헤드로 역전파 | HumanoidArena 시뮬레이션 4과제 | [외부] [초록](https://arxiv.org/abs/2611.32665) |
| HumiAct | arXiv 2611.37799 | 상위 계획기와 GR00T 기반 공유 VLA·WBC로 내비게이션과 조작을 한 정책에 | 같은 경로 짝 시행 시뮬레이션, 실물 휴머노이드 | [외부] [초록](https://arxiv.org/abs/2611.37799) |
| DQ-Flow · 비언어 비교군 | arXiv 2612.01427 | RL 하체 기준 추종과 상체 직접 명령을 섞은 실행 인터페이스, 학습 때만 깊이 감독 | 27자유도 실물 4과제, 과제당 시연 100개, 61/80(기준 36/80) | [외부] [초록](https://arxiv.org/abs/2612.01427) |
| Thor2 | arXiv 2612.05666 | 동작–손 힘 정렬 시연으로 force-aware WBC 학습, 배포 때 손 힘 센서 없음 | G1 시뮬레이션·실물 zero-shot, VLA 아래 카트 과제(시뮬레이션) | [외부] [초록](https://arxiv.org/abs/2612.05666) |
| Zero-Tracker | arXiv 2612.05294 | 관절 setpoint 예측을 동작–wrench 이중 공간 임피던스 추종으로 교체 | 시뮬레이션 상용 휴머노이드 33종, zero-shot 76.2% | [외부] [초록](https://arxiv.org/abs/2612.05294) |
| OmniAct | arXiv 2611.33158v2 | 장면 속 운동학 그래프 조건, 노드별 상대 관절 운동을 flow로 생성 | 절차 생성 기체 100만, held-out 2,000회, 미관측 실물 1종 | [외부] [초록](https://arxiv.org/abs/2611.33158) |
| HoloBrain-0.5 | arXiv 2611.34449 | URDF 표준화 운동학 그래프의 공유 행동 공간, 연속(diffusion)·이산(잔차 FSQ와 지연 AR) 두 정책 | 시뮬레이션 6설정, 실물 7과제 | [외부] [초록](https://arxiv.org/abs/2611.34449) |
| Being-H0.5 | arXiv 2601.12993 · CoRL 2026 Oral(OpenReview) | 사람 손과 로봇 30종 제어를 의미 정렬 슬롯에, Mixture-of-Flow | LIBERO·RoboCasa, 실물 5종 | [외부] [초록](https://arxiv.org/abs/2601.12993) |
| NAT | arXiv 2611.28873 | 생성 중 실행 가능한 인과 신경 행동 토크나이저를 49k시간으로 학습 | 시뮬레이션 4벤치마크, 실물 1과제 | [외부] [초록](https://arxiv.org/abs/2611.28873) |
| X-Tokenizer | arXiv 2606.14752v2 · CoRL 2026 poster(OpenReview) | 의미 잔차 양자화 토크나이저를 사전학습 감독 신호로 | RoboTwin 2.0, 실물 | [외부] [초록](https://arxiv.org/abs/2606.14752) |
| Robot-to-Robot Transfer | arXiv 2611.41730 | 그리퍼 외형·물리 분리 교체, 기저 회전의 probe 보정 | LIBERO 공개 체크포인트 5종, 조건당 120회 | [외부] [초록](https://arxiv.org/abs/2611.41730) |
| How Force Enters Matters | arXiv 2611.36786 | 접촉·힘·흡착 조건 벡터를 FiLM으로 주입 | 실물 흡착 집기(접촉력 상한) | [외부] [초록](https://arxiv.org/abs/2611.36786) |
| Think Less, Act Better(AWARE) | arXiv 2612.05733 | 자기 증류로 언제·무엇을·얼마나 추론할지 학습 | 시뮬레이션, 실물 WidowX에서 추론 primitive 40.85% 감소 | [외부] [초록](https://arxiv.org/abs/2612.05733) |

## 열린 질문

한계·후속 과제·공백 서술은 [통합 VLA의 행동 공간 gap 신호](../research/gaps/04-1_vla_action_space_gaps.md)로 옮겼다.

- [논문별 한계와 후속 과제](../research/gaps/04-1_vla_action_space_gaps.md#논문별-한계와-후속-과제)
- [여러 연구에서 반복된 한계와 후속 방향](../research/gaps/04-1_vla_action_space_gaps.md#여러-연구에서-반복된-한계와-후속-방향)
- 하위 WBC를 고정한 채 실행 손실을 상위 VLA로 되돌리는 학습은 실물 G1과 1B 이하 정책에서도 이득을 내는가? [vla_action_space 신호](../research/gaps/04-1_vla_action_space_gaps.md#신호) (2026-12-05)
- 같은 VLA 출력에서 하위 추종기(SONIC·AMO·force-aware WBC)만 바꾸면 이동 조작 성공률은 얼마나 달라지는가? [vla_action_space 신호](../research/gaps/04-1_vla_action_space_gaps.md#신호) (2026-12-05)
- 운동학 그래프·URDF에 조건화한 행동 표현은 바퀴 베이스·보행 기체의 이동 축까지 넣어도 새 기체의 시연 수를 줄이는가? [vla_action_space 신호](../research/gaps/04-1_vla_action_space_gaps.md#신호) (2026-12-05)
- 기저 좌표계·그리퍼 물리가 바뀔 때 상대 행동과 절대 행동 중 어느 쪽이 적은 보정으로 전이되는가? [vla_action_space 신호](../research/gaps/04-1_vla_action_space_gaps.md#신호) (2026-12-05)
