# OpenVLA 인용 계보

기준 논문은 Moo Jin Kim·Karl Pertsch 등의 **OpenVLA: An Open-Source Vision-Language-Action Model**이다. `pr-0051`, CoRL 2024. VLM을 로봇 시연으로 미세조정해 한 시점의 관측과 지시에서 행동 토큰을 생성한다. 이후 연구에는 이 가중치를 바꾼 논문, 배포 때 출력만 재선택한 논문, 원본 성적을 평가표에 인용한 논문이 모두 있다. [공식 게재본](https://proceedings.mlr.press/v270/kim25c.html)

## 선행 → 기준 → 후속

```text
RT-2 · Octo · Diffusion Policy                   ┐ 로봇 정책 설계와 비교
Open X-Embodiment · DROID                       ├ 훈련 자료와 비교 로봇
Prismatic VLMs · DINOv2 · LoRA                  ┘ 시각언어 백본과 적응
                             ↓
                      OpenVLA (CoRL 2024)
  ├─ 행동 표현·실행 주기 → OpenVLA-OFT, FAST, PD-VLA, π0, SmolVLA
  ├─ 관측 이력·공간 표현 → TraceVLA, SpatialVLA, MemoryVLA
  ├─ 행동 전 중간 추론   → ECoT, CoT-VLA, ACoT-VLA
  ├─ 배포 시 행동 선택   → V-GPS, RoboMonkey
  └─ 강화학습 후학습     → StARe-VLA
                           OpenVLA → OpenVLA-OFT → SimpleVLA-RL
```

가지는 각 논문이 **어디를 바꾸었는지** 보여 준다. 직접 계승 여부는 아래 표에 따로 적었다. 예를 들어 같은 추론 가지에서도 ECoT는 OpenVLA로 실험하고, ACoT-VLA는 π0.5에서 출발한다. 같은 학회 연도에 나온 ECoT·V-GPS도 자신의 본문에서 OpenVLA를 사용하므로 후속으로 배치했다.

## 확인한 선행 연구

각 행의 관계는 OpenVLA 저자의 설계와 실험에 비추어 붙인 해석이다. 간소 스키마는 제목·첫 저자 또는 팀·발표처·연도·ID·관계·출처를 담는다. 원장에 없는 논문에는 실제 arXiv ID를 썼다. 표의 쪽수는 링크한 판본의 PDF 페이지다. CoRL은 행사 연도를 사용하므로 2024년 행사의 PMLR 서지 연도는 2025로 표시될 수 있다.

| 논문 | 첫 저자·발표 | ID | 관계 | 근거와 적용 범위 | 원문 위치 |
|---|---|---|---|---|---|
| [RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://proceedings.mlr.press/v229/zitkovich23a.html) | Zitkovich · CoRL 2023 | `pr-0022` | 확장 | RT-2의 행동 토큰 예측을 계승하고 공개 백본의 새 로봇 미세조정으로 적용 범위를 넓혔다. RT-2-X 실험행은 Open X 논문의 모델이다. | [§2, [7]](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=3) · [§3.2](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=4) |
| [Open X-Embodiment: Robotic Learning Datasets and RT-X Models](https://arxiv.org/abs/2310.08864) | Open X-Embodiment Collaboration · ICRA 2024 | `pr-0024` | 결합 | 여러 로봇의 시연을 훈련 혼합에 쓴다. 같은 논문의 RT-1-X·RT-2-X는 별도 비교 정책이다. | [§2, [1]](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=3) · [표 4](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=23) |
| [Octo: An Open-Source Generalist Robot Policy](https://arxiv.org/abs/2405.12213) | Octo Model Team · RSS 2024 | `pr-0052` | 대체 | 사전학습 부품을 조립한 Octo와 달리 VLM 전체가 행동을 예측하도록 설계했다. Octo를 새 로봇에 미세조정한 결과와도 비교한다. | [§2, [5]](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=3) · [표 7](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=29) |
| [Diffusion Policy: Visuomotor Policy Learning via Action Diffusion](https://arxiv.org/abs/2303.04137) | Chi · RSS 2023 | `pr-0019` | 비판 | Franka의 여러 언어 지시에서는 사전학습 정책의 이득을, 정밀 단일 과제에서는 Diffusion Policy의 장점을 보고한다. 원형과 입력·출력을 맞춘 변형을 함께 비교한다. | [표 7](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=29) · [§4.2 비교 조건](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=7) |
| [Prismatic VLMs: Investigating the Design Space of Visually-Conditioned Language Models](https://proceedings.mlr.press/v235/karamcheti24a.html) | Karamcheti · ICML 2024 | `arXiv:2402.07865` | 확장 | Prismatic-7B의 시각 패치 투영과 언어 백본을 가져와 다음 로봇 행동을 예측하도록 훈련한다. | [§2, [44]](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=3) · [§3.1–3.2](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=4) |
| [DINOv2: Learning Robust Visual Features without Supervision](https://openreview.net/forum?id=a68SUt6zFt) | Oquab · TMLR 2024 | `pr-0006` | 결합 | Prismatic에서 물려받은 DINOv2 패치 특징을 SigLIP 특징과 결합한다. 독립적인 로봇 정책 체크포인트로 쓴 사례와 구별된다. | [§2, [33]](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=3) · [그림 2·§3.1](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=4) |
| [DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset](https://arxiv.org/abs/2403.12945) | Khazatsky · RSS 2024 | `pr-0732` | 결합 | DROID 시연을 Open X 혼합에 추가했다. 저자는 낮은 행동 토큰 정확도를 관찰하고 훈련 마지막 3분의 1에서 DROID를 뺐다. | [§2, [11]](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=3) · [§3.3 혼합 일정](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=5) |
| [LoRA: Low-Rank Adaptation of Large Language Models](https://openreview.net/forum?id=nZeVKeeFYf9) | Hu · ICLR 2022 | `arXiv:2106.09685` | 결합 | LoRA 저랭크 갱신을 새 로봇 적응에 적용하고 전체 튜닝·일부 층 튜닝과 같은 표에서 비교한다. | [표 1, [25]](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=8) · [표 8](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=29) |

## 확인한 후속 연구

| 논문 | 첫 저자·발표 | ID | 관계 | 근거와 적용 범위 | 원문 위치 |
|---|---|---|---|---|---|
| [Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success](https://www.roboticsproceedings.org/rss21/p017.html) | Kim · RSS 2025 | `pr-0750` | 직접 확장 | 원본 OpenVLA를 미세조정해 병렬 디코딩·행동 청크·연속 출력을 순차 비교한다. 표 I은 기존 논문의 원본 성적과 이 연구의 새 변형을 구별한다. | [표 I·II](https://arxiv.org/pdf/2502.19645#page=6) · [학습 설계](https://arxiv.org/pdf/2502.19645#page=4) |
| [FAST: Efficient Action Tokenization for Vision-Language-Action Models](https://www.roboticsproceedings.org/rss21/p012.html) | Pertsch · RSS 2025 | `pr-0749` | 구성 교체 | 차원별 균등 구간화와 압축 토큰화를 비교하고, 별도 실험에서 OpenVLA 코드의 토큰화를 FAST로 바꿔 같은 작업에 훈련한다. | [관련 연구, [39]](https://arxiv.org/pdf/2501.09747#page=3) · [OpenVLA 실험·그림 9](https://arxiv.org/pdf/2501.09747#page=9) |
| [PD-VLA: Accelerating Vision-Language-Action Model Integrated with Action Chunking via Parallel Decoding](https://arxiv.org/abs/2503.02310) | Song · IROS 2025 | `pr-0278` | 성능 비교 | 병렬 디코딩·행동 청크를 제안하고 LIBERO에서 원본 OpenVLA를 비교 행으로 싣는다. 표 IV만으로 가중치 계승을 판단할 수 없다. | [표 IV](https://arxiv.org/pdf/2503.02310#page=5) · [표 III 절제](https://arxiv.org/pdf/2503.02310#page=5) |
| [π0: A Vision-Language-Action Flow Model for General Robot Control](https://www.roboticsproceedings.org/rss21/p010.html) | Black · RSS 2025 | `pr-0746` | 재학습 비교 | 관련 연구에서 OpenVLA의 자기회귀 행동 이산화를 다룬다. 별도 흐름 모델을 제안하고 자체 데이터 혼합으로 재학습한 OpenVLA와 비교한다. 훈련 스텝 차이와 계산량을 맞추려는 비교도 명시한다. | [§II, [24]](https://arxiv.org/pdf/2410.24164#page=3) · [OpenVLA 훈련 조건](https://arxiv.org/pdf/2410.24164#page=7) |
| [SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics](https://arxiv.org/abs/2506.01844) | Shukor · arXiv 2025 | `pr-0915` | 기보고 수치 비교 | LIBERO 표의 OpenVLA 성적은 선행 논문에서 가져왔다. 이 논문의 SO100·SO101 실물 평가 결과를 OpenVLA와의 실기 비교로 읽을 수 없다. | [표 2 각주](https://arxiv.org/pdf/2506.01844#page=11) · [표 3·4](https://arxiv.org/pdf/2506.01844#page=11) |
| [TraceVLA: Visual Trace Prompting Enhances Spatial-Temporal Awareness for Generalist Robotic Policies](https://openreview.net/forum?id=b1CVu9l5GO) | Zheng · ICLR 2025 | `pr-0075` | 직접 확장 | 7B OpenVLA에 물체 이동 궤적을 그린 영상을 넣고 미세조정했다. 같은 자료로 궤적을 제외하고 다시 훈련한 대조 실험이 있다. | [표 1](https://arxiv.org/pdf/2412.10345#page=6) · [궤적·추가 학습 대조](https://arxiv.org/pdf/2412.10345#page=8) |
| [SpatialVLA: Exploring Spatial Representations for Visual-Language-Action Models](https://www.roboticsproceedings.org/rss21/p011.html) | Qu · RSS 2025 | `pr-0880` | 성능 비교 | 3D 위치 표현과 행동 격자를 도입하고 Google 로봇·WidowX 시뮬레이션에 OpenVLA 비교 행을 둔다. SimplerEnv 결과의 비교다. | [표 I·II](https://arxiv.org/pdf/2501.15830#page=6) · [설계·평가 범위](https://arxiv.org/pdf/2501.15830#page=5) |
| [MemoryVLA: Perceptual-Cognitive Memory in Vision-Language-Action Models for Robotic Manipulation](https://openreview.net/forum?id=54U3XHf7qq) | Shi · ICLR 2026 | `pr-0085` | 성능 비교 | 기억을 사용하는 별도 정책과 OpenVLA를 SimplerEnv·LIBERO·실물 과제에서 비교했다. 같은 논문의 기억 벤치마크 Mikasa-Robo에는 OFT가 비교군이다. | [표 1·2](https://arxiv.org/pdf/2508.19236#page=8) · [표 3·4](https://arxiv.org/pdf/2508.19236#page=9) |
| [Robotic Control via Embodied Chain-of-Thought Reasoning](https://proceedings.mlr.press/v270/zawalski25a.html) | Zawalski · CoRL 2024 | `arXiv:2407.08693` | 직접 확장 | Bridge 조건의 OpenVLA와 추론 단계를 생성하는 정책을 비교한다. 추가 전이 실험은 배포된 OpenVLA-7B에서 출발한다. | [표 1](https://arxiv.org/pdf/2407.08693#page=7) · [공개 체크포인트 전이](https://arxiv.org/pdf/2407.08693#page=9) |
| [CoT-VLA: Visual Chain-of-Thought Reasoning for Vision-Language-Action Models](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_CoT-VLA_Visual_Chain-of-Thought_Reasoning_for_Vision-Language-Action_Models_CVPR_2025_paper.html) | Zhao · CVPR 2025 | `pr-0773` | 성능 비교 | 시각적 하위 목표를 예측하는 VILA-U 기반 모델을 원본 OpenVLA와 비교한다. Bridge-V2 표에는 언어·시각 일반화 조건별 결과가 있다. | [표 1](https://openaccess.thecvf.com/content/CVPR2025/papers/Zhao_CoT-VLA_Visual_Chain-of-Thought_Reasoning_for_Vision-Language-Action_Models_CVPR_2025_paper.pdf#page=5) · [표 2·백본 절제](https://openaccess.thecvf.com/content/CVPR2025/papers/Zhao_CoT-VLA_Visual_Chain-of-Thought_Reasoning_for_Vision-Language-Action_Models_CVPR_2025_paper.pdf#page=7) |
| [ACoT-VLA: Action Chain-of-Thought for Vision-Language-Action Models](https://openaccess.thecvf.com/content/CVPR2026/html/Zhong_ACoT-VLA_Action_Chain-of-Thought_for_Vision-Language-Action_Models_CVPR_2026_paper.html) | Zhong · CVPR 2026 | `pr-0804` | 성능 비교 | LIBERO 표에 원본과 OFT가 각각 한 행이다. 행동 추론을 학습한 저자 모델의 기반은 π0.5다. | [표 1·구현](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhong_ACoT-VLA_Action_Chain-of-Thought_for_Vision-Language-Action_Models_CVPR_2026_paper.pdf#page=5) · [표 2](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhong_ACoT-VLA_Action_Chain-of-Thought_for_Vision-Language-Action_Models_CVPR_2026_paper.pdf#page=6) |
| [Steering Your Generalists: Improving Robotic Foundation Models via Value Guidance](https://proceedings.mlr.press/v270/nakamoto25a.html) | Nakamoto · CoRL 2024 | `pr-1143` | 배포 시 결합 | 고정된 OpenVLA가 제안하는 행동을 오프라인 가치 함수로 재선택한다. OpenVLA 쌍은 SIMPLER 표 2에 있고 실물 표 1은 Octo 계열이다. | [표 1·2](https://raw.githubusercontent.com/mlresearch/v270/main/assets/nakamoto25a/nakamoto25a.pdf#page=8) · [비교 정책·설정](https://raw.githubusercontent.com/mlresearch/v270/main/assets/nakamoto25a/nakamoto25a.pdf#page=7) |
| [RoboMonkey: Scaling Test-Time Sampling and Verification for Vision-Language-Action Models](https://proceedings.mlr.press/v305/kwok25a.html) | Kwok · CoRL 2025 | `pr-1232` | 배포 시 결합 | OpenVLA에서 후보를 뽑고 검증기로 재선택한다. LIBERO-Long에서 미세조정한 생성기 단독과 생성기·검증기의 성능을 비교한다. | [표 1](https://raw.githubusercontent.com/mlresearch/v305/main/assets/kwok25a/kwok25a.pdf#page=8) · [실물 비교 설정](https://raw.githubusercontent.com/mlresearch/v305/main/assets/kwok25a/kwok25a.pdf#page=6) |
| [STARE-VLA: Progressive Stage-Aware Reinforcement for Fine-Tuning Vision-Language-Action Models](https://arxiv.org/abs/2512.05107) | Xu · arXiv 2025 | `pr-1203` | 직접 후학습 | OpenVLA-7B 계열에서 시연 미세조정 후 단계별 강화학습을 비교한다. SimplerEnv·ManiSkill3의 시뮬레이션 결과이며 π0.5 실험군은 별도로 제시한다. | [표 1](https://arxiv.org/pdf/2512.05107#page=11) · [기반 모델·비교 조건](https://arxiv.org/pdf/2512.05107#page=9) |
| [SimpleVLA-RL: Scaling VLA Training via Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/cbfbcb4da14235bd69b134070898ae9d-Abstract-Conference.html) | Li · ICLR 2026 | `pr-0957` | OFT 경유 후학습 | 원본은 LIBERO 표의 비교 행이다. 실제 RL 대상은 저자가 구현을 변경한 OpenVLA-OFT이며 여러 행동을 병렬 생성한다. | [표 3·구현 차이](https://proceedings.iclr.cc/paper_files/paper/2026/file/cbfbcb4da14235bd69b134070898ae9d-Paper-Conference.pdf#page=6) · [Backbones](https://proceedings.iclr.cc/paper_files/paper/2026/file/cbfbcb4da14235bd69b134070898ae9d-Paper-Conference.pdf#page=5) |

## 열린 질문

한계·후속 과제·공백 서술은 [OpenVLA 인용 계보 gap 신호](../research/gaps/04-3_openvla_lineage_gaps.md)로 옮겼다.

- [여러 후속이 지적한 한계](../research/gaps/04-3_openvla_lineage_gaps.md#여러-후속이-지적한-한계)
- [후속 근거가 희박한 지점](../research/gaps/04-3_openvla_lineage_gaps.md#후속-근거가-희박한-지점)

## 검색과 판정 범위

2026-11-19에 원장의 VLA 논문, OpenVLA 원문의 역방향 참고문헌, OpenAlex의 OpenVLA 인용 목록에서 피인용순 상위 100개 제목을 함께 검토 대상으로 삼았다. 후속 15편은 행동 표현·기억·추론·행동 선택·RL을 대표하면서, 인용하는 쪽의 관련 연구나 기준선 표에 연결할 수 있는 논문이다. 검색 결과의 인용 횟수, 인접 읽기 순서, 저자 프로젝트 소개만으로 연결한 행은 없다. 희박한 지점은 후보 원문의 DROID·final third·blocking control·non-blocking 문맥과 별도로 검색한 `OpenVLA DROID final third ablation`, `OpenVLA 8-bit quantization blocking control`을 대조했다. [OpenAlex 인용 목록](https://api.openalex.org/works?filter=cites:W4399695759&sort=cited_by_count:desc&per_page=100&select=display_name)

**판본과 재실행 여부.** PD-VLA 표 IV의 원본 LIBERO-Spatial은 84.9이고 OFT 표 I의 원본 행은 84.7이다. 두 표의 전체 평균은 76.5다. 원본 LIBERO 표에 대조해 전사 차이를 표시하고, 논문에 적힌 각 값을 그대로 읽는다. SmolVLA처럼 기존 성적 인용이 명시된 경우에만 그렇게 표시했다. 표에 정책 이름만 있을 때는 독립 재실행·체크포인트 사용 여부를 미확인으로 둔다. [OpenVLA 표 12](https://raw.githubusercontent.com/mlresearch/v270/main/assets/kim25c/kim25c.pdf#page=35) · [PD-VLA 표 IV](https://arxiv.org/pdf/2503.02310#page=5) · [OFT 표 I](https://arxiv.org/pdf/2502.19645#page=6)
