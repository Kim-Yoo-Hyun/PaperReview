# VLA 정책 gap 신호

짝 문서(분야 정리): [04_vla.md](../../synthesis/04_vla.md). OpenVLA 계보의 gap 서술은 [04-3_openvla_lineage_gaps.md](./04-3_openvla_lineage_gaps.md)에 있다.

맨 위 신호 표가 이 문서의 기준이다. 형식과 채우는 시점은 [research/와 synthesis/의 역할](../README.md#research-vs-synthesis) 4번에 있다.

## 신호

| 신호 | 출처 | 후속 연구 확인 | 상태 |
|---|---|---|---|
| LIBERO 표준 평균 성공률이 높은 VLA도 물체 위치·과제를 바꾸면 성공률이 크게 떨어진다(표준 점수가 과제 암기를 반영해, 이 점수만으로는 모델 크기별 능력 차이를 구분할 수 없다) | [pr-1054](../../2025/arXiv/2025_arXiv_LIBERO-PRO-Towards-Robust-and-Fair-Evaluation-of-Vision-La/01_overview.md): OpenVLA·π0·π0.5에서 위치·과제 변화 시 큰 하락(PDF 7–8쪽) · [04_vla 의존 표의 benchmark 행](../../synthesis/04_vla.md#dependency-and-evolution) | 2026-12-05 · "How small can a manipulation policy be LIBERO", "VLA zero-shot generalization robustness model sizes"(arXiv) · [외부] arXiv:2609.03715: 0.54M 정책이 LIBERO 4개 과제군 평균 95.1%, 과제 ID 매핑만 바꾸면 우연 수준, LIBERO-Plus 교란에서 46–56%(초록). [외부] arXiv:2610.16567: 크기가 다른 12개 VLA의 미관측 과제 zero-shot 평균 22.3%(초록). [pr-1045](../../2026/CVPR/2026_CVPR_LIBERO-Plus-A-Progressive-Robustness-Benchmark-for-Visual/01_overview.md)(초록 확인) 2026-12-05 재확인: S2 bulk `(LIBERO OR RoboTwin OR SimplerEnv OR "LIBERO-PRO" OR "LIBERO-Plus") + (benchmark OR saturat* OR evaluation OR robustness)`(2026-, 946건 중 2610.3xxxx 이후)·CoRL 2026 채택 목록 · [외부] arXiv:2606.04233(CoRL 2026): 언어 인코더 없는 0.09B probe가 LIBERO SOTA 근처, 보고된 이득 대부분이 통계적으로 유의하지 않음(초록). [외부] arXiv:2611.37509: 정책 44개를 Elo로 연결하면 RoboDojo 외 LIBERO·SimplerEnv·RoboTwin 2.0 모두 포화(초록). [외부] arXiv:2611.38676: 표준 초기 상태에서 둘 다 약 98%인 X-VLA·π0.5가 표준 밖 배치에서 22.1%·89.5%(초록). 표준 점수 대신 쓸 크기별 비교 조건은 아직 없음 | 미해결 |
| 약 422M 소형 VLM 백본의 VLA는 같은 구조의 1.3B보다 실물 5개 과제 평균 성공률이 크게 낮고(23.3% 대 94.0%), 실패가 지시 오해·위치 오류로 나타난다 | [pr-0268](../../2025/RA-L/2025_RA-L_TinyVLA-Towards-Fast-Data-Efficient-Vision-Language-Action/04_evaluation.md) 그림 10(7쪽) · [04-2 E02 행](../../synthesis/04-2_vla_efficiency.md#1-작은-백본과-행동-연결)(§V-A) | 2026-12-05 · "VLA-Adapter tiny-scale", "lightweight VLA preserved semantic alignment", "lightweight VLA spatiotemporal"(arXiv) · [외부] arXiv:2509.09372: 0.5B 백본·로봇 사전학습 없이 높은 성능 주장(초록). [외부] arXiv:2511.04555: 0.77B, VLM 표현 보존 2단계 학습으로 실물 78%(초록). [외부] arXiv:2512.00903: 경량 VLM을 쓰면 시공간 추론이 약해진다고 진술(초록). 좁은 과제에서는 반대 방향: [pr-0915](../../2025/arXiv/2025_arXiv_SmolVLA-A-Vision-Language-Action-Model-for-Affordable-and/04_evaluation.md) 표 3(11쪽) SO100 3과제 0.45B 78.3% 대 π0(3.5B) 61.7% 2026-12-05 재확인: S2 bulk `"vision-language-action" + (lightweight OR compact OR small OR tiny)`(2026-, 604건)·CoRL 2026 채택 목록 · [외부] arXiv:2611.38676: LIBERO-Plus가 덧붙인 지시 매개변수를 빼면 SmolVLA 두 모델만 최대 51.7%p 오르고 다른 8개 모델은 8.2%p 이하(초록), 소형 모델의 성공이 전달된 문자열에 좌우됨. [외부] arXiv:2611.27305: 체크포인트 12개 중 10개가 목표만 바꾼 상태의 3.9%에서만 지시를 따름(초록, 크기 축 미분리). [외부] arXiv:2606.12366(CoRL 2026): 행동 전문가 사전학습으로 미관측 지시 일반화 향상(초록, π·GR00T형 구조) | 보류(미등록 후속 arXiv:2509.09372 정독 필요: 백본 크기와 지시 오해를 실물에서 분리했는지) |
| 0.45B SmolVLA의 실물 평가는 저가 단일 팔(SO100·SO101)의 짧은 집기·쌓기·분류에 한정되어, 장기 과제와 이동조작·humanoid embodiment에서의 성능이 보고되지 않았다 | [pr-0915](../../2025/arXiv/2025_arXiv_SmolVLA-A-Vision-Language-Action-Model-for-Affordable-and/04_evaluation.md) §4(8–11쪽)·§5.1 한계(14쪽) · [04-2 E01 행](../../synthesis/04-2_vla_efficiency.md#1-작은-백본과-행동-연결) | 2026-12-05 · "lightweight VLA mobile manipulation", abs:SmolVLA AND (long-horizon OR generalization OR robustness)(arXiv, 58건) · [외부] arXiv:2603.15046: 비슷한 크기의 SmolVLA보다 성공률이 높고 이동조작에서 3B π0.5보다 21pp 높다고 주장(초록). [외부] arXiv:2611.38808: navigation 미세조정에서 SmolVLA·OFT·π0.5·GR00T N1.6 모두 의미 목표·순서 명령·로봇 상태 변화에 약함(초록). 소형 VLA의 humanoid 평가는 미발견 2026-12-05 재확인: S2 bulk `("vision-language-action" OR VLA OR "generalist policy" OR "robot foundation model") + ("cross-embodiment" OR humanoid OR "mobile manipulation" OR "mobile manipulator" OR "Unitree G1")`(2026-, 282건) · [외부] arXiv:2611.02497: SO-101·Franka·양팔 YAM·G1에서 같은 시연 100개로 미세조정한 비교에 SmolVLA는 없음(본문 §4.1). [외부] arXiv:2610.30732(SmolVLA-MoE): LIBERO만 평가(초록). 소형 VLA의 humanoid·이동조작 실물 평가는 여전히 미발견 | 보류(미등록 후속 arXiv:2603.15046 정독 필요) |
| 1B 미만 VLA에서 온라인 RL 후학습이 모방학습 기준선보다 성공률을 높인 결과가 확인되지 않는다(등록된 VLA RL 결과는 7B OpenVLA·OFT와 3B π 계열) | [pr-0958](../../2026/RSS/2026_RSS_RLux-VLA-A-Unified-and-Efficient-Framework-for-Reinforceme/04_evaluation.md)(OpenVLA·OFT) · [04_vla Reading Path의 RL 비교 행](../../synthesis/04_vla.md#reading-path) · [04-2 E01 행](../../synthesis/04-2_vla_efficiency.md#1-작은-백본과-행동-연결)(SmolVLA 저자가 RL 확장을 후속으로 둠) | 2026-12-05 · abs:SmolVLA AND (RL OR PPO OR GRPO)(arXiv, 4건), "reinforcement learning VLA small lightweight compact"(arXiv, 70건) · [pr-1261](../../2026/arXiv/2026_arXiv_Uncertainty-Gated-Exploration-Noise-Suppresses-Task-Collap/04_evaluation.md)(arXiv:2609.28838, 2026-12-05 정독·등록): 450M SmolVLA·LIBERO-10 7과제·Flow-SDE PPO·환경 14개·200 iteration에서 어떤 탐색 노이즈 설정도 BC 기준값 0.648을 넘지 못했고 고정 노이즈는 3시드 중 2시드에서 과제 붕괴(표 1). [외부] arXiv:2610.13943: 고정 VLA의 잡음 공간만 PPO·SAC·AWR로 학습(초록, 대상 모델 크기 미확인). [외부] arXiv:2611.39685: 0.5% 미만 파라미터 어댑터 RL이 전체 RL과 비슷(초록, 모델 크기 미확인) 2026-12-05 재확인: S2 bulk `("vision-language-action" OR VLA) + ("reinforcement learning" OR RL OR PPO OR GRPO)`(2026-, 395건 중 2610.3xxxx 이후) · 1B 이하 VLM 기반 VLA의 RL 성공 사례 미발견. 3B 이상에서도 무이득·다양성 감소: [외부] arXiv:2611.12676(π0.5, SO-101 체스, 자기 rollout 갱신 네 방법이 BC보다 낫지 않음, 초록), arXiv:2611.41235(GR00T N1.7, 시작 성공률 0 과제에서 novelty 보상 무이득 p=0.12, 초록), arXiv:2611.35684(7B OFT, RIPT RL 뒤 접근 경로 coverage 0.314→0.227, 본문 §VI-B). 국소 갱신 쪽: arXiv:2611.37735(π0.5 행동 전문가 한 층 갱신이 전체 갱신과 비슷, 초록), arXiv:2611.23676(π0.5, VLM 동결·행동 전문가 전체 학습이 DSRL로 가장 잘 조종되고 LoRA가 가장 나쁨, 초록) | [BS-001](../blindspots/BS-001.md) |
| 같은 RL 생성 데이터로 미세조정해도 VLM 사전학습이 없는 소형 일반 정책(Octo)은 7B OpenVLA보다 다중 커넥터 삽입 성공률이 낮다(50/80 대 73/80) | [pr-0886](../../2025/RSS/2025_RSS_RLDG-Robotic-Generalist-Policy-Distillation-via-Reinforcem/04_evaluation.md) §4.3(8쪽) | 2026-12-05 · "distilling RL specialists into VLA", "reinforcement learning VLA small lightweight compact"(arXiv) · [외부] arXiv:2611.02777(제목만 확인, 학생 모델 크기 미확인). 모델 크기와 VLM 사전학습을 분리한 RL 데이터 증류 비교는 미발견 2026-12-05 재확인: 위 RL 검색식 · [외부] arXiv:2611.02777 초록 확인: RL 전문가 후보를 critic으로 가중한 flow matching 증류로 단일 VLA가 실물 6과제 각 30시행 100%(초록). 학생 크기·VLM 사전학습을 바꾼 대조는 초록에 없음 | 미해결 |
| Unitree G1 이동조작에서 공개 humanoid VLA(GR00T N1.6)의 다중 과제 지시 따르기와 분포 밖 과제 일반화가 여전히 약하다(세부 하위과제 주석은 지시 따르기를 높이지만 강건한 일반화에는 못 미친다) | [pr-0918](../../2025/Technical-Report/2025_Technical-Report_GR00T-N1.6-An-Improved-Open-Foundation-Model-for-Generalis/05_insights.md) "Unitree G1 Locomanipulation Demo Videos"(1쪽) · [pr-0917](../../2025/Technical-Report/2025_Technical-Report_GR00T-N1.5-An-Improved-Open-Foundation-Model-for-Generalis/04_evaluation.md) G1 원격조작 1K 시연 후학습(3쪽) | 2026-12-05 · (lightweight OR compact OR small) AND VLA AND (humanoid OR "Unitree G1" OR whole-body)(arXiv, 46건), "cross-embodiment VLA humanoid mobile manipulator"(arXiv, 16건) · [pr-1204](../../2026/RSS/2026_RSS_An-Open-Foundation-Model-Towards-Universal-Humanoid-Loco-M/04_evaluation.md): G1 실물 8과제·과제당 시연 80개, 실패 하위과제 뒤 보조 개입 허용. [외부] arXiv:2604.07993, arXiv:2608.16837: 실물 humanoid 성공률·협응 향상 주장(초록), 다중 과제 지시 따르기를 분리 측정했는지 미확인 2026-12-05 재확인: 위 humanoid 검색식(S2) · [외부] arXiv:2611.02497: 같은 시연 100개로 미세조정한 VLA 다섯(GR00T N1.7·π0.5 포함)이 G1 다섯 과제를 25시행 중 한 번도 끝내지 못함, 진행률 13.3–23.2%(본문 표 2). [외부] arXiv:2611.34449: 사전학습에 G1 자료 없이 제한 시연 후학습으로 3과제 진행률 70.24%(π0.5 11.00%, 초록). 다중 과제 지시 따르기를 따로 잰 결과는 여전히 없음 | 미해결 |
| humanoid 이동조작 VLA는 하체·균형을 별도 RL 하위 제어기에 맡겨, VLA가 생성한 행동이 보행·전신 균형까지 포함해 성공한 결과가 등록 문헌에서 확인되지 않는다 | [pr-1204](../../2026/RSS/2026_RSS_An-Open-Foundation-Model-Towards-Universal-Humanoid-Loco-M/03_method.md): 출력 36D 중 하체 명령 8D를 AMO가 하체 15관절 목표로 변환 · [Ψ₀ 열린 질문](#ψ₀의-학습제어-경계--2026-11-16에서-남은-질문) · [pr-0884](../../2025/RSS/2025_RSS_NaVILA-Legged-Robot-Vision-Language-Action-Model-for-Navig/03_method.md): 언어 중간 행동을 RL 보행 정책이 실행(3·5쪽) · [pr-0869](../../2025/arXiv/2025_arXiv_NVIDIA-Isaac-GR00T-N1-An-Open-Foundation-Model-for-Humanoi/05_insights.md) §4.6(17쪽): 장기 이동조작은 후속 과제 | 2026-12-05 · "humanoid whole-body loco-manipulation VLA unified", 위 humanoid 검색식(arXiv) · [pr-0987](../../2026/ICLR/2026_ICLR_WholeBodyVLA-Towards-Unified-Latent-VLA-for-Whole-body-Loc/01_overview.md)(초록 확인): 통합 latent VLA로 전신 이동조작 주장. [외부] arXiv:2608.16837: 단일 단계 VLA는 보행·허리·양팔 협응이 어렵다고 진술하고 동결 VLA 위 잡음 공간에서 RL(초록) 2026-12-05 재확인: 위 humanoid 검색식 · [외부] arXiv:2610.34186(HuGe): 사전학습한 전신 제어기에 latent motion token을 주는 구조(초록). [외부] arXiv:2611.26420(Awaken-HI): 사람 동작과 재지정 로봇 행동을 공유 행동 전문가로 예측, 8과제 평균 93.75%(초록, 하위 제어기 경계 미확인). VLA가 보행·균형까지 직접 낸 결과는 미발견 | 보류(pr-0987 정독 필요) |
| 이질적 embodiment 데이터를 구분 없이 섞어 사전학습하면 대상 로봇 성능이 떨어진다 | [pr-0996](../../2026/arXiv/2026_arXiv_Rethinking-Visual-Language-Action-Model-Scaling-Alignment/01_overview.md)(초록 확인) · [04_vla 근거 통합 E1 행](../../synthesis/04_vla.md#2026-10-23-근거-통합) | 2026-12-05 · "negative transfer cross-embodiment VLA humanoid mobile manipulator"(WebSearch), abs:VLA AND (cross-embodiment OR multi-embodiment)(arXiv, 80건) · [외부] arXiv:2609.02546: 탁상 2지 그리퍼 14개 대상 embodiment에서 국소 EEF 표현·원천 다양성·보조 공동학습이 각각 약 15·18·7pp, 사전학습에 대상 데이터 5%만 넣어도 +13.4pp, 이동 베이스·dexterous·장기 과제는 후속(초록). [외부] arXiv:2602.00919: embodiment 인식 행동 인터페이스로 humanoid·이동조작기·고정 팔을 한 정책으로 제어(초록) 2026-12-05 재확인: CoRL 2026 채택 목록·위 humanoid 검색식 · arXiv:2609.02546(ZETA)이 CoRL 2026 채택 목록에 있음. [외부] arXiv:2611.34449: 15개 기체 범주 10,000시간 사전학습, Piper→Piper-X zero-shot 5과제 평균 63.28%(초록). 원천 구성만 바꾼 대조는 초록에 없음 | 보류(pr-0996 정독 필요: 이동조작·humanoid를 포함한 통제 비교 부재) |
| 조작 데이터 중심으로 사전학습한 VLA를 이동 로봇 navigation에 미세조정하면 의미 목표·명령 순서·로봇 상태가 바뀔 때 일반화가 떨어진다 | [04_vla Reading Path](../../synthesis/04_vla.md#reading-path)(조작과 navigation의 행동 단위·기억 구분) · [pr-0934](../../2024/RSS/2024_RSS_Pushing-the-Limits-of-Cross-Embodiment-Learning-for-Manipu/04_evaluation.md) 그림 8(9쪽): 조작·이동 혼합 정책의 이동조작기 zero-shot 사례 | 2026-12-05 · "Do VLA foundation models generalize to mobile robot navigation"(arXiv) · [외부] arXiv:2611.38808: GR00T N1.6·π0.5·OFT·SmolVLA·ACT 미세조정 비교, 새 장면·시점보다 의미 목표·순서 명령·로봇 상태 변화에서 더 크게 실패(초록) | 미해결 |
| 카메라 기준 물체 자세 토큰으로 사전학습한 VLA의 embodiment 정렬은 탁상 조작(RoboTwin 2.0·LIBERO)과 실물 물체 일반화에서만 보고되어, 카메라가 몸과 함께 움직이는 이동 조작기·휴머노이드로 옮겼을 때 성공률이 유지되는지 모른다 | [pr-1212](../../2026/RSS/2026_RSS_Universal-Pose-Pretraining-for-Generalizable-Vision-Langua/01_overview.md)(초록 확인) PDF 7–8쪽 평가 범위 · [옮긴 서술: 물체 자세·3D 추정을 단일 VLA의 행동에 연결하는 조건](#물체-자세3d-추정을-단일-vla의-행동에-연결하는-조건--2026-11-17)(pose token 추가만으로는 새 기여를 주장하지 않음) | 2026-12-05 · `("vision-language-action" OR VLA) AND ("6D pose" OR "6-DoF pose" OR "object pose")`, 2025~(arXiv, 31건) · `("object pose" OR "6D pose" OR FoundationPose) AND (humanoid OR "mobile manipulation" OR "mobile manipulator") AND (policy OR learning)`, 2025-06~(arXiv, 14건) · [외부] arXiv:2612.03290(동결 4B 모델 위 17M 상태 판독·공유 정책으로 로봇 세 종류, 시뮬레이션 벤치마크와 실물 팔(초록)), arXiv:2610.20351(사람 시연의 물체 자세 기록을 8개 로봇에 풀어 시뮬레이션 운동학 통과 31.2%, 정책 학습 없음(초록)). 이동 조작기·휴머노이드에서 자세 토큰 VLA를 평가한 결과는 찾지 못함 | 미해결 |
| 물체 자세를 관측하는 잔차 RL로 고정 VLA를 보정한 실물 이득(평균 42%→76%)은 단일 팔(Franka FR3) 다섯 작업에서만 보고되어, 카메라·몸이 움직여 자세 추정 조건이 달라지는 이동 조작·휴머노이드에서 유지되는지 모른다 | [pr-1092](../../2026/CoRL/2026_CoRL_Object-Centric-Residual-RL-for-Zero-Shot-Sim-to-Real-VLA-E/01_overview.md) PDF 3–5쪽(자세 추정 오차·관측 누락을 고려한 시뮬레이션 학습), 6–7쪽(Franka FR3 다섯 작업) | 2026-12-05 · `("object pose" OR "6D pose" OR "pose tracking") AND ("test-time adaptation" OR "online adaptation" OR "self-improvement" OR "autonomous data collection" OR "self-supervised") AND (robot OR manipulation)`, 2025-06~(arXiv, 4건) · `("object pose" OR "pose estimator" OR "6D pose") AND ("real-world reinforcement learning" OR "reward function" OR "success detection" OR "reward") AND ("vision-language-action" OR VLA OR "residual policy")`, 2025-06~(arXiv, 3건) · 두 검색 모두 pr-1092 외 해당 없음. [외부] arXiv:2611.34914(고정 π0.5를 집은 물체의 SE(3) 궤적 사전으로 조종, LIBERO 물체 이동·장애물 장면 24.5%→95.1%, 실물은 Franka 1대(초록)) | 미해결 |
| 교란별 시뮬레이션 성공률이 실물 성공률을 얼마나 예측하는지가 단팔 ACT 한 정책(5과제×7조건)으로만 측정되어(절대 성공률 R² 0.49, 정규화 후 평균 절대 차이 12.3%p), 언어 조건 VLA나 크기가 다른 VLA 사이의 순위가 실물까지 유지되는지 모른다 | [pr-1055](../../2026/RA-L/2026_RA-L_Colosseum-V2-Benchmarking-Generalization-for-Vision-Langua/04_evaluation.md) PDF 5·7쪽 · [04_vla 2026-10-25 보완](../../synthesis/04_vla.md#2026-10-25-top-tier-보완--읽기-전-비교-연결) | 2026-12-05 · `(abs:"vision-language-action" OR abs:"generalist policies") AND (abs:"sim-to-real correlation" OR abs:"real-world correlation" OR abs:"rank correlation" OR abs:"correlates with real") AND abs:benchmark`(arxiv, 2025~, 3건) · [외부] arXiv:2606.10366(여러 시뮬레이터·VLA·교란에서 순위 일치·상관을 측정, 초록에 수치·크기 없음) · 크기별 순위 보존 미확인 2026-12-05 재확인: 위 벤치마크 검색식 · [외부] arXiv:2610.41857: PhysX 접촉 임계를 고친 엔진에서 다섯 모델의 순위가 실물 순위를 따름(초록). [외부] arXiv:2611.02497: 미세조정 없는 open track 순위가 미세조정 뒤 순위를 잘 예측하지 못하고 기체별 순위 일치도 Kendall W 0.24(초록). [외부] [GR00T 2 백서](https://research.nvidia.com/labs/gear/gr00t-2): YAM 25과제에서 정책 14개의 시뮬레이션–실물 Pearson 0.92. 크기가 다른 VLA 사이 순위 보존은 여전히 미확인 | 보류(미등록 후속 arXiv:2606.10366 정독 필요) |
| 새 과제 자료만으로 사후학습한 범용 VLA가 그 자료에 없던 사전학습 행동을 잃는다(오른손만 쓰는 사후학습 뒤 양손 전달 행동이 사라짐, 정성 사례) | [pr-0869](../../2025/arXiv/2025_arXiv_NVIDIA-Isaac-GR00T-N1-An-Open-Foundation-Model-for-Humanoi/04_evaluation.md) §4.5 p.16 | 2026-12-05 · `(abs:"forgetting" OR abs:"forgets") AND (abs:"vision-language-action" OR abs:VLA) AND (abs:"post-training" OR abs:"fine-tuning")`(arXiv cs.RO·cs.LG, 2025-06~) 5건 · [외부] arXiv:2608.19490: 새 기체 미세조정이 지시 추종을 잃게 하고 held-out 망각을 줄였다고 보고(초록), arXiv:2605.08879(ConSFT, 초록). [pr-0991](../../2026/ICML/2026_ICML_Pretrained-Vision-Language-Action-Models-are-Surprisingly/01_overview.md)(초록 확인)은 반대 방향 2026-12-05 재확인: 위 RL 검색식 · [외부] arXiv:2611.31511: replay로 미세조정한 π0는 분포 내 망각이 거의 없어도 LIBERO-Plus 분포 밖 성능이 무너짐(초록). [외부] arXiv:2611.12286: 기준 정책 항을 두면 Object 과제군 하락이 13.2점에서 3.0점으로 줆(초록) | 보류(미등록 후속 arXiv:2608.19490 정독, pr-0991 본문 확인 필요) |
| 물체 자세로 사전학습한 VLA는 공간 사전지식에 집중한 대가로 복잡한 의미적 방해물 앞에서 의미 추론이 약해진다 | [pr-1212](../../2026/RSS/2026_RSS_Universal-Pose-Pretraining-for-Generalizable-Vision-Langua/01_overview.md)(초록 확인) · `core_next_10.yaml` limitations | 2026-12-05 · 후속 연구 미검색 | 보류(pr-1212 본문 확인과 후속 연구 검색 필요) |
| 같은 VLA의 LIBERO 성공률이 시험 초기 상태·지시 문자열·실행 horizon 선택만으로 모델마다 다르게 움직여 모델 간 순위가 뒤집힌다(표준 초기 상태에서 약 98%인 X-VLA가 표준 밖 배치에서 22.1%, π0.5는 89.5%) | [외부] [arXiv:2611.38676](https://arxiv.org/abs/2611.38676)(초록) · [04_vla 2026-12-05 추가 조사](../../synthesis/04_vla.md#2026-12-05-추가-조사) | 2026-12-05 · 위 벤치마크 검색식(S2) · 저자는 조건별 반응을 보고하는 평가 절차를 제안. 크기별 순위가 조건을 넘어 유지되는지는 미확인 · 2026-12-07 본문 확인([외부] v2 §4·부록 C·D): 소형 모델로 SmolVLA·EVO-1이 들어 있다(파라미터 수는 적지 않음). LIBERO-Spatial의 실행 horizon(h=5/10/25/기본 50) 반응은 EVO-1 92.2/91.6/85.2/78.6, SmolVLA 76.6/75.4/70.8/58.8, π0.5 96.8/95.4/91.0/84.0이다(표 25). 지시 뒤 파라미터를 지우면 SmolVLA만 크게 움직인다(Spatial +17.7%p, EVO-1 −0.3%p, 부록 C 표 19). 초기 상태 연구는 LIBERO-Object만 다루고, EVO-1은 빠졌다(§4.1). 저자는 h 값을 하나로 권하지 않는다. 대신 모델별 반응과 초기 상태·h를 보고하라고 한다(§6) | 미해결 |
| 시뮬레이션 벤치마크의 실패 일부가 정책이 아니라 물리 엔진 접촉 오류에서 온다(PhysX 임계값 때문에 놓인 물체가 용기 벽과 약 2 cm 겹친 것으로 처리되어 튀어나감, 임계값을 줄이면 LingBot-VA 89→98/100) | [외부] [arXiv:2610.41857](https://arxiv.org/abs/2610.41857)(초록) | 2026-12-05 · 위 벤치마크 검색식 · LIBERO·RoboTwin·RoboCasa·RoboDojo·RoboLab용 감사 플러그인 공개. RoboTwin 2.0 Hard 과제별 빈도는 초록에 없음 | 보류(미등록 arXiv:2610.41857 정독 필요: RoboTwin 2.0 Hard 과제별 빈도) |
| 시뮬레이션 성공 판정기가 지시와 어긋나 미완료 실행을 성공으로, 유효한 다른 실행을 실패로 센다(RoboTwin 2.0·RoboCasa365·RoboDojo 49과제에서 결함 61개, 미완료 수용 40·유효 실행 거부 21, RoboTwin 2.0에는 두 유형 모두 흔함) | [외부] [arXiv:2611.25179](https://arxiv.org/abs/2611.25179)(초록) | 2026-12-05 · 위 벤치마크 검색식 · 결함 과제 목록은 본문 확인 필요 | 보류(미등록 arXiv:2611.25179 정독 필요: RoboTwin 2.0 결함 과제 목록) |
| 목표 물체만 바꾼 같은 초기 상태에서 RoboTwin 2.0 시연으로 학습한 체크포인트 12개 중 10개가 1,000개 상태의 3.9%에서만 모든 지시를 따라, 지시를 보지 않는 선택기(16%)보다 낮다(선택 장면 실패의 84.6%가 방해물을 옮김) | [외부] [arXiv:2611.27305](https://arxiv.org/abs/2611.27305)(초록) | 2026-12-05 · 위 경량·벤치마크 검색식 · 같은 자료로 학습한 체크포인트 두 개는 색 지시를 따름(초록). 체크포인트별 크기는 초록에 없음 | 보류(미등록 arXiv:2611.27305 정독 필요: 체크포인트 크기별 지시 준수율) |
| 과제당 같은 시연 100개로 미세조정한 공개 VLA 다섯(GR00T N1.7·π0.5·MolmoAct2·G0.5·LingBot-VLA v2)이 G1 humanoid 다섯 과제를 과제당 25시행 중 한 번도 끝내지 못한다(평균 진행률 13.3–23.2%) | [외부] [arXiv:2611.02497](https://arxiv.org/abs/2611.02497) 본문 표 2·§4.3 | 2026-12-05 · 위 humanoid 검색식 · 같은 비교에서 SO-101·Franka·양팔 YAM 성공률은 16.0–93.6%(본문 표 2). 실패가 정책·하위 제어기 중 어디서 오는지는 미확인 | 보류(미등록 arXiv:2611.02497 정독 필요: G1 하위 제어기와 실패 단계) |
| 소량 실물 자료(SO-101 체스 말 옮기기)에서 π0.5를 자기 rollout으로 갱신한 네 방법(필터링 BC·RECAP식 이점 조건화·자동 코치 교정·잔차 RL)이 BC보다 측정 가능한 개선을 내지 못한다 | [외부] [arXiv:2611.12676](https://arxiv.org/abs/2611.12676)(초록, CoRL 2026 workshop) | 2026-12-05 · 위 RL 검색식 · 실물 정책 10개×25시행. 저자는 짧은 학습률 cool-down이 체크포인트 비교에 필요하다고 보고(최대 31점, 초록) · 2026-12-07 본문 확인([외부] v1 §2–§3·§5, 부록 B·E): 과제 하나다. π0.5에서 action expert와 언어 모델(4.1B 중 2.7B)을 학습한다. 필터링 BC·RECAP 계열은 BC 정책을 이어 학습하지 않고, base 모델에서 시연+rollout으로 새로 SFT한다. 잔차 RL은 정책을 동결하고, privileged state를 받는 PPO 소형망이 최대 3°의 관절 offset을 더한다. 시뮬레이션 1,000 trial에서 BC 29.9%, 필터링 BC 32.9%, RECAP 계열 29.8–34.7%였다(Wilson 약 ±3점, 구성마다 학습 1회). 잔차 RL은 4회 모두 초기값의 평가 잡음 안에 머물렀다. 실물은 모델당 25 trial이다. 온라인 RL로 VLA를 직접 갱신한 조건이 아니라, 자기 rollout을 더한 오프라인 재학습이다 [추론] | 미해결 |
| 이동 조작 중 앞서 본 관측을 뒤 행동에 써야 하는 과제에서 기억을 가진 VLA 다섯 중 최고가 평균 10.7%(기억 없는 대조 1.8%)이고, 여섯 과제 중 셋은 모든 정책이 100시행 모두 실패한다 | [외부] [arXiv:2611.41642](https://arxiv.org/abs/2611.41642)(초록) | 2026-12-05 · 위 humanoid·이동조작 검색식 · 실패 과제는 물체 순서·반복 횟수 기억(초록) | 보류(미등록 arXiv:2611.41642 정독 필요) |

## 옮긴 절 목록

2026-12-05에 짝 문서의 열린 질문·한계·공백 절을 원문 그대로 옮겼다. 연구자 해석(`CURATION-HYPOTHESIS`)이며 재개 승인이 아니다. 그 안의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#moved-verdicts-2026-12-05)로 다시 옮기고 절 머리에 링크를 남겼다. 서술 안의 TODO·주제 index·후보 번호 참조는 고정 커밋 `1c58a04`의 [TODO](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/TODO.md)와 [연구 주제 목록](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/work/research_topics/README.md) 기준이다.

| 절 | 옮겨 온 곳 |
|---|---|
| [물체 자세·3D 추정을 단일 VLA의 행동에 연결하는 조건 — 2026-11-17](#물체-자세3d-추정을-단일-vla의-행동에-연결하는-조건--2026-11-17) | 04_vla.md |
| [같은 목표의 환경별 RL 적응을 단일 정책에 통합할 수 있는가 — 2026-11-17](#같은-목표의-환경별-rl-적응을-단일-정책에-통합할-수-있는가--2026-11-17) | 04_vla.md |
| [새 직접 선행의 학습 대상과 배포 구조](#새-직접-선행의-학습-대상과-배포-구조) | 04_vla.md |
| [단일 VLA의 RL 이득과 대안 설명 — 2026-11-08](#단일-vla의-rl-이득과-대안-설명--2026-11-08) | 04_vla.md |
| [Hindsight 목표](#hindsight-목표) | 04_vla.md |
| [기존 후보와 함께 심사한 VLA + RL 질문](#기존-후보와-함께-심사한-vla--rl-질문) | 04_vla.md |
| [Residual 재사용](#residual-재사용) | 04_vla.md |
| [행동 토큰화](#행동-토큰화) | 04_vla.md |
| [2026 문헌 보완: 검색·기억·언어·제어의 구분](#2026-문헌-보완-검색기억언어제어의-구분) | 04_vla.md |
| [시연 검색](#시연-검색) | 04_vla.md |
| [물체 집합 선택](#물체-집합-선택) | 04_vla.md |
| [지시 실행 가능성과 관측에 따른 행동 선택](#지시-실행-가능성과-관측에-따른-행동-선택) | 04_vla.md |
| [C1 재탐색 — 추가 관측을 언제 생략할 수 있는가?](#c1-재탐색--추가-관측을-언제-생략할-수-있는가) | 04_vla.md |
| [GAP-TERM — 자율 종료 조건에 따른 정책 선택](#gap-term--자율-종료-조건에-따른-정책-선택) | 04_vla.md |
| [GAP-DATA — 언어·행동 supervision을 언제 어떻게 보완할 것인가](#gap-data--언어행동-supervision을-언제-어떻게-보완할-것인가) | 04_vla.md |
| [넓은 주제로 다시 제안하지 않을 범위 — 2026-10-23](#넓은-주제로-다시-제안하지-않을-범위--2026-10-23) | 04_vla.md |
| [VLA 공백 후보의 추가 대조 — 2026-10-23 GAP-V2](#vla-공백-후보의-추가-대조--2026-10-23-gap-v2) | 04_vla.md |
| [GAP-LATENT — 영상에서 배운 행동 표현의 이득은 어떤 물리 조건까지 전달되는가?](#gap-latent--영상에서-배운-행동-표현의-이득은-어떤-물리-조건까지-전달되는가) | 04_vla.md |
| [GAP-MEMORY — 필요한 기억과 실행 능력 부족을 분리한 평가가 남는가?](#gap-memory--필요한-기억과-실행-능력-부족을-분리한-평가가-남는가) | 04_vla.md |
| [GAP-RETENTION — 올바른 replay로도 남는 지속학습 문제가 있는가?](#gap-retention--올바른-replay로도-남는-지속학습-문제가-있는가) | 04_vla.md |
| [RL 후학습에서 지시별 행동 구분 능력의 보존 조건 — GAP-LANGRET](#rl-후학습에서-지시별-행동-구분-능력의-보존-조건--gap-langret) | 04_vla.md |
| [World-model 후보 선택과의 연결](#world-model-후보-선택과의-연결) | 04_vla.md |
| [협업 도움 신뢰도와의 연결](#협업-도움-신뢰도와의-연결) | 04_vla.md |
| [변형체의 task-conditioned 탐색 — GAP-DE1/DE2](#변형체의-task-conditioned-탐색--gap-de1de2) | 04_vla.md |
| [반응형 navigation의 계획 변경 — GAP-P4](#반응형-navigation의-계획-변경--gap-p4) | 04_vla.md |
| [숨은 시연 정보·coverage 연결 — GAP-CF1/CF2](#숨은-시연-정보coverage-연결--gap-cf1cf2) | 04_vla.md |
| [단일 VLA 내부의 RL·가치 표현 공동 학습 — GAP-UNIFIED](#단일-vla-내부의-rl가치-표현-공동-학습--gap-unified) | 04_vla.md |
| [Ψ₀의 학습·제어 경계 — 2026-11-16에서 남은 질문](#ψ₀의-학습제어-경계--2026-11-16에서-남은-질문) | 04_vla.md |

## 04_vla.md 열린 질문에서 옮긴 서술

### 물체 자세·3D 추정을 단일 VLA의 행동에 연결하는 조건 — 2026-11-17

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--물체-자세3d-추정을-단일-vla의-행동에-연결하는-조건--2026-11-17)로 옮겼다.

**CURATION-HYPOTHESIS.** [Pose-VLA](https://roboticsproceedings.org/rss22/p145.html)의 pose pretraining과 [SaPaVe](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_SaPaVe_Towards_Active_Perception_and_Manipulation_in_Vision-Language_Action_Models_CVPR_2026_paper.html)의 카메라/조작 공동 학습 이후, pose token 추가나 통합 architecture만으로 새 기여를 주장하지 않는다. 여러 pose 가설의 행동 양립성, 입력 geometry 오류의 방향별 조작 영향을 두 초기 질문으로 나눴다. [3D track의 직접 선행과 질문](./07_perception_gaps.md#pose-reconstruction-2026) 및 [후보 index](../../../02_research/00_topics/README.md)를 따른다. RL은 해당 학습에 필요할 때 선택하며, pipeline 연결·배포 시 단일 정책·같은 가중치의 공동 갱신을 구별한다. 효과/신규성은 미확립이다.

**2026-11-18 등록 연결 / CURATION-HYPOTHESIS.** [Pose-VLA](../../2026/RSS/2026_RSS_Universal-Pose-Pretraining-for-Generalizable-Vision-Langua/01_overview.md)는 pose/trajectory pretraining, [GeoPredict](../../2026/CVPR/2026_CVPR_GeoPredict-Leveraging-Predictive-Kinematics-and-3D-Gaussia/01_overview.md)는 훈련 시 3D geometry supervision, [ReconVLA](../../2026/AAAI/2026_AAAI_ReconVLA-Reconstructive-Vision-Language-Action-Model-as-Ef/01_overview.md)는 2D target-region 재구성으로 구별한다. ReconVLA를 3D reconstruction 방법으로 분류하지 않는다. [Robo3R](../../2026/RSS/2026_RSS_Robo3R-Enhancing-Robotic-Manipulation-with-Accurate-Feed-F/01_overview.md)의 robot-frame geometry와 [GAP](../../2026/CVPR/2026_CVPR_Action-Geometry-Prediction-with-3D-Geometric-Prior-for-Bim/01_overview.md)의 미래 action/geometry 공동 예측을 비교하되 geometry supervision 자체를 새 기여로 주장하지 않는다. [REG-R17](../../work/REGISTRY.md#reg-r18)의 paper-note는 abstract/project 확인이며 연구 후보의 효과·정독 상태는 승격하지 않았다.

**REG-R18 등록 연결 / CURATION-HYPOTHESIS:** [EDI](../../2026/arXiv/2026_arXiv_Estimate-Don-t-Imitate-Reusing-Differentiable-State-Based/01_overview.md) · [Geometry Impact(ECCV2026)](../../2026/ECCV/2026_ECCV_Understanding-the-Impact-of-Geometric-Foundation-Models-on/01_overview.md) · [PRISM Precision Forcing](../../2026/arXiv/2026_arXiv_PRISM-Precision-Forcing-for-Generalist-Vision-Language-Act/01_overview.md)를 직접 비교로 추가했다. Action-consistency 추정·geometry 결합 분석·정밀도 supervision 이후 남는 질문을 비교하며 사용자 정독이나 효과를 승격하지 않는다.

### 같은 목표의 환경별 RL 적응을 단일 정책에 통합할 수 있는가 — 2026-11-17

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--같은-목표의-환경별-rl-적응을-단일-정책에-통합할-수-있는가--2026-11-17)로 옮겼다.

[MergeVLA](https://mergevla.github.io/)와 [PolicyWeave](https://arxiv.org/html/2609.33125v1) 이후 일반 VLA 전문가 병합, RL 후학습 이득 통합은 새 기여가 아니다. 남을 수 있는 질문은 같은 embodiment·task·action interface에서 시각/물리 환경별 RL 갱신을 합쳐 미관측 요인 조합에 일반화하는 조건이다. 표준 static merge·context 선택·공동 RL·전문가 증류보다 중요한 차이가 있는지 미확인이다. LANGRET의 지시별 행동 보존이나 폐기 VRL의 residual 재사용과 구별한다. [후보 카드·직접 선행·비용](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/NEW_FIELD_SCOUT_2026-11-17.md#merge).

<a id="foundation-frontier-2026"></a>
### 새 직접 선행의 학습 대상과 배포 구조

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--새-직접-선행의-학습-대상과-배포-구조)로 옮겼다.

**2026-11-12 / 초록 기반 CURATION-HYPOTHESIS.** [REG-R15](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/FOUNDATION_FRONTIER_SUPPLEMENT_2026-11-12.md)에서 추가한 논문을 아래처럼 구분한다. 통합 architecture, 배포 시 한 정책, 같은 가중치의 RL 갱신은 별도 속성이다.

| 논문 | 확인한 범위 | 현재 질문에 필요한 후속 대조 |
|---|---|---|
| [WCM](https://arxiv.org/abs/2607.29613), arXiv 2026 | 미래 latent와 value를 함께 학습하는 시간 정보를 가진 critic으로 VLA RL을 지원 | UNIFIED의 actor/critic 공유 가중치·gradient routing·history 접근이 실제로 같은가? 보조 world-model loss 자체를 새 기여로 제안하지 않음 |
| [RoboAlign](https://arxiv.org/abs/2603.21341), arXiv 2026 | MLLM의 action-aligned reasoning을 RL로 학습하고 diffusion action head를 학습하는 구성 | Token reasoning의 RL과 실제 action expert의 RL 갱신 대상을 구분. 지시별 robot behavior 보존과 동일 평가인지 본문 대조 필요 |
| [STARE-VLA](https://arxiv.org/abs/2512.05107), arXiv 2025 | Stage-aware preference/interaction을 활용한 점진적 후학습 | Stage supervision·privileged 정보·추가 interaction 비용과 reward shaping을 통제한 비교 필요 |
| [Real-Time EXPO-FT](https://arxiv.org/abs/2609.18207), arXiv 2026 | 느린 VLA와 빠른 action editor를 잇는 실시간 RL 구성 | 단일 정책 내부 학습과 다른 배포 구조. Latency·feedback 성능의 강한 대안으로 남김 |
| [AC2-VLA](https://ijcai.org/proceedings/2026/228), IJCAI 2026 | Action context에 따른 adaptive computation과 self-distillation | RL 없이 계산을 줄이는 대안과 동일 control clock·관측 age·wall-clock 비용을 비교 |
| [Act2Goal](https://www.roboticsproceedings.org/rss22/p015.html), RSS 2026 | World model에서 visual-goal policy를 만들고 hindsight 적응을 수행 | Visual goal을 language instruction과 혼동하지 않음. Hindsight 적응을 reward-based RL로 자동 분류하지 않음 |

신규성 또는 P1 학습 비교를 주장하기 전 해당 주제와 직접 겹치는 본문·공개 구현을 대조한다. 새 초록 등록만으로 기여의 중복/비중복이나 정책 효과를 확정하지 않는다.

### 단일 VLA의 RL 이득과 대안 설명 — 2026-11-08

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--단일-vla의-rl-이득과-대안-설명--2026-11-08)로 옮겼다.

**CURATION-HYPOTHESIS / abstract 기반 보완.** [SRPO](https://openaccess.thecvf.com/content/CVPR2026/html/Fei_SRPO_Self-Referential_Policy_Optimization_for_Vision-Language-Action_Models_CVPR_2026_paper.html)·[EvoVLA](https://link.springer.com/chapter/10.1007/978-3-032-37023-5_14)의 보상 설계와 [CoVer](https://arxiv.org/abs/2602.12281)의 추론 검증을 함께 대조한다. 같은 rollout·감독·총 계산량에서 정책 가중치 갱신의 이득이 보상 정제나 행동 후보 선택으로 설명되는지가 질문이다. [MM-ACT](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_MM-ACT_Learn_from_Multimodal_Parallel_Generation_to_Act_CVPR_2026_paper.html)와 [LDA-1B](https://roboticsproceedings.org/rss22/p210.html)의 통합 생성/표현을 통합 RL objective의 검증으로 해석하지 않는다.

[Contrast Sets](https://proceedings.mlr.press/v270/anwar25a.html)·[ICBench/IGAR](https://link.springer.com/chapter/10.1007/978-3-032-37152-2_3)를 사용하면 정상 지시 성공과 모순 지시에서의 잘못된 실행을 분리할 수 있다. 무조건 정지와 inference attention 보정도 대안이다. 평균 성공 향상이 언어 grounding 향상이라는 주장을 곧바로 지지하지는 않는다. 새 44편의 노트·분류·버전 경계는 [REG-R12](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/TOP_TIER_SUPPLEMENT_2026-11-08.md)에 연결했다.

<a id="gap-hindsight-transfer"></a>

### Hindsight 목표

보조 목표의 성공과 원 지시에서의 전이 성능을 각각 측정한다. [검토 결과](../../../02_research/00_topics/RESULTS.md#hindsight_transfer)

### 기존 후보와 함께 심사한 VLA + RL 질문

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--기존-후보와-함께-심사한-vla--rl-질문)로 옮겼다.

<a id="gap-feedback-2026"></a>

BAS-VLA는 과제에 무관한 변화에 대한 불변성과 의미가 바뀌었을 때의 반응을 이미 평가했다. 공개 RL·SFT 비교에는 데이터와 정규화 방식의 차이도 있다. 선별한 WidowX 시연에서 당근을 옮겼을 때 최신 영상의 효과는 시연에 따라 달랐다. 후속 비교에는 같은 비용으로 최신 영상을 쓰거나 기다리는 대조가 필요하다. [BAS-VLA](https://arxiv.org/html/2609.23650v1) · [시연별 결과와 재개 조건](../../../02_research/00_topics/RESULTS.md#visual-feedback)

<a id="gap-crossplay-2026"></a>

**독립 팀원의 협력 일반화는 문헌 질문으로 보존했다.** 협력 정책을 비교하려면 각 로봇의 행동 능력과 정보 접근 조건을 맞춰야 한다. [당시 탐색](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_RL_NEW_GAP_SCAN_2026-11-05.md#cross-play)

<a id="gap-vla-rl-2026-11"></a>

### Residual 재사용

기본 정책이 바뀌면 같은 자료의 모방·gain·warm-start를 비교한다. [검토 결과](../../../02_research/00_topics/RESULTS.md#vla_residual_update)

<a id="gap-action-codec-2026"></a>

### 행동 토큰화

복원 오차와 하위 제어기의 실행 결과를 구별한다. [검토 결과](../../../02_research/00_topics/RESULTS.md#action_tokenization)

### 2026 문헌 보완: 검색·기억·언어·제어의 구분

[RICL](../../2025/CoRL/2025_CoRL_RICL-Adding-In-Context-Adaptability-to-Pre-Trained-Vision/01_overview.md)의 외부 시연 적응과 [MemER](../../2026/ICLR/2026_ICLR_Scaling-up-Memory-for-Robotic-Control-via-Experience-Retri/01_overview.md)의 episode 기억을 구분한다. [LIBERO-X](../../2026/RSS/2026_RSS_LIBERO-X-Robustness-Litmus-for-Vision-Language-Action-Mode/01_overview.md)는 복합 shift 평가, [Residual Semantic Steering](../../2026/ACL/2026_ACL_Stable-Language-Guidance-for-VisionLanguageAction-Models/01_overview.md)는 같은 의미의 언어 표현 민감성, [Legato](../../2026/RSS/2026_RSS_Learning-Native-Continuation-for-Action-Chunking-Flow-Poli/01_overview.md)는 action chunk의 제어 연속성을 비교할 NEXT 기준이다. [LILAC](../../2026/RA-L/2026_RA-L_LILAC-Language-Conditioned-Object-Centric-Optical-Flow-for/01_overview.md)은 개방루프 motion representation을 찾을 때 쓰는 REFERENCE다. 이 연결은 abstract/project 기반 curation이며 새 정독 결과가 아니다.

같은 target support·지시·control budget을 유지한 시연 bank 개입에서도 차이가 남는지 묻되, [Dejavu](../../2026/CVPR/2026_CVPR_Dejavu-Towards-Experience-Feedback-Learning-for-Embodied-I/01_overview.md)의 경험 bank + 학습된 residual을 신규 조합으로 재주장하지 않는다. 검색 결과·지시 표현·action queue가 각각 달라지는 효과를 분리해야 한다.

<a id="gap-retrieval-library-2026"></a>

### 시연 검색

검색 자료의 동일성, 시연 성공, 평가 독립성을 따로 확인한다. [검토 결과](../../../02_research/00_topics/RESULTS.md#context_retrieval)

<a id="gap-object-set-2026"></a>

### 물체 집합 선택

수량 오류의 참조, 진행 추적, 실행 능력을 구별한다. [검토 결과](../../../02_research/00_topics/RESULTS.md#object_set)

<a id="gap-instruction-revision-2026"></a>

### 지시 실행 가능성과 관측에 따른 행동 선택

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--지시-실행-가능성과-관측에-따른-행동-선택)로 옮겼다.

ReSteer는 상태별 지시 전환의 실행 가능성, Causeway는 변경한 과제의 상태 접근 가능성을 다룬다. 이들은 현재 원장에 등록한 비교 대상이며, 이번 서랍 진단에서 최신 직접 선행 대비 차별성을 새로 확정한 것은 아니다. [ReSteer](../../2026/RSS/2026_RSS_ReSteer-Quantifying-and-Refining-the-Steerability-of-Multi/01_overview.md) · [Causeway](../../2026/arXiv/2026_arXiv_Causeway-Restoring-Task-Accessibility-for-Instruction-Swit/01_overview.md)

서랍 진단은 관측이 행동을 바꾸며 실패 전체가 물리적 수납 불가능 때문은 아니라는 사례를 남겼다. 수치와 경로별 예외는 [최종 결과](../../../02_research/00_topics/t01/01_contents/README.md)에 모았다.

| 다른 연구에도 적용할 구분 | 주장을 위해 필요한 비교 |
|---|---|
| 첫 명령의 변화와 과제 성과 | 첫 접촉·최종 수납·지지·해제를 각각 측정한다. |
| 선택한 행동과 물리적 실행 가능성 | 같은 명령을 대응하는 물리 상태에서 재생하되, 성공 사례와 실패의 해석 범위를 구분한다. |
| 관측 이력과 정책 내부 기억 | 이전 행동으로 달라진 자세·이후 영상과 기억 자체를 분리한다. |
| 영상 내용 변경과 관측 비용 절감 | 실제 센서·추론·동작 예산을 측정한다. |

같은 합계 성능은 개별 성공의 보존을 보장하지 않으며, 같은 명령의 반복 재현은 독립 정책·과제로의 일반화 증거가 아니다. [판정과 재개 조건](../../../02_research/00_topics/RESULTS.md#drawer-diagnostic)

<a id="gap-selective-observation-2026"></a>

### C1 재탐색 — 추가 관측을 언제 생략할 수 있는가?

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--c1-재탐색--추가-관측을-언제-생략할-수-있는가)로 옮겼다.

- **질문과 활용 — 연구자 해석:** 같은 frozen VLA와 전체 물리 시간 예산에서 **look 이전 정보만 사용하는 단순 규칙**으로 성공률을 허용 범위 안에서 유지하면서 관측 동작·시간을 줄일 수 있는가? 초기 시야·시작 자세에 따라 immediate/always-look 중 하나가 충분한 범위도 답이다. RL·새 selector나 사전 양/음 교차는 탐색 요건이 아니다.
- **선행의 경계:** ActiveAlign의 adaptation과 EyeRobot의 co-training을 frozen 정책의 관측 선택 이득으로 옮기지 않는다. EyeRobot의 가상 fixation과 물리 카메라 이동도 구분한다. RESCUE가 제공하는 개입 비용 평가에 look branch만 붙여 새 방법으로 주장하지 않는다. 정확한 비교·시간 단위는 [근거 표](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/C1_OBSERVATION_COST_REVIEW_2026-10-28.md#1-실제-비교된-관측정렬비용)를 따른다.
- **작은 비교:** 같은 checkpoint의 immediate / always physical look / 초기 visibility·confidence gate. Gate tuning과 평가 scene을 분리하고 전체 시간·실패·timeout을 센다. Adapted/unadapted는 각 정책 안에서 비교한다. Wait/pose-matched 대조는 시간·정보·자세의 원인을 구분할 때 추가하며 전체 효과를 보는 탐색의 사전 완료 요건으로 만들지 않는다.
- **후속 주장 기준:** 장면 단위 paired 결과·전체 budget·실패를 포함한 비용과 불확실성이 필요하다. 성공 보존의 허용치는 후속 확인 전에 정하고 비유의성만으로 동등성을 주장하지 않는다. 현재는 비교 초안이며 native packet·효과 결과가 아니다.

<a id="gap-termination-2026"></a>

### GAP-TERM — 자율 종료 조건에 따른 정책 선택

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--gap-term--자율-종료-조건에-따른-정책-선택)로 옮겼다.

**2026-10-28 GAP-TERM-E1 DONE; 평가·실증 질문 유지·구체화.** [비교 결과](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_TERMINATION_COMPARISON_2026-10-28.md), [source ledger](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/sources/vla_termination_comparison_2026-10-28.json). 기존 감사를 재사용하고 3편의 지정 구간을 재확인했다. 실제 정책 선택 변화·안정성·신규성·독립 논문 가치는 미확인이다.

- **질문과 활용 — 연구자 해석:** 최초 목표 달성으로 고른 VLA가 공통의 간단한 종료 규칙에서도 좋은 선택인가? 선택이 안정적인 범위 또는 달라질 때의 배포 손실을 조사한다. 순위 역전·새 종료기·사전 원인 기제·baseline 실패를 탐색 입장 조건으로 두지 않는다.
- **비교 축:** First-hit는 채점 기준, fixed-horizon continuation은 실행 방식이다. 같은 완전한 기록으로 최초 달성·끝 상태를 모두 채점할 수 있다. 신호 정확도와 실제 stop-controller 전환 뒤의 결과는 별도다. [실행/채점 표와 확인된 항목](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_TERMINATION_COMPARISON_2026-10-28.md#1-먼저-실행-방식과-채점-기준을-분리한다)을 따른다.
- **직접 선행의 경계:** Echo의 신호 평가, SEES Appendix B의 oracle-controlled 감사, SparkVLA의 subtask Stop을 같은 자율 종료 결과로 합치지 않는다. Echo 논문과 고정 code revision의 continuation 차이도 보존한다. P12의 fixed-horizon·achievement/terminal 구별은 기존 선행이며 **본문 범위 미확인**이다. P12 status는 2026-10-27 확인 당시 under review로만 기록하고 이번에는 재접근하지 않았다.
- **최소 비교:** 두 frozen action policy × fixed deadline/공통 detector/서로 다른 관측 query의 연속 확인. **Native stop은 실제 존재할 때 추가하며 필수가 아니다.** 같은 task goal·종료 controller·관측 구간·전체 물리 예산을 사용하고 정책 선택/threshold 조정과 held-out 평가 scene을 분리한다. 현재는 prose 초안이며 실행 packet이 아니다.
- **주장 기준:** 정지 후 물리 trace 없이 continuation을 잘라 자율 완료율을 만들지 않는다. 유지/release 요구 추가는 별도 deployment 계약이다. 같은 입력/action을 유지하지 못하면 종료기만의 효과로 귀속하지 않는다. 안정성은 실용 허용치와 불확실성으로 판단하며 비유의성만으로 동등성을 주장하지 않는다.

| 질문 | 구별할 예측 | 최소 대조·중단 조건 | 근거/판정 |
|---|---|---|---|
| E2 시간/feedback | 같은 reference 물리 시간·sensor age·controller·compute에서 기존 방법과 구별되는 조건부 예측이 있는가? | RTR controller mode·AAC 실행 길이·A2C2 delay/horizon 분리를 반영한다. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-22_e2_buildup/CLAIM_CONTRACT.md) |
| D1 관측 보정 | 같은 task에서 보정이 필요한 오류와 보정하면 손해인 실제 변화가 가용 cue로 구별되는가? | Task별 reference·causal 재보정·restoration/residual을 대조한다. 지정 pi05_libero는 state-value 경로가 없어 제외했고 OFT Goal utility는 미검증이다. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-21_d1_buildup/NONEXPERIMENTAL_REVIEW.md) |
| D3 목표 변경 | 실제 비가역 사건 전후에 가능한 새 목표와 불가능한 새 목표를 동일 실행 능력에서 구분하는가? | Raw/annotation filename 연결은 RGB/event 정렬·continuation competence가 아니다. R1 gate NOT_MET를 유지하며 predicate baseline 이후의 현상만 남긴다. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-22_d3_buildup/R1_REVIEW.md) |
| E1 로봇 간 보존 | 정상 pose/time 정렬 이후 effect 정보의 추가 가치가 있는가? | 공통 task ID 59개는 matched independent episode가 아니다. 두 로봇의 source episode join·scene/command/time·native 평가가 먼저 필요하다. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-22_e1_buildup/R1_REVIEW.md) |
| Long-horizon/navigation | Memory·skill library·world model이 같은 history·latency·controller 예산에서 서로 다른 failure를 줄이는가? | Streaming context, collision/social cost와 manipulation contact outcome을 구분한다. Proprietary/open model의 data·sensor·compute 차이를 남긴다. | 기존 track 비교의 연구자 질문; native 효과 미검증 |

<a id="gap-data-2026"></a>
### GAP-DATA — 언어·행동 supervision을 언제 어떻게 보완할 것인가

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--gap-data--언어행동-supervision을-언제-어떻게-보완할-것인가)로 옮겼다.

- 남겨 둘 좁은 질문: **새 rollout을 대량 수집하기 전에, 기존 데이터의 재주석·유효한 대안 행동 생성·새 물리 시연 중 어느 보완에 예산을 써야 할지 예측할 수 있는가?**
- 목표 outcome은 단순 grounding 점수가 아니라 비용을 포함한 보완 선택의 이득이다. 언어 다양성·scene-conditioned action support·물리적으로 유효한 대안의 유무를 분리해야 한다.

**이미 답한 부분.** [LangGap §III–V](https://arxiv.org/html/2603.00592v1)는 언어 의존성의 평가와 데이터 보완을, [CAST §III–IV](https://arxiv.org/html/2508.13446v1)는 navigation의 atomic policy를 이용한 반사실 instruction/action label 생성을 다룬다. [CounterAlign §3.1–3.3](https://arxiv.org/html/2608.21740v1)은 joint relabeling의 불확실성과 critic용 instruction relabeling을 구별한다. [CIG의 NeurIPS 2026 공식 abstract](https://neurips.cc/virtual/2026/poster/152584)도 instruction grounding 학습을 직접 다룬다. “언어를 더 잘 사용하게 한다”는 표현만으로 차별화되지 않는다.

특히 [ECT §5.3·Appendix K](https://arxiv.org/html/2609.39971v1)는 기존 CALVIN counterpart 활용, 새로 구성한 유효 행동, 고정 시연 예산의 실제 로봇 비교를 이미 보고한다. **“없는 행동 대안을 수집하고, 있는 대안은 재사용한다”는 초기 구상과 강하게 충돌한다.** 동일 논문의 paired loss도 여러 요인을 함께 바꾸며 일반 contact/mobile/navigation까지 입증하지는 않지만, 그 한계를 다른 환경에 옮기는 것만으로 신규성이 생기지 않는다. ECT는 2026-09-30 preprint이며 채택 논문으로 표시하지 않는다.

[DataMIL](https://proceedings.iclr.cc/paper_files/paper/2026/hash/033d9e8dbbbc0ad90e59222cf1db0fc2-Abstract-Conference.html)은 policy-aware data selection, [RSS 2024 compositional collection](https://roboticsproceedings.org/rss20/p013.html)은 데이터 수집 설계, [RADAR](https://radar-analysis.github.io/)는 training-data-aware 실패 분석의 직접 선행이다. 따라서 남을 수 있는 것은 이들을 넘어 **보완 전에 측정한 정보가 보완 종류의 상대 이득을 예측하는가**라는 조건부 질문이다. 이번 조사만으로 그 공백의 존재를 확정하지 않았다.

**비교가 필요하다면:** 같은 robot·기본 policy·원 데이터에서 factual reannotation, counterfactual instruction supervision, action-valid synthetic alternatives, 새 실제 demonstration을 분리한다. 틀린 action에 기존 next-state를 붙이지 않는다. 동일 episode 수뿐 아니라 사람 annotation 시간·로봇 점유 시간·생성 모델 비용·추가 training compute를 기록한다. 이미 사용한 scene/instruction 조합과 분리한 평가에서, 단순 coverage rule·DataMIL류 선택·ECT류 활용보다 보완 선택이 나아지는지를 봐야 한다. 이 설계와 예산은 아직 실행 계약이 아니다.

**기각 조건:** 기존 논문의 규칙만으로 어떤 보완이 이길지 설명되거나, 새로운 예측 없이 네 데이터 recipe를 비교하는 benchmark만 남으면 독립 연구로 채택하지 않는다. 미확인 직접 선행인 CIG full text, 최신 CAST version, 관련 active data collection·annotation allocation 연구가 해소되기 전에는 신규성 주장을 하지 않는다.

우선 단일 robot의 scene–instruction–action 관계에 한정한다. [전체 검색·제외 기록](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_GAP_SCOUT_2026-10-23.md).

### 넓은 주제로 다시 제안하지 않을 범위 — 2026-10-23

| 넓은 구상 | 직접 선행과 이번 판단 |
|---|---|
| VLA가 언어를 무시하는 현상을 처음 진단 | LangGap·CIG·[CofactVLA](https://neurips.cc/virtual/2026/poster/153110)·[Not All Features](https://neurips.cc/virtual/2026/poster/148883)·ECT가 서로 다른 원인과 개입을 다룬다. 모델별 설명의 차이부터 확인한다. |
| Atomic skill을 연결하고 handoff state를 보완 | [RoboCombine 공식 abstract](https://neurips.cc/virtual/2026/poster/139255)가 시작 상태 support를 직접 다룬다. [MoTo](https://proceedings.mlr.press/v305/wu25c.html)의 interaction-aware docking과 기존 D2도 함께 비교해야 한다. |
| 텍스트 reasoning을 action의 완전한 설명으로 사용 | [Say the Same, Act Differently](https://neurips.cc/virtual/2026/poster/154708)가 직접 반례를 다룬다. Abstract 확인이며 세부 mechanism·범위는 본문 대조 전이다. |
| 실패 데이터로 학습·VLM 능력 보존 | [AFIL](https://neurips.cc/virtual/2026/poster/155737)·[representation-centric pretraining](https://neurips.cc/virtual/2026/poster/155956), registry의 VLM2VLA/LAP가 직접 비교 대상이다. |

NeurIPS 2026 링크는 공식 program/poster에 공개된 abstract를 확인한 것이다. 출판 proceedings·코드 재현까지 확인한 것으로 올리지 않는다. 모든 방향이 해결됐다는 뜻이 아니라 위 **넓은 주장 자체를 신규 기여로 쓰지 않는다**는 판단이다.

### VLA 공백 후보의 추가 대조 — 2026-10-23 GAP-V2

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--vla-공백-후보의-추가-대조--2026-10-23-gap-v2)로 옮겼다.

[통합 조사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/INTEGRATED_GAP_REVIEW_2026-10-23.md)는 2024–2026 기반과 최근 직접 선행 30건을 확인/재확인했다. 아래 세 질문과 [접촉 정보의 필요 조건](./03_manipulation_gaps.md#gap-contact-2026)을 VLA의 네 축으로 비교한다. 모두 `CURATION-HYPOTHESIS`다. 논문의 존재로 분야를 닫지 않되, 이미 답한 질문을 신규 기여로 반복하지 않는다.

<a id="gap-latent-2026"></a>
### GAP-LATENT — 영상에서 배운 행동 표현의 이득은 어떤 물리 조건까지 전달되는가?

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--gap-latent--영상에서-배운-행동-표현의-이득은-어떤-물리-조건까지-전달되는가)로 옮겼다.

- [직접 비교·비교 계약](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/LATENT_ACTION_REVIEW_2026-10-23.md)과 [source/code ledger](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/sources/latent_action_review_2026-10-23.json)에 6편 지정 본문/부록, registry 기반 2편, GitHub 4개 revision·HF 4개 목록의 확인 범위를 남겼다. 학습 착수나 신규성 입증이 아니다.
- **기반/알려진 답:** [HRP, RSS 2024](https://www.roboticsproceedings.org/rss20/p068.html)는 human-video affordance를, [LAPA, ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/45d74e190008c7bff2845ffc8e3facd3-Abstract-Conference.html)와 [UniVLA, RSS 2025](https://www.roboticsproceedings.org/rss21/p014.html)는 영상 기반 행동 표현을 로봇 학습에 연결한다. [ViPRA, ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/707e34efcabd2b9375f7a64019600aa8-Abstract-Conference.html)는 미래 영상/latent action과 robot-specific decoder를 함께 다룬다. 따라서 “사람 영상으로 VLA 사전학습”은 공백이 아니다.
- **강한 직접 충돌:** [LAOM, ICML 2025](https://proceedings.mlr.press/v267/nikulin25a.html)는 distractor와 supervision을, [VILA, CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Jeong_Learning_to_Act_Robustly_with_View-Invariant_Latent_Actions_CVPR_2026_paper.html)는 action label 기반 view alignment를 다룬다. [VLM task-centric latent actions](https://arxiv.org/abs/2601.22714)는 distractor 제거를, [What Matters for Latent Actions](https://arxiv.org/abs/2608.19613)는 design·proxy metric 비교를 이미 제시한다. 뒤 두 편은 이번 확인 범위에서 preprint다. “nuisance 제거”, “좋은 latent metric 만들기” 자체도 신규 주장으로 쓰지 않는다.
- **추가 직접 충돌:** [Action-Similarity Transfer v1, 2026-09 preprint](https://arxiv.org/html/2609.19846v1)는 같은 labels의 regression/similarity, decoder label budget, π₀/작은 정책을 비교한다. 새 UR5에서 기록 latent의 decoded replay와 frozen policy의 closed-loop 실패도 분리했다. 따라서 “label을 초기에 쓴다”, “decoder가 좋아도 policy는 실패한다”는 발견만으로 새 주제가 되지 않는다. 보조 loss만 labels를 줄인 설정과 전체 pipeline 절감을 구분한다.
- **본문·code로 보정한 해석:** LAOM의 decoder는 예측 latent를 사용하고 `obs_emb` 인자를 실제로 읽지 않는다. VILA의 view alignment는 action supervision을 사용한다. ViPRA FM adaptation은 backbone도 학습하며 공개 기본 continuous sampler는 explicit latent token 생성 없이 action을 출력한다. What Matters의 LIBERO-Plus 영상은 Stage I/II에 포함되므로 Stage-III zero-shot을 전체 미노출로 쓰지 않는다. VILA의 세부 비교는 arXiv v1 기준이며 CVF 최종 supplement의 추가 VLA baseline은 검색 색인까지만 확인했다. [근거·버전 경계](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/LATENT_ACTION_REVIEW_2026-10-23.md)
- **남겨 둘 질문 — 연구자 해석:** 관측 가능한 물리 응답 변화에서 같은 target labels를 **decoder에만 사용할지 representation까지 조정할지** 사전에 예측할 수 있는가? Controller/normalizer 보정만 필요한 변화와 제어 정보가 표현에서 사라진 경우를 구별해야 한다. 단순 friction 축 추가나 사후 실패 설명으로는 부족하다. 현재 그 예측이 갈리는 구체적인 사례는 미확보다.
- **최소 대조:** 같은 robot/task/video pool·policy 입력·latent width·head와 label ID 합집합으로 frozen representation+decoder 대 representation supervision+decoder를 비교한다. Direct BC, supervised IDM, pretrained visual encoder, 단순 normalization/controller 보정과 공통 history/proprio baseline을 포함한다. Teacher latent probe·predicted command·closed-loop success를 구분하고 총 compute·target interaction 비용 및 source 성능 보존을 함께 보고한다. [계약 초안](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/LATENT_ACTION_REVIEW_2026-10-23.md#6-남길-수-있는-질문과-반증-계약-초안)
- **기각/축소:** 단순 보정·추가 데이터·head 용량·compute가 차이를 설명하거나, teacher probe에서만 이득이 있거나, 이미 알려진 decoder bottleneck을 반복하면 독립 방법 주장을 중단한다. 픽셀로 식별 불가능한 문제를 다시 보이는 것으로 충분하지 않다.

<a id="gap-memory-2026"></a>
### GAP-MEMORY — 필요한 기억과 실행 능력 부족을 분리한 평가가 남는가?

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--gap-memory--필요한-기억과-실행-능력-부족을-분리한-평가가-남는가)로 옮겼다.

- **알려진 답:** [MemoryVLA, ICLR 2026](https://openreview.net/pdf?id=54U3XHf7qq)는 memory-conditioned action을, [RoboMME, ICML 2026](https://proceedings.mlr.press/v306/dai26c.html)는 memory 유형과 integration 방식의 체계적 비교를 다룬다. 최신 [MIKASA-Robo-VLA](https://arxiv.org/html/2610.00604v1)의 §5.3–5.4는 긴 task의 결과에 open-loop chunking과 memory-type 구성이 함께 영향을 준다고 명시한다. VLA 확장 preprint를 앞선 ICLR RL benchmark와 혼동하지 않는다.
- **더 강한 충돌:** [Beyond Success Rate §3.2·Appendix K](https://arxiv.org/html/2610.23372v1)는 기억 내용에 대한 개입, reader 도달 확인, decision/execution 분리를 직접 다룬다. 따라서 “기억을 지우거나 바꾸어 진짜 쓰는지 평가”도 현재 신규 기여로 채택하지 않는다. 이 preprint의 실험을 우리가 재현한 것은 아니다.
- **남겨 둘 질문 — 연구자 해석:** 동일 hidden cue와 task에서 retention interval·memory type·실행 chunk를 독립적으로 바꿨을 때, 어떤 memory 설계의 이득이 남는가? Oracle cue를 줘도 실패하는 task를 memory 실패로 세지 않는 검증이 필요하다. 현재는 선행 protocol을 적용하는 평가 연구 후보이며 독립 contribution은 미확보다.
- **최소 대조/반증:** reactive control, oracle-memory control, cue/history leakage 검사와 동일 sensor age·latency·controller를 둔다. Decision correctness와 closed-loop success를 따로 측정하고, chunk 길이를 줄인 단순 baseline으로 차이가 사라지면 memory 방법 주장을 기각한다. Intervention의 OOD artifact와 실제 사실 변경 효과도 분리해야 한다. 기존 protocol의 그대로인 재구현만 남으면 재현 과제로 축소한다.

<a id="gap-retention-2026"></a>

### GAP-RETENTION — 올바른 replay로도 남는 지속학습 문제가 있는가?

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--gap-retention--올바른-replay로도-남는-지속학습-문제가-있는가)로 옮겼다.

- **본문 대조로 수정한 판단:** [ICML 2026의 forgetting 저항성 연구](https://proceedings.mlr.press/v306/liu26bu.html)는 pretraining과 단순 replay의 효과를 보고한다. [실제 로봇 continual-learning 연구 §5–6](https://arxiv.org/html/2605.26820v1) 역시 replay 빈도와 action normalization을 맞추면 큰 망각을 상당 부분 완화한다. **두 제목을 보고 “시뮬레이션에서는 보존되지만 현실에서는 실패한다”는 대립을 만들면 안 된다.** 후자의 current-task update 수 고정은 replay 추가에 따른 총 연산 증가를 동반한다.
- **이미 연구된 세부 원인:** [PHASER §2·Appendix J](https://arxiv.org/html/2606.03598v1)는 짧은 행동 phase의 replay 부족과 task 간 간섭을 직접 다룬다. Phase-aware sampling을 새 아이디어로 내세우지 않는다. [Actions as Language, ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7a0f8055c838df8e62329a76c7c6403d-Abstract-Conference.html)의 VLM 의미/VQA 보존은 과거 robot skill 보존과 별도 outcome이다.
- **남겨 둘 질문 — 연구자 해석:** 고정 **전체** memory bytes·학습 시간 아래 task stream과 phase 구성이 달라져도 올바르게 설정한 replay recipe가 유지되는가? 예산을 더 쓰기 전에 기존 recipe로 충분한 stream과 그렇지 않은 stream을 구별할 수 있는가? PHASER의 interference 분석과 같은 질문인지 먼저 확인해야 하며 현재 신규성은 미확보다.
- **최소 대조:** 동일 normalization, uniform/phase-aware replay, 같은 총 compute와 같은 new-task updates라는 두 예산 조건을 구분한다. Buffer 단위도 episode·transition·byte를 구별한다. Task별 획득 성능, retained success, forward/backward transfer를 함께 보고, 애초에 못 배운 task의 낮은 forgetting을 보존 성공으로 세지 않는다. Policy/seed/task-order 전체를 독립 표본처럼 부풀리지 않는다.

<a id="gap-instruction-retention-2026"></a>

### RL 후학습에서 지시별 행동 구분 능력의 보존 조건 — GAP-LANGRET

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--rl-후학습에서-지시별-행동-구분-능력의-보존-조건--gap-langret)로 옮겼다.

**11/12 초기 탐색 / CURATION-HYPOTHESIS.** [석사 연구용 공백 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_MASTERS_GAP_SCOUT_2026-11-12.md#instruction-retention)에서 다음 비실험 질문으로 선택했다. **동일 scene의 유효 목표 A/B를 수행하던 VLA를 A 중심으로 적응시킬 때, B의 보존은 학습 분포 KL·일반 replay로 설명되는가, 아니면 관측–목표 조합의 학습 범위를 별도로 봐야 하는가?** 단일 정책 내부 후학습을 대상으로 하고 물체 선택·놓기 성공을 측정한다.

[RL’s Razor, ICLR 2026](../../2026/ICLR/2026_ICLR_RL-s-Razor-Why-Online-Reinforcement-Learning-Forgets-Less/01_overview.md)는 RL의 보존 이점, [RL4VLA, NeurIPS 2025](https://proceedings.nips.cc/paper_files/paper/2025/hash/8c0fabe372177d2aded596be2d3b4544-Abstract-Conference.html)는 semantic generalization을 이미 보고한다. [DeLock](../../2026/arXiv/2026_arXiv_Breaking-Lock-In-Preserving-Steerability-under-Low-Data-VL/01_overview.md)·[LIBERO-CF/CAG](../../2026/CoRL/2026_CoRL_When-Vision-Overrides-Language-Evaluating-and-Mitigating-C/01_overview.md)도 후학습 lock-in과 다른 지시 수행을 직접 다룬다. 따라서 RL의 망각·언어 무시를 전제하지 않으며, 단순 대비쌍·KL/replay·추론 guidance를 신방법으로 주장하지 않는다.

새 과제 성공과 총비용을 맞춘 보존 비교, 적응 전 두 목표의 실제 능력, 잘못된 목표 선택과 motor failure의 분리가 필요하다. 초기 chunk가 같아도 최종 목표는 다를 수 있어 action distance만으로 실패를 판단하지 않는다. 강한 대안 이후에도 중요한 조건이 남는지는 미확인이다.

함께 본 [제어 간격 적응](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_MASTERS_GAP_SCOUT_2026-11-12.md#control-interval)은 [CAT](../../2026/ECCV/2026_ECCV_Trajectory-Level-Continuous-Action-Representation-for-Robo/01_overview.md)의 실제 시간 표현, RTC/RTR, [PTS](../../2026/arXiv/2026_arXiv_Same-Path-Less-Time-Training-Free-Fast-Execution-of-Vision/01_overview.md)의 학습 없는 실행 대안을 먼저 비교할 예비 질문이다. [실제 결과 기반 기억](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_MASTERS_GAP_SCOUT_2026-11-12.md#outcome-memory)은 [ActMem-VLA](../../2026/arXiv/2026_arXiv_ActMem-VLA-Action-History-Memory-with-Dual-Expert-Denoisin/01_overview.md)의 행동 이력과 [memory-clock](../../2026/arXiv/2026_arXiv_Is-Your-Robot-s-Memory-Just-a-Clock-Temporal-Shortcuts-in/01_overview.md)의 temporal-shortcut 진단·event index를 반영해 기존 SET/FEEDBACK 보완으로 남긴다. 이 등록은 새 실험이나 과거 gate 해제가 아니다.

### World-model 후보 선택과의 연결

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--world-model-후보-선택과의-연결)로 옮겼다.

[GAP-WM1 직접 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/WORLD_MODEL_SELECTION_REVIEW_2026-10-23.md)에서 Cosmos Policy의 계획·VeriVLA의 adaptive verifier를 확인했다. **WM으로 후보를 선택하거나 필요할 때 더 샘플링하는 일반 방법은 신규 주제로 채택하지 않는다.** 후보 수/분포 변경 후 평가 오류를 예측할 수 있는지는 조건부 진단 HOLD다. 고정 VLA와 외부 verifier, joint WAM, 고정 policy ranking은 서로 다른 비교 단위다. Canonical 질문·단순 baseline·동일 상태의 후보별 native outcome 재개 조건은 [GAP-WM](./05_safety_gaps.md#gap-wm-2026)에 모은다.

### 협업 도움 신뢰도와의 연결

[GAP-H1 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/HRI_HELP_RELIABILITY_REVIEW_2026-10-23.md)는 질문 선택·noisy help·partner adaptation의 직접 선행을 확인했다. 이 기능의 조합만으로 신규 VLA 방법을 주장하지 않는다. 도움을 이해하는 능력과 실제 skill 실행 능력을 구별하고, 질문 유형/상대 정보에 따른 응답 품질·시간이 고정 VLA의 행동 선택을 바꾸는지는 조건부 진단 HOLD로 남긴다. Canonical 가정·강한 대안·재개 조건은 [GAP-HRI](./01_control_gaps.md#gap-hri-2026)에 둔다. 공개 planner/skill interface 또는 diffusion-policy 실험을 native VLA 효과로 확대하지 않는다.

### 변형체의 task-conditioned 탐색 — GAP-DE1/DE2

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--변형체의-task-conditioned-탐색--gap-de1de2)로 옮겼다.

[GAP-DE1](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/DEFORMABLE_IDENTIFICATION_REVIEW_2026-10-24.md)은 물성 적응·task-oriented exploration의 직접 선행을 확인했다. PGND의 공개 text 경로는 segmentation이며 Make a Donut의 tool/subgoal planner도 native VLA와 구분한다. 지시가 실제 목표/제약과 필요한 probe를 바꾸는 task pair, oracle 정보에서의 정책 기본 능력이 확보되기 전 VLA 효과는 HOLD다. Canonical 질문은 [GAP-DEFORM](./03_manipulation_gaps.md#gap-deform-2026)이 소유한다.

### 반응형 navigation의 계획 변경 — GAP-P4

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--반응형-navigation의-계획-변경--gap-p4)로 옮겼다.

### 숨은 시연 정보·coverage 연결 — GAP-CF1/CF2

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--숨은-시연-정보coverage-연결--gap-cf1cf2)로 옮겼다.

[GAP-CF1 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/CAUSAL_INFORMATION_COVERAGE_REVIEW_2026-10-23.md)는 causal IL·연속 flow RL·CofactVLA와 학습용 cue를 쓰는 CIVIL의 직접 선행을 확인했다. CofactVLA 공개 구현은 task와 discretized robot state를 담은 text 전체를 counterfactual branch에서 가리므로, instruction-only 비교에서는 proprio를 보존해야 한다. Model 내부 개입을 환경의 hidden confounder 식별로 해석하지 않는다. 배포 정보를 고정한 조건부 수집 가치 진단은 REVISE/HOLD이며, canonical 질문·기각 조건은 [GAP-CAUSAL](./02_learning_gaps.md#gap-causal-2026)에 둔다.

<a id="gap-unified-vla-rl"></a>

### 단일 VLA 내부의 RL·가치 표현 공동 학습 — GAP-UNIFIED

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#vla--단일-vla-내부의-rl가치-표현-공동-학습--gap-unified)로 옮겼다.

2026-11-06 사용자 선호에 따라 [통합 모델 공백 검토](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/unified_vla_rl/%EB%82%B4%EC%9A%A9/README.md)를 추가했다. [NeurIPS 2025 RL4VLA](https://papers.nips.cc/paper_files/paper/2025/hash/8c0fabe372177d2aded596be2d3b4544-Abstract-Conference.html)는 shared actor–critic을, [ICML 2026 VLAC](https://proceedings.mlr.press/v306/zhang26if.html)는 action/progress의 통합 구조를 이미 다룬다. [ICLR 2025 representation study](https://proceedings.iclr.cc/paper_files/paper/2025/hash/57da66da25d0ce77e0129b246f358851-Abstract-Conference.html) 이후 일반 공유/분리 비교만으로 새 기여를 주장하지 않는다.

남길 질문은 **같은 관측에서도 언어가 행동을 바꾸어야 하는 조건에서 value loss가 공유 VLA 표현을 갱신하는 이득/손실이 달라지는가**다. Joint/detached-value/단순 loss 조정과 실제 목표 선택·task success를 대조한다. Shared backbone·단일 배포 정책·동일 가중치의 자기 보상은 서로 다르다. Source version, 공개 코드의 정적 경로 확인, 기존 FEEDBACK/VRL과의 차이, 후속 task/환경 계약은 위 주제 문서에 통합한다. Native 실행·효과는 미확인이고 사용자 reading status는 올리지 않았다.

VLAC **최종본 §4.7**은 reward·value·action logits의 PPO 사용을 명시하므로 이전 preprint의 모델 분리를 최종본에 전사하지 않는다. RL4VLA의 semantic/multi-object 평가도 이미 선행이다. 남는 질문은 목표별 행동에서 routing의 효과와 이를 설명하는 조건이다. 단일/다중 물체 차이를 언어의 순수한 효과로 쓰지 않으며, 단순 scale/optimizer·hidden history·수집 분포를 대조한다. 내부 설계 완료와 외부 응답 미수신·native 미실행·효과 미확인을 구분한다.

<a id="psi0-2026"></a>

## synthesis 본문에서 옮긴 열린 질문

### Ψ₀의 학습·제어 경계 — 2026-11-16에서 남은 질문

**Open question — 연구자 해석:** 고정 데이터·controller·물리 시간에서 VLA reward update가 지시별 행동 구별과 복구를 함께 개선하는가? 단순 unfreeze·데이터 선택·controller 차이로 설명되는 이득을 제외해야 한다. [구체적 평가 경계](../../2026/RSS/2026_RSS_An-Open-Foundation-Model-Towards-Universal-Humanoid-Loco-M/04_evaluation.md).
