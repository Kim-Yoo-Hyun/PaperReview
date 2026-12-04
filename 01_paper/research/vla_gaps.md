# VLA 정책 gap 신호

짝 문서(분야 정리): [04_vla.md](../synthesis/04_vla.md) · [OPENVLA_LINEAGE.md](../synthesis/OPENVLA_LINEAGE.md)

2026-12-05에 짝 문서의 열린 질문·한계·공백 절을 원문 그대로 옮겼다. 옮긴 서술은 규칙 이전의 연구자 해석(`CURATION-HYPOTHESIS`)이며 재개 승인이 아니다. 과거 후보 판정은 [종료·보류 결과](../../02_research/00_topics/RESULTS.md)를 따른다. `후속 연구 확인`과 `상태`는 `/goal-tree map`이나 `/blindspot`에서 이 신호를 다룰 때 채운다. 규칙은 [research/와 synthesis/의 역할](./README.md#research-vs-synthesis)에 있다.

| 신호 | 옮겨 온 곳 | 후속 연구 확인 | 상태 |
|---|---|---|---|
| [물체 자세·3D 추정을 단일 VLA의 행동에 연결하는 조건 — 2026-11-17](#물체-자세3d-추정을-단일-vla의-행동에-연결하는-조건--2026-11-17) | 04_vla.md | — | 미확인 |
| [같은 목표의 환경별 RL 적응을 단일 정책에 통합할 수 있는가 — 2026-11-17](#같은-목표의-환경별-rl-적응을-단일-정책에-통합할-수-있는가--2026-11-17) | 04_vla.md | — | 미확인 |
| [새 직접 선행의 학습 대상과 배포 구조](#새-직접-선행의-학습-대상과-배포-구조) | 04_vla.md | — | 미확인 |
| [단일 VLA의 RL 이득과 대안 설명 — 2026-11-08](#단일-vla의-rl-이득과-대안-설명--2026-11-08) | 04_vla.md | — | 미확인 |
| [Hindsight 목표](#hindsight-목표) | 04_vla.md | — | 미확인 |
| [기존 후보와 함께 심사한 VLA + RL 질문](#기존-후보와-함께-심사한-vla--rl-질문) | 04_vla.md | — | 미확인 |
| [Residual 재사용](#residual-재사용) | 04_vla.md | — | 미확인 |
| [행동 토큰화](#행동-토큰화) | 04_vla.md | — | 미확인 |
| [2026 문헌 보완: 검색·기억·언어·제어의 구분](#2026-문헌-보완-검색기억언어제어의-구분) | 04_vla.md | — | 미확인 |
| [시연 검색](#시연-검색) | 04_vla.md | — | 미확인 |
| [물체 집합 선택](#물체-집합-선택) | 04_vla.md | — | 미확인 |
| [지시 실행 가능성과 관측에 따른 행동 선택](#지시-실행-가능성과-관측에-따른-행동-선택) | 04_vla.md | — | 미확인 |
| [C1 재탐색 — 추가 관측을 언제 생략할 수 있는가?](#c1-재탐색--추가-관측을-언제-생략할-수-있는가) | 04_vla.md | — | 미확인 |
| [GAP-TERM — 자율 종료 조건에 따른 정책 선택](#gap-term--자율-종료-조건에-따른-정책-선택) | 04_vla.md | — | 미확인 |
| [GAP-DATA — 언어·행동 supervision을 언제 어떻게 보완할 것인가](#gap-data--언어행동-supervision을-언제-어떻게-보완할-것인가) | 04_vla.md | — | 미확인 |
| [넓은 주제로 다시 제안하지 않을 범위 — 2026-10-23](#넓은-주제로-다시-제안하지-않을-범위--2026-10-23) | 04_vla.md | — | 미확인 |
| [VLA 공백 후보의 추가 대조 — 2026-10-23 GAP-V2](#vla-공백-후보의-추가-대조--2026-10-23-gap-v2) | 04_vla.md | — | 미확인 |
| [GAP-LATENT — 영상에서 배운 행동 표현의 이득은 어떤 물리 조건까지 전달되는가?](#gap-latent--영상에서-배운-행동-표현의-이득은-어떤-물리-조건까지-전달되는가) | 04_vla.md | — | 미확인 |
| [GAP-MEMORY — 필요한 기억과 실행 능력 부족을 분리한 평가가 남는가?](#gap-memory--필요한-기억과-실행-능력-부족을-분리한-평가가-남는가) | 04_vla.md | — | 미확인 |
| [GAP-RETENTION — 올바른 replay로도 남는 지속학습 문제가 있는가?](#gap-retention--올바른-replay로도-남는-지속학습-문제가-있는가) | 04_vla.md | — | 미확인 |
| [RL 후학습에서 지시별 행동 구분 능력의 보존 조건 — GAP-LANGRET](#rl-후학습에서-지시별-행동-구분-능력의-보존-조건--gap-langret) | 04_vla.md | — | 미확인 |
| [World-model 후보 선택과의 연결](#world-model-후보-선택과의-연결) | 04_vla.md | — | 미확인 |
| [협업 도움 신뢰도와의 연결](#협업-도움-신뢰도와의-연결) | 04_vla.md | — | 미확인 |
| [변형체의 task-conditioned 탐색 — GAP-DE1/DE2](#변형체의-task-conditioned-탐색--gap-de1de2) | 04_vla.md | — | 미확인 |
| [반응형 navigation의 계획 변경 — GAP-P4](#반응형-navigation의-계획-변경--gap-p4) | 04_vla.md | — | 미확인 |
| [숨은 시연 정보·coverage 연결 — GAP-CF1/CF2](#숨은-시연-정보coverage-연결--gap-cf1cf2) | 04_vla.md | — | 미확인 |
| [단일 VLA 내부의 RL·가치 표현 공동 학습 — GAP-UNIFIED](#단일-vla-내부의-rl가치-표현-공동-학습--gap-unified) | 04_vla.md | — | 미확인 |
| [여러 후속이 지적한 한계](#여러-후속이-지적한-한계) | OPENVLA_LINEAGE.md | — | 미확인 |
| [후속 근거가 희박한 지점](#후속-근거가-희박한-지점) | OPENVLA_LINEAGE.md | — | 미확인 |

## 04_vla.md 열린 질문에서 옮긴 서술

### 물체 자세·3D 추정을 단일 VLA의 행동에 연결하는 조건 — 2026-11-17

**CURATION-HYPOTHESIS.** [Pose-VLA](https://roboticsproceedings.org/rss22/p145.html)의 pose pretraining과 [SaPaVe](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_SaPaVe_Towards_Active_Perception_and_Manipulation_in_Vision-Language_Action_Models_CVPR_2026_paper.html)의 카메라/조작 공동 학습 이후, pose token 추가나 통합 architecture만으로 새 기여를 주장하지 않는다. 여러 pose 가설의 행동 양립성, 입력 geometry 오류의 방향별 조작 영향을 두 초기 질문으로 나눴다. [3D track의 직접 선행과 질문](./perception_gaps.md#pose-reconstruction-2026) 및 [후보 index](../../02_research/00_topics/README.md)를 따른다. RL은 해당 학습에 필요할 때 선택하며, pipeline 연결·배포 시 단일 정책·같은 가중치의 공동 갱신을 구별한다. 효과/신규성은 미확립이다.

**2026-11-18 등록 연결 / CURATION-HYPOTHESIS.** [Pose-VLA](../2026/RSS/2026_RSS_Universal-Pose-Pretraining-for-Generalizable-Vision-Langua/01_overview.md)는 pose/trajectory pretraining, [GeoPredict](../2026/CVPR/2026_CVPR_GeoPredict-Leveraging-Predictive-Kinematics-and-3D-Gaussia/01_overview.md)는 훈련 시 3D geometry supervision, [ReconVLA](../2026/AAAI/2026_AAAI_ReconVLA-Reconstructive-Vision-Language-Action-Model-as-Ef/01_overview.md)는 2D target-region 재구성으로 구별한다. ReconVLA를 3D reconstruction 방법으로 분류하지 않는다. [Robo3R](../2026/RSS/2026_RSS_Robo3R-Enhancing-Robotic-Manipulation-with-Accurate-Feed-F/01_overview.md)의 robot-frame geometry와 [GAP](../2026/CVPR/2026_CVPR_Action-Geometry-Prediction-with-3D-Geometric-Prior-for-Bim/01_overview.md)의 미래 action/geometry 공동 예측을 비교하되 geometry supervision 자체를 새 기여로 주장하지 않는다. [REG-R17](../work/update/REGISTRY.md#reg-r18)의 paper-note는 abstract/project 확인이며 연구 후보의 효과·정독 상태는 승격하지 않았다.

**2026-11-18 2번 후보 N1:** [TASK-GEOMETRY](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/task_geometry_estimation/%EB%82%B4%EC%9A%A9/README.md#n1-question)는 정책에 중요한 추정 오차를 학습한다는 기존 원리를 새 기여에서 제외했다. 동일 VLA 입력의 통제된 오류 개입을 먼저 검토하며 frozen 진단·geometry adapter 학습·정책 공동 갱신을 구분한다. 실제 효과나 사용자 정독 상태는 승격하지 않았다.

**REG-R18 등록 연결 / CURATION-HYPOTHESIS:** [EDI](../2026/arXiv/2026_arXiv_Estimate-Don-t-Imitate-Reusing-Differentiable-State-Based/01_overview.md) · [Geometry Impact(ECCV2026)](../2026/ECCV/2026_ECCV_Understanding-the-Impact-of-Geometric-Foundation-Models-on/01_overview.md) · [PRISM Precision Forcing](../2026/arXiv/2026_arXiv_PRISM-Precision-Forcing-for-Generalist-Vision-Language-Act/01_overview.md)를 직접 비교로 추가했다. Action-consistency 추정·geometry 결합 분석·정밀도 supervision 이후 남는 질문을 비교하며 사용자 정독이나 효과를 승격하지 않는다.

### 같은 목표의 환경별 RL 적응을 단일 정책에 통합할 수 있는가 — 2026-11-17

**CURATION-HYPOTHESIS / R1 이력, R2 현재 선택에서 제외.** [MergeVLA](https://mergevla.github.io/)와 [PolicyWeave](https://arxiv.org/html/2609.33125v1) 이후 일반 VLA 전문가 병합, RL 후학습 이득 통합은 새 기여가 아니다. 남을 수 있는 질문은 같은 embodiment·task·action interface에서 시각/물리 환경별 RL 갱신을 합쳐 미관측 요인 조합에 일반화하는 조건이다. 표준 static merge·context 선택·공동 RL·전문가 증류보다 중요한 차이가 있는지 미확인이다. LANGRET의 지시별 행동 보존이나 폐기 VRL의 residual 재사용과 구별한다. [후보 카드·직접 선행·비용](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/NEW_FIELD_SCOUT_2026-11-17.md#merge). R2 재검색에서는 방법 기여가 더 구체적인 [접촉 관계 기반 탐색 분포](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/NEW_FIELD_SCOUT_2026-11-17.md#relation-exploration)를 다음 검토 대상으로 선택했다.

<a id="foundation-frontier-2026"></a>
### 새 직접 선행의 학습 대상과 배포 구조

**2026-11-12 / 초록 기반 CURATION-HYPOTHESIS.** [REG-R15](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/FOUNDATION_FRONTIER_SUPPLEMENT_2026-11-12.md)에서 추가한 논문을 아래처럼 구분한다. 통합 architecture, 배포 시 한 정책, 같은 가중치의 RL 갱신은 별도 속성이다.

| 논문 | 확인한 범위 | 현재 질문에 필요한 후속 대조 |
|---|---|---|
| [WCM](https://arxiv.org/abs/2607.29613), arXiv 2026 | 미래 latent와 value를 함께 학습하는 시간 정보를 가진 critic으로 VLA RL을 지원 | UNIFIED의 actor/critic 공유 가중치·gradient routing·history 접근이 실제로 같은가? 보조 world-model loss 자체를 새 기여로 제안하지 않음 |
| [RoboAlign](https://arxiv.org/abs/2603.21341), arXiv 2026 | MLLM의 action-aligned reasoning을 RL로 학습하고 diffusion action head를 학습하는 구성 | Token reasoning의 RL과 실제 action expert의 RL 갱신 대상을 구분. 지시별 robot behavior 보존과 동일 평가인지 본문 대조 필요 |
| [STARE-VLA](https://arxiv.org/abs/2512.05107), arXiv 2025 | Stage-aware preference/interaction을 활용한 점진적 후학습 | Stage supervision·privileged 정보·추가 interaction 비용과 reward shaping을 통제한 비교 필요 |
| [Real-Time EXPO-FT](https://arxiv.org/abs/2609.18207), arXiv 2026 | 느린 VLA와 빠른 action editor를 잇는 실시간 RL 구성 | 단일 정책 내부 학습과 다른 배포 구조. Latency·feedback 성능의 강한 대안으로 남김 |
| [AC2-VLA](https://ijcai.org/proceedings/2026/228), IJCAI 2026 | Action context에 따른 adaptive computation과 self-distillation | RL 없이 계산을 줄이는 대안과 동일 control clock·관측 age·wall-clock 비용을 비교 |
| [Act2Goal](https://www.roboticsproceedings.org/rss22/p015.html), RSS 2026 | World model에서 visual-goal policy를 만들고 hindsight 적응을 수행 | Visual goal을 language instruction과 혼동하지 않음. Hindsight 적응을 reward-based RL로 자동 분류하지 않음 |

이 등록 당시에는 연구 계약·순위를 바꾸지 않았다. 현행 유지·폐기는 [주제 index](../../02_research/00_topics/README.md)를 따른다. 신규성 또는 P1 학습 비교를 주장하기 전 해당 주제와 직접 겹치는 본문·공개 구현을 대조한다. 새 초록 등록만으로 기여의 중복/비중복이나 정책 효과를 확정하지 않는다.

### 단일 VLA의 RL 이득과 대안 설명 — 2026-11-08

**CURATION-HYPOTHESIS / abstract 기반 보완.** [SRPO](https://openaccess.thecvf.com/content/CVPR2026/html/Fei_SRPO_Self-Referential_Policy_Optimization_for_Vision-Language-Action_Models_CVPR_2026_paper.html)·[EvoVLA](https://link.springer.com/chapter/10.1007/978-3-032-37023-5_14)의 보상 설계와 [CoVer](https://arxiv.org/abs/2602.12281)의 추론 검증을 함께 대조한다. 같은 rollout·감독·총 계산량에서 정책 가중치 갱신의 이득이 보상 정제나 행동 후보 선택으로 설명되는지가 질문이다. [MM-ACT](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_MM-ACT_Learn_from_Multimodal_Parallel_Generation_to_Act_CVPR_2026_paper.html)와 [LDA-1B](https://roboticsproceedings.org/rss22/p210.html)의 통합 생성/표현을 통합 RL objective의 검증으로 해석하지 않는다.

[Contrast Sets](https://proceedings.mlr.press/v270/anwar25a.html)·[ICBench/IGAR](https://link.springer.com/chapter/10.1007/978-3-032-37152-2_3)를 사용하면 정상 지시 성공과 모순 지시에서의 잘못된 실행을 분리할 수 있다. 무조건 정지와 inference attention 보정도 대안이다. 평균 성공 향상이 언어 grounding 향상이라는 주장을 곧바로 지지하지는 않는다. 새 44편의 노트·분류·버전 경계는 [REG-R12](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/TOP_TIER_SUPPLEMENT_2026-11-08.md)에 연결했다. 기존 후보 판정과 사용자 정독 상태는 유지한다.

<a id="gap-hindsight-transfer"></a>

### Hindsight 목표

보조 목표의 성공과 원 지시에서의 전이 성능을 각각 측정한다. [검토 결과](../../02_research/00_topics/RESULTS.md#hindsight_transfer)

### 기존 후보와 함께 심사한 VLA + RL 질문

11월 5일에는 기존 후보를 VLA·RL 문헌과 함께 검토했다. 11월 17일에는 VRL을 종료하고 시각 피드백을 신뢰성 조사의 출발점으로 삼았다. [당시 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/INTEGRATED_GAP_REVIEW_2026-11-05.md) · [현재 연구 주제](../../02_research/00_topics/README.md)

<a id="gap-feedback-2026"></a>

**시각 피드백의 독립 방법 개발은 보류했다.** BAS-VLA는 과제에 무관한 변화에 대한 불변성과 의미가 바뀌었을 때의 반응을 이미 평가했다. 공개 RL·SFT 비교에는 데이터와 정규화 방식의 차이도 있다. 선별한 WidowX 시연에서 당근을 옮겼을 때 최신 영상의 효과는 시연에 따라 달랐다. 후속 비교에는 같은 비용으로 최신 영상을 쓰거나 기다리는 대조가 필요하다. [BAS-VLA](https://arxiv.org/html/2609.23650v1) · [시연별 결과와 재개 조건](../../02_research/00_topics/RESULTS.md#visual-feedback)

<a id="gap-crossplay-2026"></a>

**독립 팀원의 협력 일반화는 문헌 질문으로 보존했다.** 협력 정책을 비교하려면 각 로봇의 행동 능력과 정보 접근 조건을 맞춰야 한다. [당시 탐색](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_RL_NEW_GAP_SCAN_2026-11-05.md#cross-play)

<a id="gap-vla-rl-2026-11"></a>

### Residual 재사용

기본 정책이 바뀌면 같은 자료의 모방·gain·warm-start를 비교한다. [검토 결과](../../02_research/00_topics/RESULTS.md#vla_residual_update)

<a id="gap-action-codec-2026"></a>

### 행동 토큰화

복원 오차와 하위 제어기의 실행 결과를 구별한다. [검토 결과](../../02_research/00_topics/RESULTS.md#action_tokenization)

### 2026 문헌 보완: 검색·기억·언어·제어의 구분

[RICL](../2025/CoRL/2025_CoRL_RICL-Adding-In-Context-Adaptability-to-Pre-Trained-Vision/01_overview.md)의 외부 시연 적응과 [MemER](../2026/ICLR/2026_ICLR_Scaling-up-Memory-for-Robotic-Control-via-Experience-Retri/01_overview.md)의 episode 기억을 구분한다. [LIBERO-X](../2026/RSS/2026_RSS_LIBERO-X-Robustness-Litmus-for-Vision-Language-Action-Mode/01_overview.md)는 복합 shift 평가, [Residual Semantic Steering](../2026/ACL/2026_ACL_Stable-Language-Guidance-for-VisionLanguageAction-Models/01_overview.md)는 같은 의미의 언어 표현 민감성, [Legato](../2026/RSS/2026_RSS_Learning-Native-Continuation-for-Action-Chunking-Flow-Poli/01_overview.md)는 action chunk의 제어 연속성을 비교할 NEXT 기준이다. [LILAC](../2026/RA-L/2026_RA-L_LILAC-Language-Conditioned-Object-Centric-Optical-Flow-for/01_overview.md)은 개방루프 motion representation을 찾을 때 쓰는 REFERENCE다. 이 연결은 abstract/project 기반 curation이며 새 정독 결과가 아니다.

같은 target support·지시·control budget을 유지한 시연 bank 개입에서도 차이가 남는지 묻되, [Dejavu](../2026/CVPR/2026_CVPR_Dejavu-Towards-Experience-Feedback-Learning-for-Embodied-I/01_overview.md)의 경험 bank + 학습된 residual을 신규 조합으로 재주장하지 않는다. 검색 결과·지시 표현·action queue가 각각 달라지는 효과를 분리해야 한다.

<a id="gap-retrieval-library-2026"></a>

### 시연 검색

검색 자료의 동일성, 시연 성공, 평가 독립성을 따로 확인한다. [검토 결과](../../02_research/00_topics/RESULTS.md#context_retrieval)

<a id="gap-object-set-2026"></a>

### 물체 집합 선택

수량 오류의 참조, 진행 추적, 실행 능력을 구별한다. [검토 결과](../../02_research/00_topics/RESULTS.md#object_set)

<a id="gap-instruction-revision-2026"></a>

### 지시 실행 가능성과 관측에 따른 행동 선택

ReSteer는 상태별 지시 전환의 실행 가능성, Causeway는 변경한 과제의 상태 접근 가능성을 다룬다. 이들은 현재 원장에 등록한 비교 대상이며, 이번 서랍 진단에서 최신 직접 선행 대비 차별성을 새로 확정한 것은 아니다. [ReSteer](../2026/RSS/2026_RSS_ReSteer-Quantifying-and-Refining-the-Steerability-of-Multi/01_overview.md) · [Causeway](../2026/arXiv/2026_arXiv_Causeway-Restoring-Task-Accessibility-for-Instruction-Swit/01_overview.md)

서랍 진단은 관측이 행동을 바꾸며 실패 전체가 물리적 수납 불가능 때문은 아니라는 사례를 남겼다. 다만 기본 완료 능력과 개별 성공 보존이 모든 조건에서 확보되지 않았고, 독립적인 논문 기여의 근거가 부족해 **현재 설계의 추가 투자를 중단했다.** 수치와 경로별 예외는 [최종 결과](../../02_research/00_topics/t01/01_contents/README.md)에 모았다.

| 다른 연구에도 적용할 구분 | 주장을 위해 필요한 비교 |
|---|---|
| 첫 명령의 변화와 과제 성과 | 첫 접촉·최종 수납·지지·해제를 각각 측정한다. |
| 선택한 행동과 물리적 실행 가능성 | 같은 명령을 대응하는 물리 상태에서 재생하되, 성공 사례와 실패의 해석 범위를 구분한다. |
| 관측 이력과 정책 내부 기억 | 이전 행동으로 달라진 자세·이후 영상과 기억 자체를 분리한다. |
| 영상 내용 변경과 관측 비용 절감 | 실제 센서·추론·동작 예산을 측정한다. |

같은 합계 성능은 개별 성공의 보존을 보장하지 않으며, 같은 명령의 반복 재현은 독립 정책·과제로의 일반화 증거가 아니다. 이 구분을 충족하는 새 질문과 강한 단순 대조가 있어야 재검토한다. [판정과 재개 조건](../../02_research/00_topics/RESULTS.md#drawer-diagnostic)

<a id="gap-selective-observation-2026"></a>

### C1 재탐색 — 추가 관측을 언제 생략할 수 있는가?

- **2026-10-28 C1-E1 DONE; 평가·실증 질문 유지·구체화.** [지정 3편과 기존 C1 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/C1_OBSERVATION_COST_REVIEW_2026-10-28.md), [source ledger](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/sources/c1_observation_cost_review_2026-10-28.json). 효과·독립 논문 가치·신규성은 미확인이다. [과거 C1](../../02_research/00_topics/RESULTS.md#c1)의 competence 미확인은 관측 전략의 부정 결과가 아니며 rollout·학습 HOLD는 유지한다.
- **질문과 활용 — 연구자 해석:** 같은 frozen VLA와 전체 물리 시간 예산에서 **look 이전 정보만 사용하는 단순 규칙**으로 성공률을 허용 범위 안에서 유지하면서 관측 동작·시간을 줄일 수 있는가? 초기 시야·시작 자세에 따라 immediate/always-look 중 하나가 충분한 범위도 답이다. RL·새 selector나 사전 양/음 교차는 탐색 요건이 아니다.
- **선행의 경계:** ActiveAlign의 adaptation과 EyeRobot의 co-training을 frozen 정책의 관측 선택 이득으로 옮기지 않는다. EyeRobot의 가상 fixation과 물리 카메라 이동도 구분한다. RESCUE가 제공하는 개입 비용 평가에 look branch만 붙여 새 방법으로 주장하지 않는다. 정확한 비교·시간 단위는 [근거 표](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/C1_OBSERVATION_COST_REVIEW_2026-10-28.md#1-실제-비교된-관측정렬비용)를 따른다.
- **작은 비교:** 같은 checkpoint의 immediate / always physical look / 초기 visibility·confidence gate. Gate tuning과 평가 scene을 분리하고 전체 시간·실패·timeout을 센다. Adapted/unadapted는 각 정책 안에서 비교한다. Wait/pose-matched 대조는 시간·정보·자세의 원인을 구분할 때 추가하며 전체 효과를 보는 탐색의 사전 완료 요건으로 만들지 않는다.
- **후속 주장 기준:** 장면 단위 paired 결과·전체 budget·실패를 포함한 비용과 불확실성이 필요하다. 성공 보존의 허용치는 후속 확인 전에 정하고 비유의성만으로 동등성을 주장하지 않는다. 단순 규칙으로 충분하면 RL 도입을 중단한다. 현재는 비교 초안이며 native packet·효과 결과가 아니다.
- **현재 배치 — 대안 후보 유지:** [GAP-SELECT-E1](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_EXPLORATION_SELECTION_2026-10-28.md)에서 [HANDOFF](./mobility_gaps.md#gap-handoff-2026)를 첫 우선 후보로 선정했다. C1의 효과 반증이나 가치 없음 판정이 아니다. 실제 skip 가치·단순 규칙의 충분성은 **실험 필요·미확인**이며 같은 source 감사를 반복하지 않는다. Endpoint-policy 호환성만 보여 주면 HANDOFF에 통합하고 중복 기여로 세지 않는다. 활성 행동은 [TODO](../../02_research/TODO.md)를 따른다.

<a id="gap-termination-2026"></a>

### GAP-TERM — 자율 종료 조건에 따른 정책 선택

**2026-10-28 GAP-TERM-E1 DONE; 평가·실증 질문 유지·구체화.** [비교 결과](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_TERMINATION_COMPARISON_2026-10-28.md), [source ledger](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/sources/vla_termination_comparison_2026-10-28.json). 기존 감사를 재사용하고 3편의 지정 구간을 재확인했다. 실제 정책 선택 변화·안정성·신규성·독립 논문 가치는 미확인이다.

- **질문과 활용 — 연구자 해석:** 최초 목표 달성으로 고른 VLA가 공통의 간단한 종료 규칙에서도 좋은 선택인가? 선택이 안정적인 범위 또는 달라질 때의 배포 손실을 조사한다. 순위 역전·새 종료기·사전 원인 기제·baseline 실패를 탐색 입장 조건으로 두지 않는다.
- **비교 축:** First-hit는 채점 기준, fixed-horizon continuation은 실행 방식이다. 같은 완전한 기록으로 최초 달성·끝 상태를 모두 채점할 수 있다. 신호 정확도와 실제 stop-controller 전환 뒤의 결과는 별도다. [실행/채점 표와 확인된 항목](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_TERMINATION_COMPARISON_2026-10-28.md#1-먼저-실행-방식과-채점-기준을-분리한다)을 따른다.
- **직접 선행의 경계:** Echo의 신호 평가, SEES Appendix B의 oracle-controlled 감사, SparkVLA의 subtask Stop을 같은 자율 종료 결과로 합치지 않는다. Echo 논문과 고정 code revision의 continuation 차이도 보존한다. P12의 fixed-horizon·achievement/terminal 구별은 기존 선행이며 **본문 범위 미확인**이다. P12 status는 2026-10-27 확인 당시 under review로만 기록하고 이번에는 재접근하지 않았다.
- **최소 비교:** 두 frozen action policy × fixed deadline/공통 detector/서로 다른 관측 query의 연속 확인. **Native stop은 실제 존재할 때 추가하며 필수가 아니다.** 같은 task goal·종료 controller·관측 구간·전체 물리 예산을 사용하고 정책 선택/threshold 조정과 held-out 평가 scene을 분리한다. 현재는 prose 초안이며 실행 packet이 아니다.
- **주장 기준:** 정지 후 물리 trace 없이 continuation을 잘라 자율 완료율을 만들지 않는다. 유지/release 요구 추가는 별도 deployment 계약이다. 같은 입력/action을 유지하지 못하면 종료기만의 효과로 귀속하지 않는다. 안정성은 실용 허용치와 불확실성으로 판단하며 비유의성만으로 동등성을 주장하지 않는다.
- **과거 판정과 재사용:** [GAP-TERM1](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_TERMINATION_CONTRACT_REVIEW_2026-10-27.md)의 당시 독립 후보 NO-GO·진단 HOLD와 [GAP-TERM-R1](../../02_research/TODO.md)의 확증/실행 경로는 보존한다. `On`/`Open`·gripper/controller 경계는 이전 계약을 재사용하되 특정 실패가 입증된 task pair로 승격하지 않는다. C4/C5/C6·E2·AUTH·DATA-TRANSFER의 기존 결과도 유지한다.
- **현재 배치 — 질문 보존·공통 평가 원칙 활용:** [GAP-SELECT-E1](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_EXPLORATION_SELECTION_2026-10-28.md)에서 HANDOFF를 먼저 탐색하기로 했다. TERM의 goal/종료/controller 구별을 사용하되 별도 종료 후 실험까지 HANDOFF의 첫 pilot에 넣지 않는다. 실제 선택 변화·안정성은 자료·실험 필요 미확인으로 남기고 같은 source 감사를 반복하지 않는다. 독립 평가 질문과 기존 실행 gate는 보존한다.


**2026-10-27 AUTH 판정 보존:** [GAP-AUTH](./safety_gaps.md#gap-authorization-2026)는 VLA 목표 오선택과 보호 제외의 결합 오류 진단이다. [AUTH4 baseline 심사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_CONTACT_AUTHORIZATION_BASELINE_REVIEW_2026-10-27.md)에서 공식 YOLOE-11m/ByteTrack 후보와 초기 지시 grounding+identity 고정의 강한 단순 대안을 특정했다. Target identity는 고정하면서 모든 geometry를 갱신해야 공정하다. 그 이후 고유 이득 미확보로 **현재 두 과제의 방법 채택 NO-GO·진단 HOLD**다. AUTH3의 API/state conditioning 구분과 미검증 attention proxy 경계는 보존한다. 새 자연 사례·단순 대안 이후 예측 전 반복하지 않는다. 다른 공백의 GAP-S2 결과는 종료 평가 질문에 반영했다. Native/효과 미검증·기존 후보 보류 유지.

**2026-10-24 GAP-S1 선택 판단:** [중간 종합](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_GAP_SELECTION_REVIEW_2026-10-24.md)에서 DATA-TRANSFER·LATENT·WM을 VLA와 직접 연결해 비교했으나 현재 채택 후보는 없다. 정책에 따른 데이터 가치, action supervision, 후보 선택의 모델 오차는 이미 알려진 현상이다. 어느 조건에서 target 재선택·representation 적응·탐색 제한이 필요한지에 대한 경쟁 예측과 작은 비교가 함께 마련되면 재심사한다. 완성된 공개 데이터나 긍정 효과를 pilot 전에 요구하지 않으며, native 실행·외부 피드백은 여전히 미검증이다. 각 질문과 기존 16개 후보의 판정은 유지한다.

| 질문 | 구별할 예측 | 최소 대조·중단 조건 | 근거/판정 |
|---|---|---|---|
| E2 시간/feedback | 같은 reference 물리 시간·sensor age·controller·compute에서 기존 방법과 구별되는 조건부 예측이 있는가? | RTR controller mode·AAC 실행 길이·A2C2 delay/horizon 분리를 반영한다. 일관된 task/model/normalizer/evaluator packet 없는 현재 E2-R1은 WAITING_EVIDENCE다. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-22_e2_buildup/CLAIM_CONTRACT.md) |
| D1 관측 보정 | 같은 task에서 보정이 필요한 오류와 보정하면 손해인 실제 변화가 가용 cue로 구별되는가? | Task별 reference·causal 재보정·restoration/residual을 대조한다. 지정 pi05_libero는 state-value 경로가 없어 제외했고 OFT Goal utility는 미검증이다. 방법 NO-GO/진단 HOLD. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-21_d1_buildup/NONEXPERIMENTAL_REVIEW.md) |
| D3 목표 변경 | 실제 비가역 사건 전후에 가능한 새 목표와 불가능한 새 목표를 동일 실행 능력에서 구분하는가? | Raw/annotation filename 연결은 RGB/event 정렬·continuation competence가 아니다. R1 gate NOT_MET를 유지하며 predicate baseline 이후의 현상만 남긴다. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-22_d3_buildup/R1_REVIEW.md) |
| E1 로봇 간 보존 | 정상 pose/time 정렬 이후 effect 정보의 추가 가치가 있는가? | 공통 task ID 59개는 matched independent episode가 아니다. 두 로봇의 source episode join·scene/command/time·native 평가가 먼저 필요하다. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-22_e1_buildup/R1_REVIEW.md) |
| Long-horizon/navigation | Memory·skill library·world model이 같은 history·latency·controller 예산에서 서로 다른 failure를 줄이는가? | Streaming context, collision/social cost와 manipulation contact outcome을 구분한다. Proprietary/open model의 data·sensor·compute 차이를 남긴다. | 기존 track 비교의 연구자 질문; native 효과 미검증 |

<a id="gap-data-2026"></a>
### GAP-DATA — 언어·행동 supervision을 언제 어떻게 보완할 것인가

- 갱신: **2026-10-23**. 상태: **직접 충돌이 강한 보류 질문 / CURATION-HYPOTHESIS**. 현재 새 프로젝트로 채택하지 않는다.
- 남겨 둘 좁은 질문: **새 rollout을 대량 수집하기 전에, 기존 데이터의 재주석·유효한 대안 행동 생성·새 물리 시연 중 어느 보완에 예산을 써야 할지 예측할 수 있는가?**
- 목표 outcome은 단순 grounding 점수가 아니라 비용을 포함한 보완 선택의 이득이다. 언어 다양성·scene-conditioned action support·물리적으로 유효한 대안의 유무를 분리해야 한다.

**이미 답한 부분.** [LangGap §III–V](https://arxiv.org/html/2603.00592v1)는 언어 의존성의 평가와 데이터 보완을, [CAST §III–IV](https://arxiv.org/html/2508.13446v1)는 navigation의 atomic policy를 이용한 반사실 instruction/action label 생성을 다룬다. [CounterAlign §3.1–3.3](https://arxiv.org/html/2608.21740v1)은 joint relabeling의 불확실성과 critic용 instruction relabeling을 구별한다. [CIG의 NeurIPS 2026 공식 abstract](https://neurips.cc/virtual/2026/poster/152584)도 instruction grounding 학습을 직접 다룬다. “언어를 더 잘 사용하게 한다”는 표현만으로 차별화되지 않는다.

특히 [ECT §5.3·Appendix K](https://arxiv.org/html/2609.39971v1)는 기존 CALVIN counterpart 활용, 새로 구성한 유효 행동, 고정 시연 예산의 실제 로봇 비교를 이미 보고한다. **“없는 행동 대안을 수집하고, 있는 대안은 재사용한다”는 초기 구상과 강하게 충돌한다.** 동일 논문의 paired loss도 여러 요인을 함께 바꾸며 일반 contact/mobile/navigation까지 입증하지는 않지만, 그 한계를 다른 환경에 옮기는 것만으로 신규성이 생기지 않는다. ECT는 2026-09-30 preprint이며 채택 논문으로 표시하지 않는다.

[DataMIL](https://proceedings.iclr.cc/paper_files/paper/2026/hash/033d9e8dbbbc0ad90e59222cf1db0fc2-Abstract-Conference.html)은 policy-aware data selection, [RSS 2024 compositional collection](https://roboticsproceedings.org/rss20/p013.html)은 데이터 수집 설계, [RADAR](https://radar-analysis.github.io/)는 training-data-aware 실패 분석의 직접 선행이다. 따라서 남을 수 있는 것은 이들을 넘어 **보완 전에 측정한 정보가 보완 종류의 상대 이득을 예측하는가**라는 조건부 질문이다. 이번 조사만으로 그 공백의 존재를 확정하지 않았다.

**비교가 필요하다면:** 같은 robot·기본 policy·원 데이터에서 factual reannotation, counterfactual instruction supervision, action-valid synthetic alternatives, 새 실제 demonstration을 분리한다. 틀린 action에 기존 next-state를 붙이지 않는다. 동일 episode 수뿐 아니라 사람 annotation 시간·로봇 점유 시간·생성 모델 비용·추가 training compute를 기록한다. 이미 사용한 scene/instruction 조합과 분리한 평가에서, 단순 coverage rule·DataMIL류 선택·ECT류 활용보다 보완 선택이 나아지는지를 봐야 한다. 이 설계와 예산은 아직 실행 계약이 아니다.

**기각 조건:** 기존 논문의 규칙만으로 어떤 보완이 이길지 설명되거나, 새로운 예측 없이 네 데이터 recipe를 비교하는 benchmark만 남으면 독립 연구로 채택하지 않는다. 미확인 직접 선행인 CIG full text, 최신 CAST version, 관련 active data collection·annotation allocation 연구가 해소되기 전에는 신규성 주장을 하지 않는다.

이 질문은 C2의 실행 경로 제약이나 E1의 로봇 간 action/effect 정렬을 자동 재개하지 않는다. 우선 단일 robot의 scene–instruction–action 관계에 한정한다. [GAP-CONTACT](./manipulation_gaps.md#gap-contact-2026)는 GAP-R2 직접 비교 후 진단 후보 HOLD로 축소했다. 후속 심사와 현재 인계는 [TODO](../../02_research/TODO.md)를 따른다. [전체 검색·제외 기록](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_GAP_SCOUT_2026-10-23.md).

### 넓은 주제로 다시 제안하지 않을 범위 — 2026-10-23

| 넓은 구상 | 직접 선행과 이번 판단 |
|---|---|
| VLA가 언어를 무시하는 현상을 처음 진단 | LangGap·CIG·[CofactVLA](https://neurips.cc/virtual/2026/poster/153110)·[Not All Features](https://neurips.cc/virtual/2026/poster/148883)·ECT가 서로 다른 원인과 개입을 다룬다. 모델별 설명의 차이부터 확인한다. |
| Atomic skill을 연결하고 handoff state를 보완 | [RoboCombine 공식 abstract](https://neurips.cc/virtual/2026/poster/139255)가 시작 상태 support를 직접 다룬다. [MoTo](https://proceedings.mlr.press/v305/wu25c.html)의 interaction-aware docking과 기존 D2도 함께 비교해야 한다. |
| 텍스트 reasoning을 action의 완전한 설명으로 사용 | [Say the Same, Act Differently](https://neurips.cc/virtual/2026/poster/154708)가 직접 반례를 다룬다. Abstract 확인이며 세부 mechanism·범위는 본문 대조 전이다. |
| 실패 데이터로 학습·VLM 능력 보존 | [AFIL](https://neurips.cc/virtual/2026/poster/155737)·[representation-centric pretraining](https://neurips.cc/virtual/2026/poster/155956), registry의 VLM2VLA/LAP가 직접 비교 대상이다. |

NeurIPS 2026 링크는 공식 program/poster에 공개된 abstract를 확인한 것이다. 출판 proceedings·코드 재현까지 확인한 것으로 올리지 않는다. 모든 방향이 해결됐다는 뜻이 아니라 위 **넓은 주장 자체를 신규 기여로 쓰지 않는다**는 판단이다.

### VLA 공백 후보의 추가 대조 — 2026-10-23 GAP-V2

[통합 조사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/INTEGRATED_GAP_REVIEW_2026-10-23.md)는 2024–2026 기반과 최근 직접 선행 30건을 확인/재확인했다. 아래 세 질문과 [접촉 정보의 필요 조건](./manipulation_gaps.md#gap-contact-2026)을 VLA의 네 축으로 비교한다. 모두 `CURATION-HYPOTHESIS`다. 논문의 존재로 분야를 닫지 않되, 이미 답한 질문을 신규 기여로 반복하지 않는다. 기존 GAP-DATA·C1–C6·D1–D3·E1/E2의 판정은 그대로다.

<a id="gap-latent-2026"></a>
### GAP-LATENT — 영상에서 배운 행동 표현의 이득은 어떤 물리 조건까지 전달되는가?

- **상태:** **GAP-L2 검토 완료 — 일반 supervision/alignment/proxy 주장은 NO-GO, 물리 조건 진단은 REVISE / HOLD.** [직접 비교·비교 계약](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/LATENT_ACTION_REVIEW_2026-10-23.md)과 [source/code ledger](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/sources/latent_action_review_2026-10-23.json)에 6편 지정 본문/부록, registry 기반 2편, GitHub 4개 revision·HF 4개 목록의 확인 범위를 남겼다. 학습 착수나 신규성 입증이 아니다.
- **기반/알려진 답:** [HRP, RSS 2024](https://www.roboticsproceedings.org/rss20/p068.html)는 human-video affordance를, [LAPA, ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/45d74e190008c7bff2845ffc8e3facd3-Abstract-Conference.html)와 [UniVLA, RSS 2025](https://www.roboticsproceedings.org/rss21/p014.html)는 영상 기반 행동 표현을 로봇 학습에 연결한다. [ViPRA, ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/707e34efcabd2b9375f7a64019600aa8-Abstract-Conference.html)는 미래 영상/latent action과 robot-specific decoder를 함께 다룬다. 따라서 “사람 영상으로 VLA 사전학습”은 공백이 아니다.
- **강한 직접 충돌:** [LAOM, ICML 2025](https://proceedings.mlr.press/v267/nikulin25a.html)는 distractor와 supervision을, [VILA, CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Jeong_Learning_to_Act_Robustly_with_View-Invariant_Latent_Actions_CVPR_2026_paper.html)는 action label 기반 view alignment를 다룬다. [VLM task-centric latent actions](https://arxiv.org/abs/2601.22714)는 distractor 제거를, [What Matters for Latent Actions](https://arxiv.org/abs/2608.19613)는 design·proxy metric 비교를 이미 제시한다. 뒤 두 편은 이번 확인 범위에서 preprint다. “nuisance 제거”, “좋은 latent metric 만들기” 자체도 신규 주장으로 쓰지 않는다.
- **추가 직접 충돌:** [Action-Similarity Transfer v1, 2026-09 preprint](https://arxiv.org/html/2609.19846v1)는 같은 labels의 regression/similarity, decoder label budget, π₀/작은 정책을 비교한다. 새 UR5에서 기록 latent의 decoded replay와 frozen policy의 closed-loop 실패도 분리했다. 따라서 “label을 초기에 쓴다”, “decoder가 좋아도 policy는 실패한다”는 발견만으로 새 주제가 되지 않는다. 보조 loss만 labels를 줄인 설정과 전체 pipeline 절감을 구분한다.
- **본문·code로 보정한 해석:** LAOM의 decoder는 예측 latent를 사용하고 `obs_emb` 인자를 실제로 읽지 않는다. VILA의 view alignment는 action supervision을 사용한다. ViPRA FM adaptation은 backbone도 학습하며 공개 기본 continuous sampler는 explicit latent token 생성 없이 action을 출력한다. What Matters의 LIBERO-Plus 영상은 Stage I/II에 포함되므로 Stage-III zero-shot을 전체 미노출로 쓰지 않는다. VILA의 세부 비교는 arXiv v1 기준이며 CVF 최종 supplement의 추가 VLA baseline은 검색 색인까지만 확인했다. [근거·버전 경계](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/LATENT_ACTION_REVIEW_2026-10-23.md)
- **남겨 둘 질문 — 연구자 해석:** 관측 가능한 물리 응답 변화에서 같은 target labels를 **decoder에만 사용할지 representation까지 조정할지** 사전에 예측할 수 있는가? Controller/normalizer 보정만 필요한 변화와 제어 정보가 표현에서 사라진 경우를 구별해야 한다. 단순 friction 축 추가나 사후 실패 설명으로는 부족하다. 현재 그 예측이 갈리는 구체적인 사례는 미확보다.
- **최소 대조:** 같은 robot/task/video pool·policy 입력·latent width·head와 label ID 합집합으로 frozen representation+decoder 대 representation supervision+decoder를 비교한다. Direct BC, supervised IDM, pretrained visual encoder, 단순 normalization/controller 보정과 공통 history/proprio baseline을 포함한다. Teacher latent probe·predicted command·closed-loop success를 구분하고 총 compute·target interaction 비용 및 source 성능 보존을 함께 보고한다. [계약 초안](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/LATENT_ACTION_REVIEW_2026-10-23.md#6-남길-수-있는-질문과-반증-계약-초안)
- **기각/축소:** 단순 보정·추가 데이터·head 용량·compute가 차이를 설명하거나, teacher probe에서만 이득이 있거나, 이미 알려진 decoder bottleneck을 반복하면 독립 방법 주장을 중단한다. 픽셀로 식별 불가능한 문제를 다시 보이는 것으로 충분하지 않다. E1의 정상 정렬 이후 effect 정보 질문으로 수렴하면 기존 gate로 합친다.
- **재개 조건/자원:** 실제 task·관측 가능한 물리 개입·split·checkpoint/정규화 연결과 선행과 갈리는 예측이 필요하다. 공개 weight 목록은 확인했지만 payload/호환성/runtime은 미검증이며 GPU만으로 해소되지 않는다. 문헌·정적 감사는 완료했고 같은 확인을 반복하지 않는다. Native inference/학습은 로컬 Docker에서만 수행한다.

<a id="gap-memory-2026"></a>
### GAP-MEMORY — 필요한 기억과 실행 능력 부족을 분리한 평가가 남는가?

- **상태:** 직접 충돌이 강한 보류. 독립 memory module 또는 새 일반 memory benchmark 제안으로 채택하지 않는다.
- **알려진 답:** [MemoryVLA, ICLR 2026](https://openreview.net/pdf?id=54U3XHf7qq)는 memory-conditioned action을, [RoboMME, ICML 2026](https://proceedings.mlr.press/v306/dai26c.html)는 memory 유형과 integration 방식의 체계적 비교를 다룬다. 최신 [MIKASA-Robo-VLA](https://arxiv.org/html/2610.00604v1)의 §5.3–5.4는 긴 task의 결과에 open-loop chunking과 memory-type 구성이 함께 영향을 준다고 명시한다. VLA 확장 preprint를 앞선 ICLR RL benchmark와 혼동하지 않는다.
- **더 강한 충돌:** [Beyond Success Rate §3.2·Appendix K](https://arxiv.org/html/2610.23372v1)는 기억 내용에 대한 개입, reader 도달 확인, decision/execution 분리를 직접 다룬다. 따라서 “기억을 지우거나 바꾸어 진짜 쓰는지 평가”도 현재 신규 기여로 채택하지 않는다. 이 preprint의 실험을 우리가 재현한 것은 아니다.
- **남겨 둘 질문 — 연구자 해석:** 동일 hidden cue와 task에서 retention interval·memory type·실행 chunk를 독립적으로 바꿨을 때, 어떤 memory 설계의 이득이 남는가? Oracle cue를 줘도 실패하는 task를 memory 실패로 세지 않는 검증이 필요하다. 현재는 선행 protocol을 적용하는 평가 연구 후보이며 독립 contribution은 미확보다.
- **최소 대조/반증:** reactive control, oracle-memory control, cue/history leakage 검사와 동일 sensor age·latency·controller를 둔다. Decision correctness와 closed-loop success를 따로 측정하고, chunk 길이를 줄인 단순 baseline으로 차이가 사라지면 memory 방법 주장을 기각한다. Intervention의 OOD artifact와 실제 사실 변경 효과도 분리해야 한다. 기존 protocol의 그대로인 재구현만 남으면 재현 과제로 축소한다.
- **자원/기존 후보 관계:** 시뮬레이터·checkpoint·타임스탬프·GPU가 필요하며, 현재는 source/interface 비교까지 가능하다. Chunk 최적화로 바뀌면 기존 E2, history 선택으로 바뀌면 C1의 판정을 우회하지 않는다. RP-3의 persistent-memory 계획도 자동 재개하지 않는다.

<a id="gap-retention-2026"></a>

**2026-10-25 연결:** [GAP-N1](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/PROXY_OBSERVATION_CONTRACT_REVIEW_2026-10-25.md)은 selector와 target의 입력 정보 차이를 데이터 선택 전이의 통제 변수로 사용한다. [N2 source 심사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/PROXY_OBSERVATION_QUALIFICATION_REVIEW_2026-10-25.md)에서 FrameSamp의 과거 index·mask 전달과 perceptual subgoal 제거를 조건부 확인했다. [N3 수정 packet](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/PROXY_OBSERVATION_REPAIR_REVIEW_2026-10-25.md)의 source/합성 계약 17/17 PASS는 실제 feature/model 연결이나 관측 equality의 증거가 아니다. N3-A 완료·전체 N3 PARTIAL, native qualification은 현재 로컬 Docker 자원 대기다. Memory 방법을 재개하지 않으며 단순 기억 유무 성능 차이는 subset 전이 가설의 근거가 아니다. [DATA-TRANSFER](./learning_gaps.md#gap-data-transfer-2026)가 질문을 소유하고 연구 채택·수집·학습 HOLD를 유지한다.

### GAP-RETENTION — 올바른 replay로도 남는 지속학습 문제가 있는가?

- **상태:** 방법 주제로는 보류. 알려진 recipe의 적용 경계 확인에 한정한다.
- **본문 대조로 수정한 판단:** [ICML 2026의 forgetting 저항성 연구](https://proceedings.mlr.press/v306/liu26bu.html)는 pretraining과 단순 replay의 효과를 보고한다. [실제 로봇 continual-learning 연구 §5–6](https://arxiv.org/html/2605.26820v1) 역시 replay 빈도와 action normalization을 맞추면 큰 망각을 상당 부분 완화한다. **두 제목을 보고 “시뮬레이션에서는 보존되지만 현실에서는 실패한다”는 대립을 만들면 안 된다.** 후자의 current-task update 수 고정은 replay 추가에 따른 총 연산 증가를 동반한다.
- **이미 연구된 세부 원인:** [PHASER §2·Appendix J](https://arxiv.org/html/2606.03598v1)는 짧은 행동 phase의 replay 부족과 task 간 간섭을 직접 다룬다. Phase-aware sampling을 새 아이디어로 내세우지 않는다. [Actions as Language, ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7a0f8055c838df8e62329a76c7c6403d-Abstract-Conference.html)의 VLM 의미/VQA 보존은 과거 robot skill 보존과 별도 outcome이다.
- **남겨 둘 질문 — 연구자 해석:** 고정 **전체** memory bytes·학습 시간 아래 task stream과 phase 구성이 달라져도 올바르게 설정한 replay recipe가 유지되는가? 예산을 더 쓰기 전에 기존 recipe로 충분한 stream과 그렇지 않은 stream을 구별할 수 있는가? PHASER의 interference 분석과 같은 질문인지 먼저 확인해야 하며 현재 신규성은 미확보다.
- **최소 대조:** 동일 normalization, uniform/phase-aware replay, 같은 총 compute와 같은 new-task updates라는 두 예산 조건을 구분한다. Buffer 단위도 episode·transition·byte를 구별한다. Task별 획득 성능, retained success, forward/backward transfer를 함께 보고, 애초에 못 배운 task의 낮은 forgetting을 보존 성공으로 세지 않는다. Policy/seed/task-order 전체를 독립 표본처럼 부풀리지 않는다.
- **기각/자원:** 충분한 ER·normalizer 수정으로 현상이 없어지거나 선행의 task/phase scaling 분석과 차이가 없으면 새 방법 연구를 종료한다. 여러 순서의 반복 학습이 필요해 네 VLA 질문 중 검증 비용이 크다. GPU가 있어도 즉시 재개하지 않는다. E1의 cross-robot 보존이나 초기 RL transfer의 RETIRED 판정을 바꾸지 않는다.

<a id="gap-instruction-retention-2026"></a>

### RL 후학습에서 지시별 행동 구분 능력의 보존 조건 — GAP-LANGRET

**11/12 초기 탐색 / CURATION-HYPOTHESIS.** [석사 연구용 공백 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_MASTERS_GAP_SCOUT_2026-11-12.md#instruction-retention)에서 다음 비실험 질문으로 선택했다. **동일 scene의 유효 목표 A/B를 수행하던 VLA를 A 중심으로 적응시킬 때, B의 보존은 학습 분포 KL·일반 replay로 설명되는가, 아니면 관측–목표 조합의 학습 범위를 별도로 봐야 하는가?** 단일 정책 내부 후학습을 대상으로 하고 물체 선택·놓기 성공을 측정한다.

[RL’s Razor, ICLR 2026](../2026/ICLR/2026_ICLR_RL-s-Razor-Why-Online-Reinforcement-Learning-Forgets-Less/01_overview.md)는 RL의 보존 이점, [RL4VLA, NeurIPS 2025](https://proceedings.nips.cc/paper_files/paper/2025/hash/8c0fabe372177d2aded596be2d3b4544-Abstract-Conference.html)는 semantic generalization을 이미 보고한다. [DeLock](../2026/arXiv/2026_arXiv_Breaking-Lock-In-Preserving-Steerability-under-Low-Data-VL/01_overview.md)·[LIBERO-CF/CAG](../2026/CoRL/2026_CoRL_When-Vision-Overrides-Language-Evaluating-and-Mitigating-C/01_overview.md)도 후학습 lock-in과 다른 지시 수행을 직접 다룬다. 따라서 RL의 망각·언어 무시를 전제하지 않으며, 단순 대비쌍·KL/replay·추론 guidance를 신방법으로 주장하지 않는다.

새 과제 성공과 총비용을 맞춘 보존 비교, 적응 전 두 목표의 실제 능력, 잘못된 목표 선택과 motor failure의 분리가 필요하다. 초기 chunk가 같아도 최종 목표는 다를 수 있어 action distance만으로 실패를 판단하지 않는다. 강한 대안 이후에도 중요한 조건이 남는지는 미확인이다. 기존 GAP-RETENTION의 일반 방법 보류는 유지한다.

**11/12 [LANGRET-N1/N2 완료](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/unified_vla_rl/%EB%82%B4%EC%9A%A9/README.md#langret-n2): 독립 방법 주제 분리를 보류하고 UNIFIED의 후속 보존 분석으로 통합했다.** RL’s Razor·TEMPO 등 직접 선행을 대조한 뒤 SimpleVLA-RL 최종본 G.2와 코드의 **병렬 이산 토큰** 경로를 선택했다. 공식 OFT의 L1·π₀.₅ flow·기존 U1 AR과 구별하며 token KL을 실행 명령/궤적 KL로 부르지 않는다. OBJ-01의 지시별 reward/종료·초기 능력·A 적응/B 보존·학습률/KL/behavior replay·분할·비용을 명세했다. [TEMPO-RL](../2026/arXiv/2026_arXiv_TEMPO-Semantic-Action-Decoupled-RL-Post-Training-for-Visio/01_overview.md)의 모듈별 RL 갱신도 직접 선행으로 등록했다. Native 준비/검증 상태는 [전용 재현 문서](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/unified_vla_rl/%EC%9E%AC%ED%98%84%20%EB%B0%A9%EB%B2%95/README.md#langret-p0-preparation)를 따른다. Routing과 보존의 추정 대상은 구별하며 기존 U1 계약은 유지한다.

함께 본 [제어 간격 적응](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_MASTERS_GAP_SCOUT_2026-11-12.md#control-interval)은 [CAT](../2026/ECCV/2026_ECCV_Trajectory-Level-Continuous-Action-Representation-for-Robo/01_overview.md)의 실제 시간 표현, RTC/RTR, [PTS](../2026/arXiv/2026_arXiv_Same-Path-Less-Time-Training-Free-Fast-Execution-of-Vision/01_overview.md)의 학습 없는 실행 대안을 먼저 비교할 예비 질문이다. [실제 결과 기반 기억](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_MASTERS_GAP_SCOUT_2026-11-12.md#outcome-memory)은 [ActMem-VLA](../2026/arXiv/2026_arXiv_ActMem-VLA-Action-History-Memory-with-Dual-Expert-Denoisin/01_overview.md)의 행동 이력과 [memory-clock](../2026/arXiv/2026_arXiv_Is-Your-Robot-s-Memory-Just-a-Clock-Temporal-Shortcuts-in/01_overview.md)의 temporal-shortcut 진단·event index를 반영해 기존 SET/FEEDBACK 보완으로 남긴다. 이 등록은 새 실험이나 과거 gate 해제가 아니다.

### World-model 후보 선택과의 연결

[GAP-WM1 직접 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/WORLD_MODEL_SELECTION_REVIEW_2026-10-23.md)에서 Cosmos Policy의 계획·VeriVLA의 adaptive verifier를 확인했다. **WM으로 후보를 선택하거나 필요할 때 더 샘플링하는 일반 방법은 신규 주제로 채택하지 않는다.** 후보 수/분포 변경 후 평가 오류를 예측할 수 있는지는 조건부 진단 HOLD다. 고정 VLA와 외부 verifier, joint WAM, 고정 policy ranking은 서로 다른 비교 단위다. Canonical 질문·단순 baseline·동일 상태의 후보별 native outcome 재개 조건은 [GAP-WM](./safety_gaps.md#gap-wm-2026)에 모은다. E2의 chunk timing이나 C4/C6의 과거 판단을 우회하지 않는다.

### 협업 도움 신뢰도와의 연결

[GAP-H1 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/HRI_HELP_RELIABILITY_REVIEW_2026-10-23.md)는 질문 선택·noisy help·partner adaptation의 직접 선행을 확인했다. 이 기능의 조합만으로 신규 VLA 방법을 주장하지 않는다. 도움을 이해하는 능력과 실제 skill 실행 능력을 구별하고, 질문 유형/상대 정보에 따른 응답 품질·시간이 고정 VLA의 행동 선택을 바꾸는지는 조건부 진단 HOLD로 남긴다. Canonical 가정·강한 대안·재개 조건은 [GAP-HRI](./control_gaps.md#gap-hri-2026)에 둔다. 공개 planner/skill interface 또는 diffusion-policy 실험을 native VLA 효과로 확대하지 않는다.

### 변형체의 task-conditioned 탐색 — GAP-DE1/DE2

[GAP-DE1](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/DEFORMABLE_IDENTIFICATION_REVIEW_2026-10-24.md)은 물성 적응·task-oriented exploration의 직접 선행을 확인했다. PGND의 공개 text 경로는 segmentation이며 Make a Donut의 tool/subgoal planner도 native VLA와 구분한다. 지시가 실제 목표/제약과 필요한 probe를 바꾸는 task pair, oracle 정보에서의 정책 기본 능력이 확보되기 전 VLA 효과는 HOLD다. Canonical 질문은 [GAP-DEFORM](./manipulation_gaps.md#gap-deform-2026)이 소유한다. 일반 방법 NO-GO, material–attachment 조합에 따른 탐색 필요성 진단은 REVISE/HOLD다.

[GAP-DE2](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/DEFORMABLE_ASSET_SUFFICIENCY_REVIEW_2026-10-24.md) 후 **현재 공개 자산 설계는 종료·문헌 진단 HOLD**다. Scene의 물성 knob, object segmentation text, 목표 PCD, 공개 dynamics checkpoint를 모은 것만으로 native VLA 비교가 성립하지 않는다. Task pair·행동 전 정보·단순 feedback·물리 비용·실제 평가를 잇는 새 근거가 생길 때 재심사한다. 이는 native VLA를 실행해 얻은 부정 결과가 아니다.

### 반응형 navigation의 계획 변경 — GAP-P4

반응형 navigation의 질문은 [GAP-PLAN](./control_gaps.md#gap-plan-2026)이 소유한다. [P3 계약 검사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/experiments/reactive_nav_contract/README.md#results) 이후 [P4](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/experiments/reactive_nav_pilot/RESULTS.md)에서 Docker 상태 기반384 branch를 비교했으나 위험·보정 악화 joint gate를 통과하지 못해 현재 진단은 HOLD다. 이는 image/language 정책 실행이나 VLA 성능의 부정 결과가 아니다. ABot의 검토한 pose/occupancy loop에는 reactive pedestrian·physical clock의 연결이 미확인이며 native VLA는 HOLD다. 이미지/언어가 route 선택을 바꾸는 task와 checkpoint/controller/time/evaluator packet을 따로 확보해야 한다.

### 숨은 시연 정보·coverage 연결 — GAP-CF1/CF2

[GAP-CF1 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/CAUSAL_INFORMATION_COVERAGE_REVIEW_2026-10-23.md)는 causal IL·연속 flow RL·CofactVLA와 학습용 cue를 쓰는 CIVIL의 직접 선행을 확인했다. 일반 deconfounding 적용이나 cue 대 시연량 비교 자체는 NO-GO다. CofactVLA 공개 구현은 task와 discretized robot state를 담은 text 전체를 counterfactual branch에서 가리므로, instruction-only 비교에서는 proprio를 보존해야 한다. Model 내부 개입을 환경의 hidden confounder 식별로 해석하지 않는다. 배포 정보를 고정한 조건부 수집 가치 진단은 REVISE/HOLD이며, canonical 질문·기각 조건은 [GAP-CAUSAL](./learning_gaps.md#gap-causal-2026)에 둔다.

[GAP-CF2 자료 심사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/CAUSAL_DATA_SUFFICIENCY_REVIEW_2026-10-23.md) 후 **현재 공개 자료를 쓰는 설계는 문헌 진단으로 종료**했다. 사후 language annotation·미래 state 차분 action·데이터 통합을 행동 전 시연 정보의 기록으로 바꾸어 해석하지 않는다. CIVIL의 비용 기록 코드는 확인했지만 전체 비교 자료 연결은 미확보다. 새 증거 없이 동일 schema 확인이나 GPU 확보만으로 재개하지 않는다.

<a id="gap-unified-vla-rl"></a>

### 단일 VLA 내부의 RL·가치 표현 공동 학습 — GAP-UNIFIED

2026-11-06 사용자 선호에 따라 [통합 모델 공백 검토](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/unified_vla_rl/%EB%82%B4%EC%9A%A9/README.md)를 추가했다. **CURATION-HYPOTHESIS / 우선 탐색**이며 기존 pipeline 후보의 판정을 바꾸지 않는다. [NeurIPS 2025 RL4VLA](https://papers.nips.cc/paper_files/paper/2025/hash/8c0fabe372177d2aded596be2d3b4544-Abstract-Conference.html)는 shared actor–critic을, [ICML 2026 VLAC](https://proceedings.mlr.press/v306/zhang26if.html)는 action/progress의 통합 구조를 이미 다룬다. [ICLR 2025 representation study](https://proceedings.iclr.cc/paper_files/paper/2025/hash/57da66da25d0ce77e0129b246f358851-Abstract-Conference.html) 이후 일반 공유/분리 비교만으로 새 기여를 주장하지 않는다.

남길 질문은 **같은 관측에서도 언어가 행동을 바꾸어야 하는 조건에서 value loss가 공유 VLA 표현을 갱신하는 이득/손실이 달라지는가**다. Joint/detached-value/단순 loss 조정과 실제 목표 선택·task success를 대조한다. Shared backbone·단일 배포 정책·동일 가중치의 자기 보상은 서로 다르다. Source version, 공개 코드의 정적 경로 확인, 기존 FEEDBACK/VRL과의 차이, 후속 task/환경 계약은 위 주제 문서에 통합한다. Native 실행·효과는 미확인이고 사용자 reading status는 올리지 않았다.

**N1 보완:** [학습·목표 계약 검토](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/unified_vla_rl/%EB%82%B4%EC%9A%A9/README.md#n1-review)에서 merged warm-up + 새 LoRA라는 초기화 범위, joint clipping의 간접 효과, 목표 변경 시 배치가 바뀌는 원 환경을 확인했다. 같은 상태의 goal binding과 group별 clipping을 설계했지만 feasibility·behavior는 미검증이다. VLAC(pr-1111)·actor–critic 표현 연구(pr-1112)를 NEXT에 등록했으며 일반 detach 비교 이상의 기여가 필요한 상태를 유지한다.

P0-PREP에서는 위 비교의 실행 코드를 작성하고 local Docker의 stdlib 제어 검사 15개를 통과했다. 이는 PyTorch gradient나 robot behavior의 검증이 아니며 `CURATION-HYPOTHESIS`를 유지한다. 실제 CUDA build·goal binding·gradient 경로는 [P0 재개](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/unified_vla_rl/%EC%9E%AC%ED%98%84%20%EB%B0%A9%EB%B2%95/README.md#resume)에서 확인한다.

**N2 내부 비실험 검토 완료:** [비교·종료 기준](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/unified_vla_rl/%EB%82%B4%EC%9A%A9/README.md#nonexperimental-completion)을 통합했다. VLAC **최종본 §4.7**은 reward·value·action logits의 PPO 사용을 명시하므로 이전 preprint의 모델 분리를 최종본에 전사하지 않는다. RL4VLA의 semantic/multi-object 평가도 이미 선행이다. 남는 질문은 목표별 행동에서 routing의 효과와 이를 설명하는 조건이다. 단일/다중 물체 차이를 언어의 순수한 효과로 쓰지 않으며, 단순 scale/optimizer·hidden history·수집 분포를 대조한다. 내부 설계 완료와 외부 응답 미수신·native 미실행·효과 미확인을 구분한다.

<a id="psi0-2026"></a>

## OpenVLA 인용 계보(OPENVLA_LINEAGE.md)에서 옮긴 서술

### 여러 후속이 지적한 한계

| 반복되는 관찰 | 독립적으로 확인되는 근거 | 해석의 범위 |
|---|---|---|
| 한 행동의 각 차원을 순서대로 생성하면 제어 주파수와 행동 청크 길이에 비용이 붙는다. | OFT는 같은 기반 모델의 디코딩·청크·출력 손실을 나눠 비교한다. FAST는 시간 상관이 큰 신호에서 차원별 토큰화의 비용을 분석한다. π0도 자체 데이터로 원본을 학습할 때 이 제약을 기술한다. | 처리량, 한 청크의 첫 행동 지연, 실제로 관측을 다시 받는 주기는 각각 다른 지표다. 세 방법의 성공률만 모아 한 구성요소의 효과량을 추정할 수 없다. OFT 표 I·II, FAST 관련 연구 및 그림 9, π0 §II·실험 설정 참조. |
| 현재 영상만 주어지면 객체가 어디서 왔는지, 직전에 무엇을 했는지 구별하기 어렵다. | TraceVLA는 동일 데이터에서 궤적을 빼는 대조 실험을, MemoryVLA는 기억이 필요한 실물 과제와 기억 유형·검색 절제를 제공한다. | 궤적 오버레이와 기억 저장은 서로 다른 개입이다. 특히 MemoryVLA의 Mikasa-Robo 수치를 원본 OpenVLA의 실패율로 대입할 수 없다. [TraceVLA 대조군](https://arxiv.org/pdf/2412.10345#page=8) · [MemoryVLA 표 5–7](https://arxiv.org/pdf/2508.19236#page=10) |
| 한 번 생성한 행동의 품질과 후보 중 좋은 행동을 선택하는 능력은 다르다. | V-GPS는 OpenVLA의 가치 유도 유무를 같은 시뮬레이터에서 비교한다. RoboMonkey는 같은 계열 생성기에 행동 검증기를 추가해 비교한다. | 두 논문은 선택기를 평가했다. 선택기 결과를 정책 가중치에 RL을 적용한 이득으로 합산하면 안 된다. [V-GPS 표 1·2](https://raw.githubusercontent.com/mlresearch/v270/main/assets/nakamoto25a/nakamoto25a.pdf#page=8) · [RoboMonkey 표 1](https://raw.githubusercontent.com/mlresearch/v305/main/assets/kwok25a/kwok25a.pdf#page=8) |

### 후속 근거가 희박한 지점

**훈련 혼합을 언제 바꿔야 하는가.** OpenVLA가 마지막 3분의 1에서 DROID를 제거한 절차는 SpatialVLA도 명시적으로 계승했다. 두 논문과 이 표의 후속에서 동일 백본·전체 데이터 예산을 고정하고 DROID의 유지·제거·점진 감량만 바꿔 목표 로봇과 다른 로봇을 함께 비교한 실험은 확인하지 못했다. [해석] 처음부터 훈련을 나눠야 하는 비용이 한 이유일 수 있다. 공간 표현과 훈련 혼합이 함께 바뀐 모델 간 비교로는 제거 시점의 효과를 분리하기 어렵다. [OpenVLA §3.3](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=5) · [SpatialVLA 훈련 혼합](https://arxiv.org/pdf/2501.15830#page=5)

**양자화한 정책의 오류와 느린 제어의 오류를 어떻게 구분하는가.** OpenVLA는 같은 조건에서 한 행동의 실행을 기다리는 제어로 다시 측정했다. 이 방식에서는 8비트 성능이 회복된다. 최근 QuantVLA처럼 저비트 정책을 평가한 후속도 있다. 이번 15편에서는 같은 실물 로봇에서 정밀도와 제어기 대기 방식을 모두 바꿔 원본의 결과가 다른 과제에서도 재현되는지 보여 준 표를 확인하지 못했다. [해석] 이 비교에는 모델 속도뿐 아니라 로봇 제어기의 실제 대기 동작을 맞출 수 있는 장비가 필요하다. 분야 전체에 후속이 없다는 추정까지 지지하지는 않는다. [OpenVLA 표 11](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=33) · [QuantVLA, CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_QuantVLA_Scale-Calibrated_Post-Training_Quantization_for_Vision-Language-Action_Models_CVPR_2026_paper.html)
