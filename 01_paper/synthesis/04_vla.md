# VLA 정책

- Updated: 2026-11-12 KST
- 절별 근거 수준: [읽는 법](./README.md#절별-근거-수준)

## Scope

Multimodal generalist agents, robot fleet/data orchestration, language-conditioned manipulation, hierarchical action interfaces, cross-embodiment VLA, humanoid foundation policies, long-horizon skill composition과 closed-loop reasoning을 비교한다.

### Taxonomy boundary and curation schema

- **Primary axis:** multimodal foundation → robot action interface → embodiment/data scaling → planning, memory and feedback.
- **In scope:** language-conditioned robot policy, VLA, generalist robot data/model, action representation, planner/policy hierarchy와 deployment interface가 실제 robot behavior를 바꾸는 경우.
- **Out of scope:** language-only model, robot-independent vision-language benchmark, 또는 action/control loop가 없는 general-purpose agent. 해당 논문은 enabling perception·planning track으로 연결한다.
- **Inclusion test:** language/vision/proprioception input, robot-visible state, action format, embodiment/data setting, closed-loop evaluation 중 최소 네 가지를 비교할 수 있어야 한다.
- **Role vocabulary:** `foundation`, `policy`, `action representation`, `data engine`, `planner`, `memory`, `benchmark`, `system`, `safety interface`를 사용한다.

공통 matrix/evidence 규약은 [synthesis 안내](./README.md#공통-비교-규약과-질문-분류)를 따른다.

## Reading Path

기존 VLA+RL 비교 계보: OpenVLA/OFT·π0·FAST의 action interface를 기반으로 ConRFT의 직접 RL, RLDG의 RL-data distillation, SayCan·NaVILA의 계층적 value/control 결합을 구분한다. Manipulation과 navigation의 reward·memory·action granularity를 동일한 것으로 취급하지 않는다.

2026-10-23 초점: VLA의 행동 표현·시간/feedback·로봇 간 보존·실행 가능성을 비교하며 RL은 추가 설명력이 필요한 경우에 선택한다. 아래 과거 계보는 prerequisites이지 활성 연구 순위가 아니다.

Gato/CLIP/CLIPort → PaLM-E/RT-1/RT-2 → MT-Opt/AutoRT data engine → Open X-Embodiment → Octo/OpenVLA/π0 → RT-H/FAST/OpenVLA-OFT/π0.5 → Gemini Robotics/GR00T N1 → SAFE/FLARE/FaultEval와 3D-, memory-, progress-aware VLA.

### 2026-10-19 추가 논문 비교

| 비교할 논문 | 비교 축 | 본문에서 확인할 조건 |
|---|---|---|
| [RL4VLA](../2025/NeurIPS/2025_NeurIPS_What-Can-RL-Bring-to-VLA-Generalization-An-Empirical-Study/01_overview.md) ↔ [SimpleVLA-RL](../2026/ICLR/2026_ICLR_SimpleVLA-RL-Scaling-VLA-Training-via-Reinforcement-Learni/01_overview.md) ↔ [RLux-VLA](../2026/RSS/2026_RSS_RLux-VLA-A-Unified-and-Efficient-Framework-for-Reinforceme/01_overview.md) ↔ [DyGRO-VLA](../2026/ICML/2026_ICML_DyGRO-VLA-Cross-Task-Scaling-of-VisionLanguageAction-Model/01_overview.md) | VLA generalization·RL update·시스템 효율 | OFT·ConRFT·RLDG를 비교 기준으로 두고 algorithm, data, parallel training과 compute의 효과를 분리한다. |
| [NaVid](../2024/RSS/2024_RSS_NaVid-Video-based-VLM-Plans-the-Next-Step-for-Vision-and-L/01_overview.md) ↔ [StreamVLN](../2026/ICRA/2026_ICRA_StreamVLN-Streaming-Vision-and-Language-Navigation-via-Slo/01_overview.md) ↔ [SocialNav](../2026/CVPR/2026_CVPR_SocialNav-Training-Human-Inspired-Foundation-Model-for-Soc/01_overview.md) / NaVILA | Navigation memory·streaming·social cost | Manipulation과 다른 action granularity, observation history, collision/social metric, robot deployment 범위를 확인한다. |

<!-- READING_QUEUE:START -->

## Assigned Reading Queue

### VLA and generalist robot policies — 13

| Tier | Paper | Year / Venue | Evidence |
|---|---|---|---|
| CORE | [Learning Transferable Visual Models From Natural Language Supervision](../2021/ICML/2021_ICML_Learning-Transferable-Visual-Models-From-Natural-Language/01_overview.md) | 2021 / ICML | `FULL_TEXT_CHECKED` |
| CORE | [RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](../2023/CoRL/2023_CoRL_RT-2-Vision-Language-Action-Models-Transfer-Web-Knowledge/01_overview.md) | 2023 / CoRL | `FULL_TEXT_CHECKED` |
| CORE | [Open X-Embodiment: Robotic Learning Datasets and RT-X Models](../2024/ICRA/2024_ICRA_Open-X-Embodiment-Robotic-Learning-Datasets-and-RT-X-Model/01_overview.md) | 2024 / ICRA | `FULL_TEXT_CHECKED` |
| CORE | [Octo: An Open-Source Generalist Robot Policy](../2024/RSS/2024_RSS_Octo-An-Open-Source-Generalist-Robot-Policy/01_overview.md) | 2024 / RSS | `FULL_TEXT_CHECKED` |
| CORE | [OpenVLA: An Open-Source Vision-Language-Action Model](../2024/CoRL/2024_CoRL_OpenVLA-An-Open-Source-Vision-Language-Action-Model/01_overview.md) | 2024 / CoRL | `FULL_TEXT_CHECKED` |
| CORE | [Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success](../2025/RSS/2025_RSS_Fine-Tuning-Vision-Language-Action-Models-Optimizing-Speed/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| CORE | [π0: A Vision-Language-Action Flow Model for General Robot Control](../2025/RSS/2025_RSS_pi0-A-Vision-Language-Action-Flow-Model-for-General-Robot/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| CORE | [FAST: Efficient Action Tokenization for Vision-Language-Action Models](../2025/RSS/2025_RSS_FAST-Efficient-Action-Tokenization-for-Vision-Language-Act/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| CORE | [π0.5: a Vision-Language-Action Model with Open-World Generalization](../2025/CoRL/2025_CoRL_pi0.5-a-Vision-Language-Action-Model-with-Open-World-Gener/01_overview.md) | 2025 / CoRL | `FULL_TEXT_CHECKED` |
| CORE | [ConRFT: A Reinforced Fine-tuning Method for VLA Models via Consistency Policy](../2025/RSS/2025_RSS_ConRFT-A-Reinforced-Fine-tuning-Method-for-VLA-Models-via/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| CORE | [Do As I Can, Not As I Say: Grounding Language in Robotic Affordances](../2022/CoRL/2022_CoRL_Do-As-I-Can-Not-As-I-Say-Grounding-Language-in-Robotic-Aff/01_overview.md) | 2022 / CoRL | `FULL_TEXT_CHECKED` |
| CORE | [NaVILA: Legged Robot Vision-Language-Action Model for Navigation](../2025/RSS/2025_RSS_NaVILA-Legged-Robot-Vision-Language-Action-Model-for-Navig/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| CORE | [CALVIN: A Benchmark for Language-Conditioned Policy Learning for Long-Horizon Robot Manipulation Tasks](../2022/RA-L/2022_RA-L_CALVIN-A-Benchmark-for-Language-Conditioned-Policy-Learnin/01_overview.md) | 2022 / RA-L | `FULL_TEXT_CHECKED` |

### VLA, cross-embodiment, and long-horizon planning — 165

| Tier | Paper | Year / Venue | Evidence |
|---|---|---|---|
| NEXT | [What Can RL Bring to VLA Generalization? An Empirical Study](../2025/NeurIPS/2025_NeurIPS_What-Can-RL-Bring-to-VLA-Generalization-An-Empirical-Study/01_overview.md) | 2025 / NeurIPS | `ABSTRACT_CHECKED` |
| NEXT | [SimpleVLA-RL: Scaling VLA Training via Reinforcement Learning](../2026/ICLR/2026_ICLR_SimpleVLA-RL-Scaling-VLA-Training-via-Reinforcement-Learni/01_overview.md) | 2026 / ICLR | `ABSTRACT_CHECKED` |
| NEXT | [RLinf-VLA: A Unified and Efficient Framework for Reinforcement Learning of Vision-Language-Action Models](../2026/RSS/2026_RSS_RLux-VLA-A-Unified-and-Efficient-Framework-for-Reinforceme/01_overview.md) | 2026 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [A Generalist Pair-wise Progress Critic Model for Vision-Language-Action Robots](../2026/ICML/2026_ICML_A-Generalist-Pair-wise-Progress-Critic-Model-for-Vision-La/01_overview.md) | 2026 / ICML | `ABSTRACT_CHECKED` |
| NEXT | [Learning from Hindsight for VLA Reinforcement Learning](../2026/arXiv/2026_arXiv_Learning-from-Hindsight-for-VLA-Reinforcement-Learning/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [CAST: Counterfactual Labels Improve Instruction Following in Vision-Language-Action Models](../2026/RA-L/2026_RA-L_CAST-Counterfactual-Labels-Improve-Instruction-Following-i/01_overview.md) | 2026 / RA-L | `ABSTRACT_CHECKED` |
| NEXT | [NaVid: Video-based VLM Plans the Next Step for Vision-and-Language Navigation](../2024/RSS/2024_RSS_NaVid-Video-based-VLM-Plans-the-Next-Step-for-Vision-and-L/01_overview.md) | 2024 / RSS | `ABSTRACT_CHECKED` |
| NEXT | [StreamVLN: Streaming Vision-and-Language Navigation via SlowFast Context Modeling](../2026/ICRA/2026_ICRA_StreamVLN-Streaming-Vision-and-Language-Navigation-via-Slo/01_overview.md) | 2026 / ICRA | `ABSTRACT_CHECKED` |
| NEXT | [SocialNav: Training Human-Inspired Foundation Model for Socially-Aware Embodied Navigation](../2026/CVPR/2026_CVPR_SocialNav-Training-Human-Inspired-Foundation-Model-for-Soc/01_overview.md) | 2026 / CVPR | `ABSTRACT_CHECKED` |
| NEXT | [DyGRO-VLA: Cross-Task Scaling of Vision–Language–Action Models via Dynamic Grouped Residual Optimization](../2026/ICML/2026_ICML_DyGRO-VLA-Cross-Task-Scaling-of-VisionLanguageAction-Model/01_overview.md) | 2026 / ICML | `ABSTRACT_CHECKED` |
| NEXT | [CLIPort: What and Where Pathways for Robotic Manipulation](../2021/CoRL/2021_CoRL_CLIPort-What-and-Where-Pathways-for-Robotic-Manipulation/01_overview.md) | 2021 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [PaLM-E: An Embodied Multimodal Language Model](../2023/ICML/2023_ICML_PaLM-E-An-Embodied-Multimodal-Language-Model/01_overview.md) | 2023 / ICML | `FULL_TEXT_CHECKED` |
| NEXT | [RT-1: Robotics Transformer for Real-World Control at Scale](../2023/RSS/2023_RSS_RT-1-Robotics-Transformer-for-Real-World-Control-at-Scale/01_overview.md) | 2023 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models](../2023/CoRL/2023_CoRL_VoxPoser-Composable-3D-Value-Maps-for-Robotic-Manipulation/01_overview.md) | 2023 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [A Generalist Agent](../2022/TMLR/2022_TMLR_A-Generalist-Agent/01_overview.md) | 2022 / TMLR | `FULL_TEXT_CHECKED` |
| NEXT | [AutoRT: Embodied Foundation Models for Large Scale Orchestration of Robotic Agents](../2024/arXiv/2024_arXiv_AutoRT-Embodied-Foundation-Models-for-Large-Scale-Orchestr/01_overview.md) | 2024 / arXiv | `FULL_TEXT_CHECKED` |
| NEXT | [RT-H: Action Hierarchies Using Language](../2024/Robotics-Science-and-Sys/2024_Robotics-Science-and-Sys_RT-H-Action-Hierarchies-Using-Language/01_overview.md) | 2024 / Robotics: Science and Systems | `FULL_TEXT_CHECKED` |
| NEXT | [Gemini Robotics: Bringing AI into the Physical World](../2025/arXiv/2025_arXiv_Gemini-Robotics-Bringing-AI-into-the-Physical-World/01_overview.md) | 2025 / arXiv | `FULL_TEXT_CHECKED` |
| NEXT | [NVIDIA Isaac GR00T N1: An Open Foundation Model for Humanoid Robots](../2025/arXiv/2025_arXiv_NVIDIA-Isaac-GR00T-N1-An-Open-Foundation-Model-for-Humanoi/01_overview.md) | 2025 / arXiv | `FULL_TEXT_CHECKED` |
| NEXT | [BC-Z: Zero-Shot Task Generalization with Robotic Imitation Learning](../2021/CoRL/2021_CoRL_BC-Z-Zero-Shot-Task-Generalization-with-Robotic-Imitation/01_overview.md) | 2021 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [Perceiver-Actor: A Multi-Task Transformer for Robotic Manipulation](../2022/CoRL/2022_CoRL_Perceiver-Actor-A-Multi-Task-Transformer-for-Robotic-Manip/01_overview.md) | 2022 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [VIMA: Robot Manipulation with Multimodal Prompts](../2023/ICML/2023_ICML_VIMA-General-Robot-Manipulation-with-Multimodal-Prompts/01_overview.md) | 2023 / ICML | `FULL_TEXT_CHECKED` |
| NEXT | [Inner Monologue: Embodied Reasoning through Planning with Language Models](../2022/CoRL/2022_CoRL_Inner-Monologue-Embodied-Reasoning-through-Planning-with-L/01_overview.md) | 2022 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [SayPlan: Grounding Large Language Models using 3D Scene Graphs for Scalable Robot Task Planning](../2023/CoRL/2023_CoRL_SayPlan-Grounding-Large-Language-Models-using-3D-Scene-Gra/01_overview.md) | 2023 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [XSkill: Cross Embodiment Skill Discovery](../2023/CoRL/2023_CoRL_XSkill-Cross-Embodiment-Skill-Discovery/01_overview.md) | 2023 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [Scaling Proprioceptive-Visual Learning with Heterogeneous Pre-trained Transformers](../2024/NeurIPS/2024_NeurIPS_Scaling-Proprioceptive-Visual-Learning-with-Heterogeneous/01_overview.md) | 2024 / NeurIPS | `FULL_TEXT_CHECKED` |
| NEXT | [AtomicVLA: Unlocking the Potential of Atomic Skill Learning in Robots](../2026/CVPR/2026_CVPR_AtomicVLA-Unlocking-the-Potential-of-Atomic-Skill-Learning/01_overview.md) | 2026 / CVPR | `FULL_TEXT_CHECKED` |
| NEXT | [PALM: Progress-Aware Policy Learning via Affordance Reasoning for Long-Horizon Robotic Manipulation](../2026/CVPR/2026_CVPR_PALM-Progress-Aware-Policy-Learning-via-Affordance-Reasoni/01_overview.md) | 2026 / CVPR | `FULL_TEXT_CHECKED` |
| NEXT | [ActiveVLA: Injecting Active Perception into Vision-Language-Action Models for Precise 3D Robotic Manipulation](../2026/CVPR/2026_CVPR_ActiveVLA-Injecting-Active-Perception-into-Vision-Language/01_overview.md) | 2026 / CVPR | `FULL_TEXT_CHECKED` |
| NEXT | [Spatial Memory for Out-of-Vision Manipulation in Vision-Language-Action](../2026/ICML/2026_ICML_Spatial-Memory-for-Out-of-Vision-Manipulation-in-Vision-La/01_overview.md) | 2026 / ICML | `FULL_TEXT_CHECKED` |
| NEXT | [Counterfactual VLA: Self-Reflective Vision-Language-Action Model with Adaptive Reasoning](../2026/CVPR/2026_CVPR_Counterfactual-VLA-Self-Reflective-Vision-Language-Action/01_overview.md) | 2026 / CVPR | `FULL_TEXT_CHECKED` |
| NEXT | [Any3D-VLA: Enhancing VLA Robustness via Diverse Point Clouds](../2026/ICML/2026_ICML_Any3D-VLA-Enhancing-VLA-Robustness-via-Diverse-Point-Cloud/01_overview.md) | 2026 / ICML | `FULL_TEXT_CHECKED` |
| NEXT | [MomaGraph: State-Aware Unified Scene Graphs with Vision-Language Models for Embodied Task Planning](../2026/ICLR/2026_ICLR_MomaGraph-State-Aware-Unified-Scene-Graphs-with-Vision-Lan/01_overview.md) | 2026 / ICLR | `FULL_TEXT_CHECKED` |
| NEXT | [AVA-VLA: Improving Vision-Language-Action Models with Active Visual Attention](../2026/CVPR/2026_CVPR_AVA-VLA-Improving-Vision-Language-Action-Models-with-Activ/01_overview.md) | 2026 / CVPR | `FULL_TEXT_CHECKED` |
| NEXT | [VLA-Arena: An Open-Source Framework for Benchmarking Vision-Language-Action Models](../2026/ICML/2026_ICML_VLA-Arena-An-Open-Source-Framework-for-Benchmarking-Vision/01_overview.md) | 2026 / ICML | `FULL_TEXT_CHECKED` |
| NEXT | [SpatialVLA: Exploring Spatial Representations for Visual-Language-Action Models](../2025/RSS/2025_RSS_SpatialVLA-Exploring-Spatial-Representations-for-Visual-La/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [From Spatial to Actions: Grounding Vision-Language-Action Model in Spatial Foundation Priors](../2026/ICLR/2026_ICLR_From-Spatial-to-Actions-Grounding-Vision-Language-Action-M/01_overview.md) | 2026 / ICLR | `FULL_TEXT_CHECKED` |
| NEXT | [Uni-NaVid: A Video-based Vision-Language-Action Model for Unifying Embodied Navigation Tasks](../2025/RSS/2025_RSS_Uni-NaVid-A-Video-based-Vision-Language-Action-Model-for-U/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [Learning to Act Anywhere with Task-centric Latent Actions](../2025/RSS/2025_RSS_Learning-to-Act-Anywhere-with-Task-centric-Latent-Actions/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [CLIP-RT: Learning Language-Conditioned Robotic Policies from Natural Language Supervision](../2025/RSS/2025_RSS_CLIP-RT-Learning-Language-Conditioned-Robotic-Policies-fro/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [CodeDiffuser: Attention-Enhanced Diffusion Policy via VLM-Generated Code for Instruction Ambiguity](../2025/RSS/2025_RSS_CodeDiffuser-Attention-Enhanced-Diffusion-Policy-via-VLM-G/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [PartInstruct: Part-level Instruction Following for Fine-grained Robot Manipulation](../2025/RSS/2025_RSS_PartInstruct-Part-level-Instruction-Following-for-Fine-gra/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [Manual2Skill: Learning to Read Manuals and Acquire Robotic Skills for Furniture Assembly Using Vision-Language Models](../2025/RSS/2025_RSS_Manual2Skill-Learning-to-Read-Manuals-and-Acquire-Robotic/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics](../2025/arXiv/2025_arXiv_SmolVLA-A-Vision-Language-Action-Model-for-Affordable-and/01_overview.md) | 2025 / arXiv | `FULL_TEXT_CHECKED` |
| NEXT | [Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer](../2025/arXiv/2025_arXiv_Gemini-Robotics-1.5-Pushing-the-Frontier-of-Generalist-Rob/01_overview.md) | 2025 / arXiv | `FULL_TEXT_CHECKED` |
| NEXT | [GR00T N1.5: An Improved Open Foundation Model for Generalist Humanoid Robots](../2025/Technical-Report/2025_Technical-Report_GR00T-N1.5-An-Improved-Open-Foundation-Model-for-Generalis/01_overview.md) | 2025 / Technical Report | `FULL_TEXT_CHECKED` |
| NEXT | [GR00T N1.6: An Improved Open Foundation Model for Generalist Humanoid Robots](../2025/Technical-Report/2025_Technical-Report_GR00T-N1.6-An-Improved-Open-Foundation-Model-for-Generalis/01_overview.md) | 2025 / Technical Report | `FULL_TEXT_CHECKED` |
| NEXT | [Grounding Actions in Camera Space: Observation-Centric Vision-Language-Action Policy](../2026/AAAI/2026_AAAI_Grounding-Actions-in-Camera-Space-Observation-Centric-Visi/01_overview.md) | 2026 / AAAI | `FULL_TEXT_CHECKED` |
| NEXT | [ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation](../2024/CoRL/2024_CoRL_ReKep-Spatio-Temporal-Reasoning-of-Relational-Keypoint-Con/01_overview.md) | 2024 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [VoxAct-B: Voxel-Based Acting and Stabilizing Policy for Bimanual Manipulation](../2024/CoRL/2024_CoRL_VoxAct-B-Voxel-Based-Acting-and-Stabilizing-Policy-for-Bim/01_overview.md) | 2024 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [3DS-VLA: A 3D Spatial-Aware Vision Language Action Model for Robust Multi-Task Manipulation](../2025/CoRL/2025_CoRL_3DS-VLA-A-3D-Spatial-Aware-Vision-Language-Action-Model-fo/01_overview.md) | 2025 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [GraspVLA: a Grasping Foundation Model Pre-trained on Billion-scale Synthetic Action Data](../2025/CoRL/2025_CoRL_GraspVLA-a-Grasping-Foundation-Model-Pre-trained-on-Billio/01_overview.md) | 2025 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [Long-VLA: Unleashing Long-Horizon Capability of Vision Language Action Model for Robot Manipulation](../2025/CoRL/2025_CoRL_Long-VLA-Unleashing-Long-Horizon-Capability-of-Vision-Lang/01_overview.md) | 2025 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [RDT-1B: a Diffusion Foundation Model for Bimanual Manipulation](../2025/ICLR/2025_ICLR_RDT-1B-a-Diffusion-Foundation-Model-for-Bimanual-Manipulat/01_overview.md) | 2025 / ICLR | `FULL_TEXT_CHECKED` |
| NEXT | [AHA: A Vision-Language-Model for Detecting and Reasoning Over Failures in Robotic Manipulation](../2025/ICLR/2025_ICLR_AHA-A-Vision-Language-Model-for-Detecting-and-Reasoning-Ov/01_overview.md) | 2025 / ICLR | `FULL_TEXT_CHECKED` |
| NEXT | [SIMPACT: Simulation-Enabled Action Planning using Vision-Language Models](../2026/CVPR/2026_CVPR_SIMPACT-Simulation-Enabled-Action-Planning-using-Vision-La/01_overview.md) | 2026 / CVPR | `FULL_TEXT_CHECKED` |
| NEXT | [Vision-Language Foundation Models as Effective Robot Imitators](../2024/ICLR/2024_ICLR_Vision-Language-Foundation-Models-as-Effective-Robot-Imita/01_overview.md) | 2024 / ICLR | `FULL_TEXT_CHECKED` |
| NEXT | [Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation](../2024/ICLR/2024_ICLR_Unleashing-Large-Scale-Video-Generative-Pre-training-for-V/01_overview.md) | 2024 / ICLR | `FULL_TEXT_CHECKED` |
| NEXT | [RoboMamba: Efficient Vision-Language-Action Model for Robotic Reasoning and Manipulation](../2024/NeurIPS/2024_NeurIPS_RoboMamba-Efficient-Vision-Language-Action-Model-for-Robot/01_overview.md) | 2024 / NeurIPS | `FULL_TEXT_CHECKED` |
| NEXT | [Latent Action Pretraining from Videos](../2025/ICLR/2025_ICLR_Latent-Action-Pretraining-from-Videos/01_overview.md) | 2025 / ICLR | `FULL_TEXT_CHECKED` |
| NEXT | [3D-VLA: A 3D Vision-Language-Action Generative World Model](../2024/ICML/2024_ICML_3D-VLA-A-3D-Vision-Language-Action-Generative-World-Model/01_overview.md) | 2024 / ICML | `FULL_TEXT_CHECKED` |
| NEXT | [VLMimic: Vision Language Models are Visual Imitation Learner for Fine-grained Actions](../2024/NeurIPS/2024_NeurIPS_VLMimic-Vision-Language-Models-are-Visual-Imitation-Learne/01_overview.md) | 2024 / NeurIPS | `FULL_TEXT_CHECKED` |
| NEXT | [MIRAGE: Cross-Embodiment Zero-Shot Policy Transfer with Cross-Painting](../2024/RSS/2024_RSS_MIRAGE-Cross-Embodiment-Zero-Shot-Policy-Transfer-with-Cro/01_overview.md) | 2024 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [Pushing the Limits of Cross-Embodiment Learning for Manipulation and Navigation](../2024/RSS/2024_RSS_Pushing-the-Limits-of-Cross-Embodiment-Learning-for-Manipu/01_overview.md) | 2024 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [LIBERO-Safety: A Comprehensive Benchmark for Physical and Semantic Safety in Vision-Language-Action Models](../2026/ECCV/2026_ECCV_LIBERO-Safety-A-Comprehensive-Benchmark-for-Physical-and-S/01_overview.md) | 2026 / ECCV | `FULL_TEXT_CHECKED` |
| NEXT | [DISC: Decoupling Instruction from State-Conditioned Control via Policy Generation](../2026/RSS/2026_RSS_DISC-Decoupling-Instruction-from-State-Conditioned-Control/01_overview.md) | 2026 / RSS | `ABSTRACT_CHECKED` |
| NEXT | [How Should Vision-Language-Action Models Use Proprioceptive State?](../2026/arXiv/2026_arXiv_How-Should-Vision-Language-Action-Models-Use-Proprioceptiv/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [Self-Adaptive VLA for Robust Robot Deployment](../2026/arXiv/2026_arXiv_Self-Adaptive-VLA-for-Robust-Robot-Deployment/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [ReViP: Mitigating False Completion in Vision-Language-Action Models with Vision-Proprioception Rebalance](../2026/arXiv/2026_arXiv_ReViP-Mitigating-False-Completion-in-Vision-Language-Actio/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [CoRE-VLA: Towards Scalable and Robust Vision-Language-Action Modeling via Conditional Routing of Experts](../2026/CoRL/2026_CoRL_CoRE-VLA-Towards-Scalable-and-Robust-Vision-Language-Actio/01_overview.md) | 2026 / CoRL | `ABSTRACT_CHECKED` |
| NEXT | [CoRe-VLA: Preserving Cross-View Coordination in VLAs under Camera Shifts](../2026/arXiv/2026_arXiv_CoRe-VLA-Preserving-Cross-View-Coordination-in-VLAs-under/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [When would Vision-Proprioception Policies Fail in Robotic Manipulation?](../2026/ICLR/2026_ICLR_When-would-Vision-Proprioception-Policies-Fail-in-Robotic/01_overview.md) | 2026 / ICLR | `ABSTRACT_CHECKED` |
| NEXT | [Pretrained Vision-Language-Action Models are Surprisingly Resistant to Forgetting in Continual Learning](../2026/ICML/2026_ICML_Pretrained-Vision-Language-Action-Models-are-Surprisingly/01_overview.md) | 2026 / ICML | `ABSTRACT_CHECKED` |
| NEXT | [Actions as Language: Fine-Tuning VLMs into VLAs Without Catastrophic Forgetting](../2026/ICLR/2026_ICLR_Actions-as-Language-Fine-Tuning-VLMs-into-VLAs-Without-Cat/01_overview.md) | 2026 / ICLR | `ABSTRACT_CHECKED` |
| NEXT | [LAP: Language-Action Pre-training Enables Zero-Shot Cross-Embodiment Transfer](../2026/RSS/2026_RSS_LAP-Language-Action-Pre-training-Enables-Zero-Shot-Cross-E/01_overview.md) | 2026 / RSS | `ABSTRACT_CHECKED` |
| NEXT | [Adaptive Action Chunking at Inference-time for Vision-Language-Action Models](../2026/CVPR/2026_CVPR_Adaptive-Action-Chunking-at-Inference-time-for-Vision-Lang/01_overview.md) | 2026 / CVPR | `ABSTRACT_CHECKED` |
| NEXT | [Memory Anchors for Continual Robot Learning](../2026/CoRL/2026_CoRL_Memory-Anchors-for-Continual-Robot-Learning/01_overview.md) | 2026 / CoRL | `ABSTRACT_CHECKED` |
| NEXT | [Rethinking Visual-Language-Action Model Scaling: Alignment, Mixture, and Regularization](../2026/arXiv/2026_arXiv_Rethinking-Visual-Language-Action-Model-Scaling-Alignment/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [Can Vision-Language-Action Models Learn from Real-World Data Continually without Forgetting?](../2026/arXiv/2026_arXiv_Can-Vision-Language-Action-Models-Learn-from-Real-World-Da/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [SPACE: Enabling Learning from Cross-Robot Data Toward Generalist Policies](../2026/arXiv/2026_arXiv_SPACE-Enabling-Learning-from-Cross-Robot-Data-Toward-Gener/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [Real-Time Execution of Action Chunking Flow Policies](../2025/NeurIPS/2025_NeurIPS_Real-Time-Execution-of-Action-Chunking-Flow-Policies/01_overview.md) | 2025 / NeurIPS | `ABSTRACT_CHECKED` |
| NEXT | [Learning High-Frequency Continuous Action Chunks in Latent Space](../2026/ICML/2026_ICML_Learning-High-Frequency-Continuous-Action-Chunks-in-Latent/01_overview.md) | 2026 / ICML | `ABSTRACT_CHECKED` |
| NEXT | [CounterAlign: Counterfactual Supervision for Vision-Language-Action Models](../2026/CoRL/2026_CoRL_CounterAlign-Counterfactual-Supervision-for-Vision-Languag/01_overview.md) | 2026 / CoRL | `ABSTRACT_CHECKED` |
| NEXT | [Mechanistic Interpretability for Steering Vision-Language-Action Models](../2025/CoRL/2025_CoRL_Mechanistic-Interpretability-for-Steering-Vision-Language/01_overview.md) | 2025 / CoRL | `ABSTRACT_CHECKED` |
| NEXT | [LIBERO-Plus: A Progressive Robustness Benchmark for Visual-Language-Action Models](../2026/CVPR/2026_CVPR_LIBERO-Plus-A-Progressive-Robustness-Benchmark-for-Visual/01_overview.md) | 2026 / CVPR | `ABSTRACT_CHECKED` |
| NEXT | [THE COLOSSEUM: A Benchmark for Evaluating Generalization for Robotic Manipulation](../2024/RSS/2024_RSS_THE-COLOSSEUM-A-Benchmark-for-Evaluating-Generalization-fo/01_overview.md) | 2024 / RSS | `ABSTRACT_CHECKED` |
| NEXT | [RoboMME: Benchmarking and Understanding Memory for Robotic Generalist Policies](../2026/ICML/2026_ICML_RoboMME-Benchmarking-and-Understanding-Memory-for-Robotic/01_overview.md) | 2026 / ICML | `ABSTRACT_CHECKED` |
| NEXT | [Beyond Sight: Finetuning Generalist Robot Policies with Heterogeneous Sensors via Language Grounding](../2025/ICRA/2025_ICRA_Beyond-Sight-Finetuning-Generalist-Robot-Policies-with-Het/01_overview.md) | 2025 / ICRA | `ABSTRACT_CHECKED` |
| NEXT | [RoboArena: Distributed Real-World Evaluation of Generalist Robot Policies](../2025/CoRL/2025_CoRL_RoboArena-Distributed-Real-World-Evaluation-of-Generalist/01_overview.md) | 2025 / CoRL | `ABSTRACT_CHECKED` |
| NEXT | [A Taxonomy for Evaluating Generalist Robot Manipulation Policies](../2026/RA-L/2026_RA-L_A-Taxonomy-for-Evaluating-Generalist-Robot-Manipulation-Po/01_overview.md) | 2026 / RA-L | `ABSTRACT_CHECKED` |
| NEXT | [Gen2Act: Human Video Generation in Novel Scenarios enables Generalizable Robot Manipulation](../2025/CoRL/2025_CoRL_Gen2Act-Human-Video-Generation-in-Novel-Scenarios-enables/01_overview.md) | 2025 / CoRL | `ABSTRACT_CHECKED` |
| NEXT | [Mobility VLA: Multimodal Instruction Navigation with Long-Context VLMs and Topological Graphs](../2024/CoRL/2024_CoRL_Mobility-VLA-Multimodal-Instruction-Navigation-with-Long-C/01_overview.md) | 2024 / CoRL | `ABSTRACT_CHECKED` |
| NEXT | [Behavior-Skill: A Fine-Grained Benchmark for Evaluating Vision-Language-Action Policies in Long-Horizon Tasks](../2026/arXiv/2026_arXiv_Behavior-Skill-A-Fine-Grained-Benchmark-for-Evaluating-Vis/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [ReSteer: Quantifying and Refining the Steerability of Multitask Robot Policies](../2026/RSS/2026_RSS_ReSteer-Quantifying-and-Refining-the-Steerability-of-Multi/01_overview.md) | 2026 / RSS | `ABSTRACT_CHECKED` |
| NEXT | [Causeway: Restoring Task Accessibility for Instruction Switching in VLA Policies](../2026/arXiv/2026_arXiv_Causeway-Restoring-Task-Accessibility-for-Instruction-Swit/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [Do VLAs Really Follow Instructions? Diagnosing How-Level Instruction Following in Vision-Language-Action Models](../2026/arXiv/2026_arXiv_Do-VLAs-Really-Follow-Instructions-Diagnosing-How-Level-In/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [ClevrSkills: Compositional Language And Visual Reasoning in Robotics](../2024/NeurIPS/2024_NeurIPS_ClevrSkills-Compositional-Language-And-Visual-Reasoning-in/01_overview.md) | 2024 / NeurIPS | `ABSTRACT_CHECKED` |
| NEXT | [Spa-Bench: A Real-Robot Benchmark for Spatial Grounding in Vision-Language-Action Models](../2026/arXiv/2026_arXiv_Spa-Bench-A-Real-Robot-Benchmark-for-Spatial-Grounding-in/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [RICL: Adding In-Context Adaptability to Pre-Trained Vision-Language-Action Models](../2025/CoRL/2025_CoRL_RICL-Adding-In-Context-Adaptability-to-Pre-Trained-Vision/01_overview.md) | 2025 / CoRL | `ABSTRACT_CHECKED` |
| NEXT | [Scaling up Memory for Robotic Control via Experience Retrieval](../2026/ICLR/2026_ICLR_Scaling-up-Memory-for-Robotic-Control-via-Experience-Retri/01_overview.md) | 2026 / ICLR | `ABSTRACT_CHECKED` |
| NEXT | [LIBERO-X: Robustness Litmus for Vision-Language-Action Models](../2026/RSS/2026_RSS_LIBERO-X-Robustness-Litmus-for-Vision-Language-Action-Mode/01_overview.md) | 2026 / RSS | `ABSTRACT_CHECKED` |
| NEXT | [Learning Native Continuation for Action Chunking Flow Policies](../2026/RSS/2026_RSS_Learning-Native-Continuation-for-Action-Chunking-Flow-Poli/01_overview.md) | 2026 / RSS | `ABSTRACT_CHECKED` |
| NEXT | [Stable Language Guidance for Vision–Language–Action Models](../2026/ACL/2026_ACL_Stable-Language-Guidance-for-VisionLanguageAction-Models/01_overview.md) | 2026 / ACL | `ABSTRACT_CHECKED` |
| NEXT | [Self-Improving Vision-Language-Action Models with Data Generation via Residual RL](../2026/ICLR/2026_ICLR_Self-Improving-Vision-Language-Action-Models-with-Data-Gen/01_overview.md) | 2026 / ICLR | `FULL_TEXT_CHECKED` |
| NEXT | [Object-Centric Residual RL for Zero-Shot Sim-to-Real VLA Enhancement](../2026/CoRL/2026_CoRL_Object-Centric-Residual-RL-for-Zero-Shot-Sim-to-Real-VLA-E/01_overview.md) | 2026 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [EXPO-FT: Sample-Efficient Reinforcement Learning Finetuning for Vision-Language-Action Models](../2026/CoRL/2026_CoRL_EXPO-FT-Sample-Efficient-Reinforcement-Learning-Finetuning/01_overview.md) | 2026 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [Beyond Appearance Shifts: Task-Semantic Action Calibration for VLA Models](../2026/NeurIPS/2026_NeurIPS_Beyond-Appearance-Shifts-Task-Semantic-Action-Calibration/01_overview.md) | 2026 / NeurIPS | `FULL_TEXT_CHECKED` |
| NEXT | [Not All Features Are Created Equal: A Mechanistic Study of Vision-Language-Action Models](../2026/NeurIPS/2026_NeurIPS_Not-All-Features-Are-Created-Equal-A-Mechanistic-Study-of/01_overview.md) | 2026 / NeurIPS | `FULL_TEXT_CHECKED` |
| NEXT | [Embodied Interpretability: Linking Causal Understanding to Generalization in Vision-Language-Action Models](../2026/ICML/2026_ICML_Embodied-Interpretability-Linking-Causal-Understanding-to/01_overview.md) | 2026 / ICML | `ABSTRACT_CHECKED` |
| NEXT | [RobustVLA: Robustness-Aware Reinforcement Post-Training for Vision-Language-Action Models](../2025/arXiv/2025_arXiv_RobustVLA-Robustness-Aware-Reinforcement-Post-Training-for/01_overview.md) | 2025 / arXiv | `FULL_TEXT_CHECKED` |
| NEXT | [CHORUS: Decentralized Multi-Embodiment Collaboration with One VLA Policy](../2026/CoRL/2026_CoRL_CHORUS-Decentralized-Multi-Embodiment-Collaboration-with-O/01_overview.md) | 2026 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [Cooperative Multi-Agent Vision-Language-Action Models via Reinforced Fine Tuning](../2026/arXiv/2026_arXiv_Cooperative-Multi-Agent-Vision-Language-Action-Models-via/01_overview.md) | 2026 / arXiv | `FULL_TEXT_CHECKED` |
| NEXT | [RA-VLA: Retrieval-Augmented VLA for Test-Time Adaptation](../2026/ICML/2026_ICML_RA-VLA-Retrieval-Augmented-VLA-for-Test-Time-Adaptation/01_overview.md) | 2026 / ICML | `ABSTRACT_CHECKED` |
| NEXT | [When Does Retrieval Help? A Study of In-Context Adaptation in Vision-Language-Action Models](../2026/arXiv/2026_arXiv_When-Does-Retrieval-Help-A-Study-of-In-Context-Adaptation/01_overview.md) | 2026 / arXiv | `FULL_TEXT_CHECKED` |
| NEXT | [Beyond Reconstruction: What Matters in Action Tokenization for Robot Policies?](../2026/arXiv/2026_arXiv_Beyond-Reconstruction-What-Matters-in-Action-Tokenization/01_overview.md) | 2026 / arXiv | `FULL_TEXT_CHECKED` |
| NEXT | [LongNav-R1: Horizon-Adaptive Multi-Turn RL for Long-Horizon VLA Navigation](../2026/RSS/2026_RSS_LongNav-R1-Horizon-Adaptive-Multi-Turn-RL-for-Long-Horizon/01_overview.md) | 2026 / RSS | `ABSTRACT_CHECKED` |
| NEXT | [Visual Verification Enables Inference-time Steering and Autonomous Policy Improvement](../2026/RSS/2026_RSS_Visual-Verification-Enables-Inference-time-Steering-and-Au/01_overview.md) | 2026 / RSS | `ABSTRACT_CHECKED` |
| NEXT | [Towards Long-Lived Robots: Continual Learning VLA Models via Reinforcement Fine-Tuning](../2026/RSS/2026_RSS_Towards-Long-Lived-Robots-Continual-Learning-VLA-Models-vi/01_overview.md) | 2026 / RSS | `ABSTRACT_CHECKED` |
| NEXT | [LDA-1B: Scaling Latent Dynamics Action Model via Universal Embodied Data Ingestion](../2026/RSS/2026_RSS_LDA-1B-Scaling-Latent-Dynamics-Action-Model-via-Universal/01_overview.md) | 2026 / RSS | `ABSTRACT_CHECKED` |
| NEXT | [ControlVLA: Few-shot Object-centric Adaptation for Pre-trained Vision-Language-Action Models](../2025/CoRL/2025_CoRL_ControlVLA-Few-shot-Object-centric-Adaptation-for-Pre-trai/01_overview.md) | 2025 / CoRL | `ABSTRACT_CHECKED` |
| NEXT | [SRPO: Self-Referential Policy Optimization for Vision-Language-Action Models](../2026/CVPR/2026_CVPR_SRPO-Self-Referential-Policy-Optimization-for-Vision-Langu/01_overview.md) | 2026 / CVPR | `ABSTRACT_CHECKED` |
| NEXT | [Joint-Aligned Latent Action: Towards Scalable VLA Pretraining in the Wild](../2026/CVPR/2026_CVPR_Joint-Aligned-Latent-Action-Towards-Scalable-VLA-Pretraini/01_overview.md) | 2026 / CVPR | `ABSTRACT_CHECKED` |
| NEXT | [RehearseVLA: Simulated Post-Training for VLAs with Physically-Consistent World Model](../2026/CVPR/2026_CVPR_RehearseVLA-Simulated-Post-Training-for-VLAs-with-Physical/01_overview.md) | 2026 / CVPR | `ABSTRACT_CHECKED` |
| NEXT | [Contrast Sets for Evaluating Language-Guided Robot Policies](../2024/CoRL/2024_CoRL_Contrast-Sets-for-Evaluating-Language-Guided-Robot-Policie/01_overview.md) | 2024 / CoRL | `ABSTRACT_CHECKED` |
| NEXT | [Fast-ThinkAct: Efficient Vision-Language-Action Reasoning via Verbalizable Latent Planning](../2026/CVPR/2026_CVPR_Fast-ThinkAct-Efficient-Vision-Language-Action-Reasoning-v/01_overview.md) | 2026 / CVPR | `ABSTRACT_CHECKED` |
| NEXT | [MM-ACT: Learn from Multimodal Parallel Generation to Act](../2026/CVPR/2026_CVPR_MM-ACT-Learn-from-Multimodal-Parallel-Generation-to-Act/01_overview.md) | 2026 / CVPR | `ABSTRACT_CHECKED` |
| NEXT | [EvoVLA: Self-evolving Vision-Language-Action Model](../2026/ECCV/2026_ECCV_EvoVLA-Self-evolving-Vision-Language-Action-Model/01_overview.md) | 2026 / ECCV | `ABSTRACT_CHECKED` |
| NEXT | [Restoring Linguistic Grounding in VLA Models via Train-Free Attention Recalibration](../2026/ECCV/2026_ECCV_Restoring-Linguistic-Grounding-in-VLA-Models-via-Train-Fre/01_overview.md) | 2026 / ECCV | `ABSTRACT_CHECKED` |
| NEXT | [VLA-R1: Enhancing Reasoning in Vision-Language-Action Models](../2026/ECCV/2026_ECCV_VLA-R1-Enhancing-Reasoning-in-Vision-Language-Action-Model/01_overview.md) | 2026 / ECCV | `ABSTRACT_CHECKED` |
| NEXT | [MobileVLA-R1: Reinforcing Vision-Language-Action for Mobile Robots](../2026/ECCV/2026_ECCV_MobileVLA-R1-Reinforcing-Vision-Language-Action-for-Mobile/01_overview.md) | 2026 / ECCV | `ABSTRACT_CHECKED` |
| NEXT | [Scaling Verification Can Be More Effective than Scaling Policy Learning for Vision-Language-Action Alignment](../2026/ECCV/2026_ECCV_Scaling-Verification-Can-Be-More-Effective-than-Scaling-Po/01_overview.md) | 2026 / ECCV | `ABSTRACT_CHECKED` |
| NEXT | [GRAD-NAV++: Vision-Language Model Enabled Visual Drone Navigation With Gaussian Radiance Fields and Differentiable Dynamics](../2026/RA-L/2026_RA-L_GRAD-NAV%2B%2B-Vision-Language-Model-Enabled-Visual-Drone-Navi/01_overview.md) | 2026 / RA-L | `ABSTRACT_CHECKED` |
| NEXT | [TacCoRL: Integrating Tactile Feedback into VLA via Simulation](../2026/CoRL/2026_CoRL_TacCoRL-Integrating-Tactile-Feedback-into-VLA-via-Simulati/01_overview.md) | 2026 / CoRL | `ABSTRACT_CHECKED` |
| NEXT | [CompVLA: A Variable Compliance Vision-Language-Action Model for Contact-rich Manipulation](../2026/CoRL/2026_CoRL_CompVLA-A-Variable-Compliance-Vision-Language-Action-Model/01_overview.md) | 2026 / CoRL | `ABSTRACT_CHECKED` |
| NEXT | [TORL-VLA: Tactile Guided Online Reinforcement Learning for Contact-Rich Manipulation](../2026/arXiv/2026_arXiv_TORL-VLA-Tactile-Guided-Online-Reinforcement-Learning-for/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [ForceRFT: Refining VLA Actions through Force-Guided Residual Reinforcement Learning](../2026/arXiv/2026_arXiv_ForceRFT-Refining-VLA-Actions-through-Force-Guided-Residua/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [Facet-0: A Robotic Foundation Model for Contact-Rich Precise Manipulation](../2026/arXiv/2026_arXiv_Facet-0-A-Robotic-Foundation-Model-for-Contact-Rich-Precis/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [πRL: Online RL Fine-tuning for Flow-based Vision-Language-Action Models](../2025/arXiv/2025_arXiv_piRL-Online-RL-Fine-tuning-for-Flow-based-Vision-Language/01_overview.md) | 2025 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [Breaking Lock-In: Preserving Steerability under Low-Data VLA Post-Training](../2026/arXiv/2026_arXiv_Breaking-Lock-In-Preserving-Steerability-under-Low-Data-VL/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [TEMPO: Semantic-Action Decoupled RL Post-Training for Vision-Language-Action Models](../2026/arXiv/2026_arXiv_TEMPO-Semantic-Action-Decoupled-RL-Post-Training-for-Visio/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [When Vision Overrides Language: Evaluating and Mitigating Counterfactual Failures in VLAs](../2026/CoRL/2026_CoRL_When-Vision-Overrides-Language-Evaluating-and-Mitigating-C/01_overview.md) | 2026 / CoRL | `ABSTRACT_CHECKED` |
| NEXT | [Trajectory-Level Continuous Action Representation for Robotic Manipulation](../2026/ECCV/2026_ECCV_Trajectory-Level-Continuous-Action-Representation-for-Robo/01_overview.md) | 2026 / ECCV | `ABSTRACT_CHECKED` |
| NEXT | [Is Your Robot's Memory Just a Clock? Temporal Shortcuts in Memory-Augmented VLA Policies](../2026/arXiv/2026_arXiv_Is-Your-Robot-s-Memory-Just-a-Clock-Temporal-Shortcuts-in/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [Act2Goal: From World Model To General Goal-conditioned Policy](../2026/RSS/2026_RSS_Act2Goal-From-World-Model-To-General-Goal-conditioned-Poli/01_overview.md) | 2026 / RSS | `ABSTRACT_CHECKED` |
| NEXT | [AC2-VLA: Action-Context-Aware Adaptive Computation in Vision-Language-Action Models for Efficient Robotic Manipulation](../2026/IJCAI/2026_IJCAI_AC2-VLA-Action-Context-Aware-Adaptive-Computation-in-Visio/01_overview.md) | 2026 / IJCAI | `ABSTRACT_CHECKED` |
| NEXT | [WCM: A World Critic Model for Vision-Language-Action Reinforcement Learning](../2026/arXiv/2026_arXiv_WCM-A-World-Critic-Model-for-Vision-Language-Action-Reinfo/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [Reinforcement Learning for Real-Time Vision-Language-Action Policies](../2026/arXiv/2026_arXiv_Reinforcement-Learning-for-Real-Time-Vision-Language-Actio/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [RoboAlign: Learning Test-Time Reasoning for Language-Action Alignment in Vision-Language-Action Models](../2026/arXiv/2026_arXiv_RoboAlign-Learning-Test-Time-Reasoning-for-Language-Action/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [STARE-VLA: Progressive Stage-Aware Reinforcement for Fine-Tuning Vision-Language-Action Models](../2025/arXiv/2025_arXiv_STARE-VLA-Progressive-Stage-Aware-Reinforcement-for-Fine-T/01_overview.md) | 2025 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [Ψ₀: An Open Foundation Model Towards Universal Humanoid Loco-Manipulation](../2026/RSS/2026_RSS_An-Open-Foundation-Model-Towards-Universal-Humanoid-Loco-M/01_overview.md) | 2026 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [Universal Pose Pretraining for Generalizable Vision-Language-Action Policies](../2026/RSS/2026_RSS_Universal-Pose-Pretraining-for-Generalizable-Vision-Langua/01_overview.md) | 2026 / RSS | `ABSTRACT_CHECKED` |
| NEXT | [GeoPredict: Leveraging Predictive Kinematics and 3D Gaussian Geometry for Precise VLA Manipulation](../2026/CVPR/2026_CVPR_GeoPredict-Leveraging-Predictive-Kinematics-and-3D-Gaussia/01_overview.md) | 2026 / CVPR | `ABSTRACT_CHECKED` |
| NEXT | [ReconVLA: Reconstructive Vision-Language-Action Model as Effective Robot Perceiver](../2026/AAAI/2026_AAAI_ReconVLA-Reconstructive-Vision-Language-Action-Model-as-Ef/01_overview.md) | 2026 / AAAI | `ABSTRACT_CHECKED` |
| NEXT | [StructRL: Structured Action-Space Exploration for Flow-Based VLAs](../2026/arXiv/2026_arXiv_StructRL-Structured-Action-Space-Exploration-for-Flow-Base/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [SaPaVe: Towards Active Perception and Manipulation in Vision-Language Action Models for Robotics](../2026/CVPR/2026_CVPR_SaPaVe-Towards-Active-Perception-and-Manipulation-in-Visio/01_overview.md) | 2026 / CVPR | `FULL_TEXT_CHECKED` |
| NEXT | [Look Before You Act: Bridging Active Perception and Vision-Language-Action Models via Observation-Aligned Data Adaptation](../2026/arXiv/2026_arXiv_Look-Before-You-Act-Bridging-Active-Perception-and-Vision/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [Understanding the Impact of Geometric Foundation Models on Vision-Language-Action Models](../2026/ECCV/2026_ECCV_Understanding-the-Impact-of-Geometric-Foundation-Models-on/01_overview.md) | 2026 / ECCV | `ABSTRACT_CHECKED` |
| NEXT | [PRISM: Precision Forcing for Generalist Vision-Language-Action Policies](../2026/arXiv/2026_arXiv_PRISM-Precision-Forcing-for-Generalist-Vision-Language-Act/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [DeeR-VLA: Dynamic Inference of Multimodal Large Language Models for Efficient Robot Execution](../2024/NeurIPS/2024_NeurIPS_DeeR-VLA-Dynamic-Inference-of-Multimodal-Large-Language-Mo/01_overview.md) | 2024 / NeurIPS | `FULL_TEXT_CHECKED` |
| NEXT | [Improving Vision-Language-Action Model with Online Reinforcement Learning](../2025/ICRA/2025_ICRA_Improving-Vision-Language-Action-Model-with-Online-Reinfor/01_overview.md) | 2025 / ICRA | `FULL_TEXT_CHECKED` |
| NEXT | [MoRE: Unlocking Scalability in Reinforcement Learning for Quadruped Vision-Language-Action Models](../2025/ICRA/2025_ICRA_MoRE-Unlocking-Scalability-in-Reinforcement-Learning-for-Q/01_overview.md) | 2025 / ICRA | `FULL_TEXT_CHECKED` |
| NEXT | [MEM: Multi-Scale Embodied Memory for Vision Language Action Models](../2026/CoRL/2026_CoRL_MEM-Multi-Scale-Embodied-Memory-for-Vision-Language-Action/01_overview.md) | 2026 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [RoboMonkey: Scaling Test-Time Sampling and Verification for Vision-Language-Action Models](../2025/CoRL/2025_CoRL_RoboMonkey-Scaling-Test-Time-Sampling-and-Verification-for/01_overview.md) | 2025 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [LADDER: A Long-Horizon Robot Manipulation Benchmark](../2026/arXiv/2026_arXiv_LADDER-A-Long-Horizon-Robot-Manipulation-Benchmark/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [See Selectively, Act Adaptively: Dual-Level Structural Decomposition for Bimanual Robot Manipulation](../2026/arXiv/2026_arXiv_See-Selectively-Act-Adaptively-Dual-Level-Structural-Decom/01_overview.md) | 2026 / arXiv | `FULL_TEXT_CHECKED` |

<!-- READING_QUEUE:END -->

## Historical curation — 2026-09-02

아래는 해당 날짜의 변경 이력이다. 현재 membership과 수량은 위 generated queue를 따른다.

`ReKep`, `VoxAct-B`, `3DS-VLA`, `GraspVLA`, `Long-VLA`, `RDT-1B`, `AHA`를 `REFERENCE→NEXT`로, `SIMPACT`를 `ARCHIVE→NEXT`로 반영했다. 새 queue는 spatial/action representation, bimanual and long-horizon execution, grasp pretraining, failure reasoning, simulation-in-loop planning을 VLA의 실제 robot interface 관점에서 비교한다.

## Comparison Matrix

> Matrix maturity: `CURATION-SEED`. 읽는 법은 [절별 근거 수준](./README.md#절별-근거-수준)에 있다.

| Paper | Year / Venue | Role | Facets | Problem | State / action / objective / timing | Why included / TL;DR | Evaluation (setup; data/split; metric; real/trials) | Evidence / source | Failure / assumption | Reusable idea |
|---|---|---|---|---|---|---|---|---|---|---|
| [Gato](../2022/TMLR/2022_TMLR_A-Generalist-Agent/01_overview.md) | 2022 / arXiv | foundation; generalist policy | multi-domain; text+vision+control; sim/real; autoregressive tokens | one transformer across heterogeneous modalities and tasks | context-window serialized state; shared discrete/continuous action tokens; next-token objective; domain-dependent loop | observation/action serialization을 generalist policy의 설계 변수로 만든 기준점 | multi-domain and robot arm tasks; data/split=UNVERIFIED; metric=task/control performance; real/sim=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | mixture interference, token precision, specialist gap | tokenization과 action precision을 분리 |
| [AutoRT](../2024/arXiv/2024_arXiv_AutoRT-Embodied-Foundation-Models-for-Large-Scale-Orchestr/01_overview.md) | 2024 / arXiv | data engine; system | multi-robot; language+scene; real; task orchestration | foundation-model task proposal and robot-fleet orchestration | scene/task/safety context; language task selection and policy invocation; data-collection objective; task timescale | policy quality와 data-engine task selection을 분리하는 system 기준 | multi-robot collection; data/split=UNVERIFIED; metric=deployment/data yield; real=yes/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | hallucinated/unsafe tasks, oversight, policy coverage | data collection을 policy evaluation과 분리 |
| [RT-1](../2023/RSS/2023_RSS_RT-1-Robotics-Transformer-for-Real-World-Control-at-Scale/01_overview.md) | 2022 / arXiv | foundation; policy | arm; image+language; real; action tokens | scalable image-language-conditioned robot control | implicit visual state; discretized action sequence; behavior cloning; chunked closed loop | transformer policy scaling과 real-robot data의 기준점 | multi-task manipulation; data/split=task/object generalization; metric=success/robustness; real=yes/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | tokenization, data concentration, recovery | action tokenization과 recovery를 별도 측정 |
| [Open X-Embodiment](../2024/ICRA/2024_ICRA_Open-X-Embodiment-Robotic-Learning-Datasets-and-RT-X-Model/01_overview.md) | 2024 / ICRA | dataset; foundation | heterogeneous robots; multimodal; real; data scaling | shared learning substrate across robot datasets | embodiment-dependent observations; normalized action interface; cross-dataset pretraining; chunked policy loop | heterogeneous data와 action normalization을 비교하는 dataset 기준 | multi-dataset robot tasks; data/split=dataset/task splits; metric=transfer/success; real=yes/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | embodiment imbalance, inconsistent action semantics, data attribution | data mixture와 adapter 효과를 분리 |
| [Octo](../2024/RSS/2024_RSS_Octo-An-Open-Source-Generalist-Robot-Policy/01_overview.md) | 2024 / RSS | policy; foundation | heterogeneous robots; multimodal; real/sim; generalist policy | open generalist policy conditioned on diverse robot data | multimodal observations with adapters; shared action interface; behavior cloning/pretraining; policy chunks | open-weight generalist policy의 reproducible 기준점 | downstream manipulation; data/split=task/embodiment splits; metric=success/transfer; real/sim=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | embodiment adapter, data mixture, short horizon | shared interface와 adaptation을 분리 |
| [OpenVLA](../2024/CoRL/2024_CoRL_OpenVLA-An-Open-Source-Vision-Language-Action-Model/01_overview.md) | 2024 / CoRL | policy; foundation | arm; vision+language; real/sim; autoregressive action | open VLA for robot manipulation | pretrained VLM features and robot observation; action tokens; pretrain/fine-tune objective; chunked execution | open baseline에서 success와 reproducibility를 비교 | manipulation; data/split=task/embodiment splits; metric=success; real/sim=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | fine-tuning recipe, action tokenization, contact feedback | open baseline protocol 고정 |
| [OpenVLA-OFT](../2025/RSS/2025_RSS_Fine-Tuning-Vision-Language-Action-Models-Optimizing-Speed/01_overview.md) | 2025 / RSS | method; deployment | arm; vision+language; real; action decoding | deployment-oriented VLA fine-tuning for faster inference | VLM features and robot observations; continuous/parallel action decoding; fine-tuning objective; lower-latency loop | inference speed와 task success의 trade-off를 드러내는 extension | manipulation; data/split=downstream tasks; metric=success/latency; real=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | recipe confound, speed-quality trade-off, hardware dependence | latency를 architecture와 분리 |
| [π0](../2025/RSS/2025_RSS_pi0-A-Vision-Language-Action-Flow-Model-for-General-Robot/01_overview.md) | 2025 / RSS | foundation; policy | heterogeneous robots; image+language+proprioception; real; flow action chunks | flow-based generalist robot action generation | multimodal context; continuous flow action chunk; flow matching objective; chunked closed loop | action representation과 heterogeneous embodiment를 연결하는 current reference | dexterous/manipulation tasks; data/split=task/embodiment splits; metric=success/transfer; real=yes/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | chunk latency, data imbalance, contact feedback | flow action과 feedback rate를 함께 평가 |
| [FAST](../2025/RSS/2025_RSS_FAST-Efficient-Action-Tokenization-for-Vision-Language-Act/01_overview.md) | 2025 / RSS | method; action representation | robot; action sequence; real/sim; tokenization | efficient action tokenization for VLA inference | action sequence; compressed frequency-aware tokens; token prediction objective; high-rate decoding | action compression이 control frequency를 바꾸는 지점 | robot manipulation; data/split=UNVERIFIED; metric=latency/success; real/sim=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | compression discards transients, codec dependence, latency | token budget과 contact feedback을 함께 기록 |
| [RT-H](../2024/Robotics-Science-and-Sys/2024_Robotics-Science-and-Sys_RT-H-Action-Hierarchies-Using-Language/01_overview.md) | 2024 / Robotics: Science and Systems | policy; hierarchy | arm; image+language; real; hierarchical action | language-conditioned policy with intermediate motion layer | visual/instruction state; language motion command to robot action; hierarchical imitation; high-level plus action loop | language-to-motion command contract을 명시한 hierarchy 기준 | real manipulation; data/split=UNVERIFIED; metric=generalization/intervention; real=yes/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | hierarchy granularity, ambiguity, latency | high-level semantic command와 low-level action 분리 |
| [Gemini Robotics](../2025/arXiv/2025_arXiv_Gemini-Robotics-Bringing-AI-into-the-Physical-World/01_overview.md) | 2025 / arXiv | foundation; system | multiple robots; multimodal; real; embodied reasoning | proprietary embodied reasoning and action family | multimodal semantic and robot state; dexterous action; pretraining/adaptation; deployment loop UNVERIFIED | closed foundation policy의 embodiment adaptation reference | cross-task/embodiment tasks; data/split=UNVERIFIED; metric=task success/transfer; real=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | reproducibility, data attribution, contact feedback, controller dependence | closed model과 open baseline의 protocol 분리 |
| [GR00T N1](../2025/arXiv/2025_arXiv_NVIDIA-Isaac-GR00T-N1-An-Open-Foundation-Model-for-Humanoi/01_overview.md) | 2025 / arXiv | foundation; policy | humanoid; multimodal; sim/real; action chunks | open-weight humanoid foundation policy | humanoid state and multimodal context; action chunk; pretraining/adaptation; controller-dependent loop | humanoid를 VLA embodiment와 whole-body interface로 연결 | humanoid tasks; data/split=UNVERIFIED; metric=task/transfer; real/sim=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | hardware/controller dependence, contact feedback, data coverage | embodiment adaptation contract을 고정 |
| [VoxPoser](../2023/CoRL/2023_CoRL_VoxPoser-Composable-3D-Value-Maps-for-Robotic-Manipulation/01_overview.md) | 2023 / CoRL | planner; system | arm; vision+language+3D; real/sim; planner-level | language-guided spatial manipulation through composable value maps | scene and language state; executable motion targets; prompted composition; planner timescale | VLA 위 explicit spatial value/planning layer의 기준 | manipulation tasks; data/split=task prompts; metric=task completion; real/sim=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | perception/value-map error, open-loop execution | semantic plan과 low-level controller를 분리 |
| [SayPlan](../2023/CoRL/2023_CoRL_SayPlan-Grounding-Large-Language-Models-using-3D-Scene-Gra/01_overview.md) | 2023 / CoRL | planner; system | mobile/manipulator; language+3D graph; real/sim; long-horizon | language planning grounded in 3D scene graphs | scene graph and instruction; skill/action plan; prompted planning; long-horizon replanning | language reasoning과 executable spatial plan의 interface | long-horizon manipulation/navigation; data/split=task scenes; metric=completion/plan validity; real/sim=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | predicate error, plan-execution gap, open-loop drift | scene graph와 action execution을 별도 평가 |
| [π0.5](../2025/CoRL/2025_CoRL_pi0.5-a-Vision-Language-Action-Model-with-Open-World-Gener/01_overview.md) | 2025 / CoRL | policy; foundation | heterogeneous robots; multimodal; real; long-horizon VLA | open-world generalist policy and task composition | multimodal context and robot state; continuous/chunked action; heterogeneous co-training; long-horizon loop | π0에서 open-world hierarchy와 generalization으로 확장된 frontier | open-world manipulation; data/split=task/embodiment splits; metric=generalization/success; real=yes/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | recovery/contact robustness, data attribution, hierarchy | high-level behavior context와 action chunk를 분리 |


## Dependency and Evolution

[OpenVLA 인용 계보](./OPENVLA_LINEAGE.md)는 원문 관련 연구와 기준선 표에서 확인한 선행·후속 관계를 모은다. 원본 모델을 미세조정한 경우, OFT를 거친 경우, 원본 성적만 비교에 쓴 경우를 표에서 확인할 수 있다.

아래 표는 VLA를 하나의 architecture 계보가 아니라 data, representation, planning과 feedback interface의 결합으로 읽기 위한 지도다. 직접 citation 관계는 정독 시 확인한다.

### Relation type index

| Chain anchor | Relation type | Interpretation |
|---|---|---|
| multimodal sequence modeling → Gato → PaLM-E/RT-2 → Gemini Robotics | foundation → policy → deployment | shared modality가 embodied reasoning/action으로 확장 |
| MPO → MT-Opt → AutoRT → RT/Open-X ecosystem | optimization → data engine → deployment | policy improvement가 fleet data와 task orchestration으로 확장 |
| DAgger → RoboMimic/BC-Z → RT-1 → Open X/Octo/OpenVLA | data collection → policy/data scaling | imitation data가 multi-task·cross-embodiment policy로 확장 |
| CLIP/CLIPort → PaLM-E/RT-2 → π0 → π0.5 | representation → action interface → deployment | language-vision prior가 flow action과 open-world control로 확장 |
| DDPM/Flow Matching → Diffusion Policy/π0 → FAST | generative formulation → action representation → deployment | action generation이 chunk compression과 inference efficiency로 확장 |
| OpenVLA → OpenVLA-OFT | policy → deployment | autoregressive baseline이 lower-latency execution으로 확장 |
| RT-1/RT-2 → RT-H | flat action → hierarchy/interface | intermediate language-motion concept이 action hierarchy로 연결 |
| Open X-Embodiment/generalist policy → GR00T N1 | data scaling → embodiment adaptation | heterogeneous data가 humanoid action interface로 특화 |
| Inner Monologue/VoxPoser/SayPlan → AtomicVLA/PALM/MomaGraph | planner → skill/memory interface | external planning이 atomic skill, progress, persistent memory로 이동 |
| PointNet → RVT/SUGAR → PointVLA/Any3D/ActiveVLA → AVA-VLA | representation → active policy | 3D input이 action-conditioned perception으로 확장 |
| generalist VLA → SAFE → FLARE/FaultEval | evaluation → safety/recovery interface | alert가 diagnosis·correction protocol로 확장 |
| spatial memory → retrieval/HALO | memory → deployment | persistent state가 task-relevant retrieval로 정리 |
| generalist benchmarks → LIBERO/CALVIN/FurnitureBench → VLA-Arena | benchmark → evaluation | clean success가 stress·safety·long-horizon evaluation으로 확장 |

| Foundation → transition → frontier | 계승·변화 | 아직 확인할 경계 |
|---|---|---|
| multimodal sequence modeling → [Gato](../2022/TMLR/2022_TMLR_A-Generalist-Agent/01_overview.md) → [PaLM-E](../2023/ICML/2023_ICML_PaLM-E-An-Embodied-Multimodal-Language-Model/01_overview.md) / [RT-2](../2023/CoRL/2023_CoRL_RT-2-Vision-Language-Action-Models-Transfer-Web-Knowledge/01_overview.md) → [Gemini Robotics](../2025/arXiv/2025_arXiv_Gemini-Robotics-Bringing-AI-into-the-Physical-World/01_overview.md) | heterogeneous modality/action tokenization에서 embodied multimodal representation, web knowledge transfer와 dedicated embodied reasoning/action model로 확장된다. | broad semantic competence가 contact precision, latency와 recovery competence로 전달되는가 |
| [MPO](../2011-2020/ICLR/2018_ICLR_Maximum-a-Posteriori-Policy-Optimisation/01_overview.md) → [MT-Opt](../2021/arXiv/2021_arXiv_MT-Opt-Continuous-Multi-Task-Robotic-Reinforcement-Learnin/01_overview.md) → [AutoRT](../2024/arXiv/2024_arXiv_AutoRT-Embodied-Foundation-Models-for-Large-Scale-Orchestr/01_overview.md) → RT/Open-X data ecosystem | off-policy multi-task improvement에서 robot-fleet data sharing과 foundation-model-based task orchestration으로 확장된다. | task proposer, safety filter, behavior policy와 data mixture 중 downstream VLA gain을 무엇이 만드는가 |
| [DAgger](../2011-2020/AISTATS/2011_AISTATS_A-Reduction-of-Imitation-Learning-and-Structured-Predictio/01_overview.md) → [RoboMimic](../2021/CoRL/2021_CoRL_What-Matters-in-Learning-from-Offline-Human-Demonstrations/01_overview.md) / [BC-Z](../2021/CoRL/2021_CoRL_BC-Z-Zero-Shot-Task-Generalization-with-Robotic-Imitation/01_overview.md) → [RT-1](../2023/RSS/2023_RSS_RT-1-Robotics-Transformer-for-Real-World-Control-at-Scale/01_overview.md) → [Open X-Embodiment](../2024/ICRA/2024_ICRA_Open-X-Embodiment-Robotic-Learning-Datasets-and-RT-X-Model/01_overview.md) / [Octo](../2024/RSS/2024_RSS_Octo-An-Open-Source-Generalist-Robot-Policy/01_overview.md) / [OpenVLA](../2024/CoRL/2024_CoRL_OpenVLA-An-Open-Source-Vision-Language-Action-Model/01_overview.md) | reproducible imitation learning에서 language-conditioned multi-task data, 대규모 transformer policy와 cross-embodiment pretraining으로 확장된다. | data volume, web prior, action interface와 embodiment adaptation의 기여를 분리할 수 있는가 |
| [CLIP](../2021/ICML/2021_ICML_Learning-Transferable-Visual-Models-From-Natural-Language/01_overview.md) / [CLIPort](../2021/CoRL/2021_CoRL_CLIPort-What-and-Where-Pathways-for-Robotic-Manipulation/01_overview.md) → [PaLM-E](../2023/ICML/2023_ICML_PaLM-E-An-Embodied-Multimodal-Language-Model/01_overview.md) / [RT-2](../2023/CoRL/2023_CoRL_RT-2-Vision-Language-Action-Models-Transfer-Web-Knowledge/01_overview.md) → [π0](../2025/RSS/2025_RSS_pi0-A-Vision-Language-Action-Flow-Model-for-General-Robot/01_overview.md) → [π0.5](../2025/CoRL/2025_CoRL_pi0.5-a-Vision-Language-Action-Model-with-Open-World-Gener/01_overview.md) | language–vision representation을 spatial manipulation과 embodied token에 연결하고, flow-matching action expert와 heterogeneous co-training을 long-horizon open-world deployment로 확장한다. | semantic generalization이 precise control, contact와 recovery에 실제로 전달되는가 |
| [DDPM](../2011-2020/NeurIPS/2020_NeurIPS_Denoising-Diffusion-Probabilistic-Models/01_overview.md) / [Flow Matching](../2023/ICLR/2023_ICLR_Flow-Matching-for-Generative-Modeling/01_overview.md) → [Diffusion Policy](../2023/RSS/2023_RSS_Diffusion-Policy-Visuomotor-Policy-Learning-via-Action-Dif/01_overview.md) / π0 → [FAST](../2025/RSS/2025_RSS_FAST-Efficient-Action-Tokenization-for-Vision-Language-Act/01_overview.md) | continuous action generation과 action chunking에서 시작해, 고주파 action sequence의 압축 tokenization으로 inference 및 학습 효율을 개선한다. | token compression이 빠른 feedback와 contact discontinuity를 얼마나 보존하는가 |
| [OpenVLA](../2024/CoRL/2024_CoRL_OpenVLA-An-Open-Source-Vision-Language-Action-Model/01_overview.md) → [OpenVLA-OFT](../2025/RSS/2025_RSS_Fine-Tuning-Vision-Language-Action-Models-Optimizing-Speed/01_overview.md) | 범용 autoregressive action prediction을 parallel decoding, continuous action representation과 fine-tuning recipe로 바꾸어 deployment speed와 success를 높인다. | 효율 개선이 unseen embodiment와 long-horizon recovery에서도 유지되는가 |
| [RT-1](../2023/RSS/2023_RSS_RT-1-Robotics-Transformer-for-Real-World-Control-at-Scale/01_overview.md) / [RT-2](../2023/CoRL/2023_CoRL_RT-2-Vision-Language-Action-Models-Transfer-Web-Knowledge/01_overview.md) → [RT-H](../2024/Robotics-Science-and-Sys/2024_Robotics-Science-and-Sys_RT-H-Action-Hierarchies-Using-Language/01_overview.md) | flat token/action prediction에 intermediate language motion concept을 넣어 action hierarchy와 human correction interface를 만든다. | language option이 실제 contact phase, termination과 recoverability를 충분히 구분하는가 |
| Open X-Embodiment/generalist action policy → [GR00T N1](../2025/arXiv/2025_arXiv_NVIDIA-Isaac-GR00T-N1-An-Open-Foundation-Model-for-Humanoi/01_overview.md) | heterogeneous robot-data pretraining을 humanoid bimanual action과 embodiment adaptation에 특화한다. | high-level VLA와 locomotion/whole-body controller 사이의 state, rate와 safety contract가 공개·재현 가능한가 |
| [Inner Monologue](../2022/CoRL/2022_CoRL_Inner-Monologue-Embodied-Reasoning-through-Planning-with-L/01_overview.md) / [VoxPoser](../2023/CoRL/2023_CoRL_VoxPoser-Composable-3D-Value-Maps-for-Robotic-Manipulation/01_overview.md) / [SayPlan](../2023/CoRL/2023_CoRL_SayPlan-Grounding-Large-Language-Models-using-3D-Scene-Gra/01_overview.md) → [AtomicVLA](../2026/CVPR/2026_CVPR_AtomicVLA-Unlocking-the-Potential-of-Atomic-Skill-Learning/01_overview.md) / [PALM](../2026/CVPR/2026_CVPR_PALM-Progress-Aware-Policy-Learning-via-Affordance-Reasoni/01_overview.md) / [MomaGraph](../2026/ICLR/2026_ICLR_MomaGraph-State-Aware-Unified-Scene-Graphs-with-Vision-Lan/01_overview.md) | 외부 language planner와 spatial affordance interface에서 atomic skill, progress state와 persistent scene graph를 내부화하는 방향으로 이동한다. | plan correctness와 execution progress가 contact-level feedback으로 닫히는가 |
| [PointNet](../2011-2020/CVPR/2017_CVPR_PointNet-Deep-Learning-on-Point-Sets-for-3D-Classification/01_overview.md) → [RVT](../2023/CoRL/2023_CoRL_RVT-Robotic-View-Transformer-for-3D-Object-Manipulation/01_overview.md) / [SUGAR](../2024/CVPR/2024_CVPR_SUGAR-Pre-training-3D-Visual-Representations-for-Robotics/01_overview.md) → [PointVLA](../2026/RA-L/2026_RA-L_PointVLA-Injecting-the-3D-World-into-Vision-Language-Actio/01_overview.md) / [Any3D-VLA](../2026/ICML/2026_ICML_Any3D-VLA-Enhancing-VLA-Robustness-via-Diverse-Point-Cloud/01_overview.md) / [ActiveVLA](../2026/CVPR/2026_CVPR_ActiveVLA-Injecting-Active-Perception-into-Vision-Language/01_overview.md) → [AVA-VLA](../2026/CVPR/2026_CVPR_AVA-VLA-Improving-Vision-Language-Action-Models-with-Activ/01_overview.md) | generic point-set encoding에서 manipulation-specific 3D pretraining, VLA input augmentation, action-conditioned view selection과 recurrent active attention으로 확장된다. | 추가 3D input·active attention의 이득이 geometry, sensor coverage, memory 또는 data augmentation 중 어디에서 오는가 |
| generalist VLA → [SAFE](../2025/NeurIPS/2025_NeurIPS_SAFE-Multitask-Failure-Detection-for-Vision-Language-Actio/01_overview.md) → [FLARE](../2026/CVPR/2026_CVPR_FLARE-A-Failure-Aware-Framework-for-Autonomous-Correction/01_overview.md) / [VLA-FixBench/FaultEval](../2026/ICML/2026_ICML_Can-VLMs-Diagnose-and-Recover-from-VLA-Manipulation-Faults/01_overview.md) | runtime alert에서 diagnosis와 correction protocol을 포함하는 failure-aware evaluation으로 확장된다. | detection timing, correction success와 intervention cost를 같은 protocol에서 비교할 수 있는가 |
| persistent spatial memory → [Spatial Memory](../2026/ICML/2026_ICML_Spatial-Memory-for-Out-of-Vision-Manipulation-in-Vision-La/01_overview.md) / [MomaGraph](../2026/ICLR/2026_ICLR_MomaGraph-State-Aware-Unified-Scene-Graphs-with-Vision-Lan/01_overview.md) → [Memory Retrieval/HALO](../2026/RSS/2026_RSS_Memory-Retrieval-in-Visuomotor-Policies-for-Long-Horizon-R/01_overview.md) | out-of-view state graph와 retrieval을 task-relevant sparse history로 정리해 long-horizon drift를 줄이는 방향이다. | retrieval confidence와 memory expiry가 phase transition·safety intervention을 실제로 개선하는가 |
| generalist VLA benchmarks → [LIBERO](../2023/NeurIPS/2023_NeurIPS_Benchmarking-Knowledge-Transfer-for-Lifelong-Robot-Learnin/01_overview.md) / [CALVIN](../2022/RA-L/2022_RA-L_CALVIN-A-Benchmark-for-Language-Conditioned-Policy-Learnin/01_overview.md) / [FurnitureBench](../2023/RSS/2023_RSS_FurnitureBench-Reproducible-Real-World-Benchmark-for-Long/01_overview.md) → [VLA-Arena](../2026/ICML/2026_ICML_VLA-Arena-An-Open-Source-Framework-for-Benchmarking-Vision/01_overview.md) | clean success 중심 benchmark에서 safety·distractor·extrapolation·long-horizon stress dimensions를 함께 비교하는 방향이다. | stress score가 event-level failure·recovery cost와 일치하는가 |

## 2026-10-23 근거 통합

| 비교 축 | 등록된 선행 | 현재 남길 구분 |
|---|---|---|
| E2: 시간 표현과 feedback | [AAC](../2026/CVPR/2026_CVPR_Adaptive-Action-Chunking-at-Inference-time-for-Vision-Lang/01_overview.md) (2026 CVPR); [RTC](../2025/NeurIPS/2025_NeurIPS_Real-Time-Execution-of-Action-Chunking-Flow-Policies/01_overview.md) (2025 NeurIPS); [SAIL](../2025/CoRL/2025_CoRL_SAIL-Faster-than-Demonstration-Execution-of-Imitation-Lear/01_overview.md) (2025 CoRL); [Latent continuous chunks](../2026/ICML/2026_ICML_Learning-High-Frequency-Continuous-Action-Chunks-in-Latent/01_overview.md) (2026 ICML); [Real-time correction](../2025/arXiv/2025_arXiv_Leave-No-Observation-Behind-Real-time-Correction-for-VLA-A/01_overview.md) (2025 arXiv) | 표현/retiming/관측 갱신/controller 변경을 분리한다. 서로 다른 주기의 숫자를 같은 control contract로 비교하지 않는다. |
| 새 temporal preprint의 경계 | [Vela](../2026/arXiv/2026_arXiv_Vela-Scaling-Vision-Language-Action-Models-with-Adaptive-A/01_overview.md) (2026 arXiv); [PaceVLA](../2026/arXiv/2026_arXiv_PaceVLA-Adaptive-Temporal-Action-Quantization-in-Vision-La/01_overview.md) (2026 arXiv); [Stability assumption](../2026/arXiv/2026_arXiv_Measuring-the-Stability-Assumption-Behind-Action-Chunking/01_overview.md) (2026 arXiv) | 기존 temporal parameterization·진단을 새 기여에서 제외하고 동일 물리 시간·sensor age 이후 남는 차이를 묻는다. |
| E1: 전이·보존 interface | [Actions as Language](../2026/ICLR/2026_ICLR_Actions-as-Language-Fine-Tuning-VLMs-into-VLAs-Without-Cat/01_overview.md) (2026 ICLR); [LAP](../2026/RSS/2026_RSS_LAP-Language-Action-Pre-training-Enables-Zero-Shot-Cross-E/01_overview.md) (2026 RSS); [Real-world continual VLA](../2026/arXiv/2026_arXiv_Can-Vision-Language-Action-Models-Learn-from-Real-World-Da/01_overview.md) (2026 arXiv); [SPACE](../2026/arXiv/2026_arXiv_SPACE-Enabling-Learning-from-Cross-Robot-Data-Toward-Gener/01_overview.md) (2026 arXiv) | VLM 의미 보존·로봇 skill retention·cross-embodiment transfer는 별도 outcome이다. 공통 표현을 실제 effect 정렬로 자동 해석하지 않는다. |
| Instruction-following의 범위 | [CounterAlign](../2026/CoRL/2026_CoRL_CounterAlign-Counterfactual-Supervision-for-Vision-Languag/01_overview.md) (2026 CoRL); [RoboFollow](../2026/CoRL/2026_CoRL_RoboFollow-Unveiling-the-Instruction-Following-Mirage-in-E/01_overview.md) (2026 CoRL); [ExecVLA](../2026/arXiv/2026_arXiv_ExecVLA-Following-Fine-Grained-Execution-Constraints-in-Vi/01_overview.md) (2026 arXiv) | What/how·반사실 지시 평가 자체는 새 기여가 아니다. 언어 입력 경로·scene equivalence·실행 제약 label이 먼저 필요하다. |

### Registry 연결 갱신 — 2026-10-25

- [Mechanistic Interpretability for Steering Vision-Language-Action Models](../2025/CoRL/2025_CoRL_Mechanistic-Interpretability-for-Steering-Vision-Language/01_overview.md)
- [LIBERO-Plus: A Progressive Robustness Benchmark for Visual-Language-Action Models](../2026/CVPR/2026_CVPR_LIBERO-Plus-A-Progressive-Robustness-Benchmark-for-Visual/01_overview.md)
- [THE COLOSSEUM: A Benchmark for Evaluating Generalization for Robotic Manipulation](../2024/RSS/2024_RSS_THE-COLOSSEUM-A-Benchmark-for-Evaluating-Generalization-fo/01_overview.md)
- [RoboMME: Benchmarking and Understanding Memory for Robotic Generalist Policies](../2026/ICML/2026_ICML_RoboMME-Benchmarking-and-Understanding-Memory-for-Robotic/01_overview.md)
- [Beyond Sight: Finetuning Generalist Robot Policies with Heterogeneous Sensors via Language Grounding](../2025/ICRA/2025_ICRA_Beyond-Sight-Finetuning-Generalist-Robot-Policies-with-Het/01_overview.md)
- [LIBERO-PRO: Towards Robust and Fair Evaluation of Vision-Language-Action Models Beyond Memorization](../2025/arXiv/2025_arXiv_LIBERO-PRO-Towards-Robust-and-Fair-Evaluation-of-Vision-La/01_overview.md)
- [Colosseum V2: Benchmarking Generalization for Vision Language Action Models](../2026/RA-L/2026_RA-L_Colosseum-V2-Benchmarking-Generalization-for-Vision-Langua/01_overview.md)

기억·perturbation·sensor 추가·activation 개입은 같은 일반화 지표로 묶지 않는다. RoboMME를 등록했어도 현재 N3 native 관측 일치는 미검증이며 기존 후보 HOLD는 유지한다.

### 2026-10-25 top-tier 보완 — 읽기 전 비교 연결

[RoboArena](../2025/CoRL/2025_CoRL_RoboArena-Distributed-Real-World-Evaluation-of-Generalist/01_overview.md)의 분산 pairwise 순위와 [STAR-Gen](../2026/RA-L/2026_RA-L_A-Taxonomy-for-Evaluating-Generalist-Robot-Manipulation-Po/01_overview.md)의 시각·의미·행동 변화 축을 LIBERO-Plus·THE COLOSSEUM과 함께 읽는다. 두 benchmark는 질문이 다르다. 전자는 실환경 정책 순위, 후자는 일반화 조건의 분해다. 실로봇 데이터가 있다는 이유만으로 모든 embodiment를 평가한 것으로 해석하지 않는다.

[Gen2Act](../2025/CoRL/2025_CoRL_Gen2Act-Human-Video-Generation-in-Novel-Scenarios-enables/01_overview.md)는 생성 인간 영상에서 robot action으로 이어지는 interface, [Mobility VLA](../2024/CoRL/2024_CoRL_Mobility-VLA-Multimodal-Instruction-Navigation-with-Long-C/01_overview.md)는 tour video에서 goal frame·graph·navigation으로 이어지는 interface를 제공한다. Video prior의 이득은 정지 semantic cue와, 긴 문맥의 이득은 같은 tour를 받는 retrieval baseline과 비교한다. 이들은 새 방법의 직접 선행이며 기존 memory/latent-action HOLD를 자동 해제하는 근거가 아니다.

## Open Questions

질문마다 한 줄이다. 근거·서술과 후속 연구 확인은 [VLA 정책 gap 신호](../research/vla_gaps.md)에 있다.

- [물체 자세·3D 추정을 단일 VLA의 행동에 연결하는 조건 — 2026-11-17](../research/vla_gaps.md#물체-자세3d-추정을-단일-vla의-행동에-연결하는-조건--2026-11-17)
- [같은 목표의 환경별 RL 적응을 단일 정책에 통합할 수 있는가 — 2026-11-17](../research/vla_gaps.md#같은-목표의-환경별-rl-적응을-단일-정책에-통합할-수-있는가--2026-11-17)
- [새 직접 선행의 학습 대상과 배포 구조](../research/vla_gaps.md#새-직접-선행의-학습-대상과-배포-구조)
- [단일 VLA의 RL 이득과 대안 설명 — 2026-11-08](../research/vla_gaps.md#단일-vla의-rl-이득과-대안-설명--2026-11-08)
- [Hindsight 목표](../research/vla_gaps.md#hindsight-목표)
- [기존 후보와 함께 심사한 VLA + RL 질문](../research/vla_gaps.md#기존-후보와-함께-심사한-vla--rl-질문)
- [Residual 재사용](../research/vla_gaps.md#residual-재사용)
- [행동 토큰화](../research/vla_gaps.md#행동-토큰화)
- [2026 문헌 보완: 검색·기억·언어·제어의 구분](../research/vla_gaps.md#2026-문헌-보완-검색기억언어제어의-구분)
- [시연 검색](../research/vla_gaps.md#시연-검색)
- [물체 집합 선택](../research/vla_gaps.md#물체-집합-선택)
- [지시 실행 가능성과 관측에 따른 행동 선택](../research/vla_gaps.md#지시-실행-가능성과-관측에-따른-행동-선택)
- [C1 재탐색 — 추가 관측을 언제 생략할 수 있는가?](../research/vla_gaps.md#c1-재탐색--추가-관측을-언제-생략할-수-있는가)
- [GAP-TERM — 자율 종료 조건에 따른 정책 선택](../research/vla_gaps.md#gap-term--자율-종료-조건에-따른-정책-선택)
- [GAP-DATA — 언어·행동 supervision을 언제 어떻게 보완할 것인가](../research/vla_gaps.md#gap-data--언어행동-supervision을-언제-어떻게-보완할-것인가)
- [넓은 주제로 다시 제안하지 않을 범위 — 2026-10-23](../research/vla_gaps.md#넓은-주제로-다시-제안하지-않을-범위--2026-10-23)
- [VLA 공백 후보의 추가 대조 — 2026-10-23 GAP-V2](../research/vla_gaps.md#vla-공백-후보의-추가-대조--2026-10-23-gap-v2)
- [GAP-LATENT — 영상에서 배운 행동 표현의 이득은 어떤 물리 조건까지 전달되는가?](../research/vla_gaps.md#gap-latent--영상에서-배운-행동-표현의-이득은-어떤-물리-조건까지-전달되는가)
- [GAP-MEMORY — 필요한 기억과 실행 능력 부족을 분리한 평가가 남는가?](../research/vla_gaps.md#gap-memory--필요한-기억과-실행-능력-부족을-분리한-평가가-남는가)
- [GAP-RETENTION — 올바른 replay로도 남는 지속학습 문제가 있는가?](../research/vla_gaps.md#gap-retention--올바른-replay로도-남는-지속학습-문제가-있는가)
- [RL 후학습에서 지시별 행동 구분 능력의 보존 조건 — GAP-LANGRET](../research/vla_gaps.md#rl-후학습에서-지시별-행동-구분-능력의-보존-조건--gap-langret)
- [World-model 후보 선택과의 연결](../research/vla_gaps.md#world-model-후보-선택과의-연결)
- [협업 도움 신뢰도와의 연결](../research/vla_gaps.md#협업-도움-신뢰도와의-연결)
- [변형체의 task-conditioned 탐색 — GAP-DE1/DE2](../research/vla_gaps.md#변형체의-task-conditioned-탐색--gap-de1de2)
- [반응형 navigation의 계획 변경 — GAP-P4](../research/vla_gaps.md#반응형-navigation의-계획-변경--gap-p4)
- [숨은 시연 정보·coverage 연결 — GAP-CF1/CF2](../research/vla_gaps.md#숨은-시연-정보coverage-연결--gap-cf1cf2)
- [단일 VLA 내부의 RL·가치 표현 공동 학습 — GAP-UNIFIED](../research/vla_gaps.md#단일-vla-내부의-rl가치-표현-공동-학습--gap-unified)

## Ψ₀의 학습·제어 경계 — 2026-11-16

**Source-checked comparison; 사용자 정독 상태 승격 없음.** [Ψ₀](../2026/RSS/2026_RSS_An-Open-Foundation-Model-Towards-Universal-Humanoid-Loco-M/01_overview.md)는 RSS2026 논문이다. 지정 본문을 확인한 결과 VLM의 FAST 사전학습→frozen VLM의 flow action expert 후학습→별도 AMO 제어로 구성된다. 사전학습에는 EgoDex와 Humanoid Everyday가 함께 들어가므로 완전한 human-only 단계라고 요약하지 않는다. [원문 §III–IV](https://arxiv.org/html/2603.12263v1).

| 비교할 수준 | Ψ₀ v1에서 확인한 범위 | 연구 해석 경계 |
|---|---|---|
| VLA 표현·행동 학습 | Token prediction과 flow matching의 단계 구분 | 전체 VLA를 reward로 공동 갱신한 결과가 아님 |
| 전신 실행 | 별도 AMO RL 하위 제어기 | 단일 배포 경로와 단일 정책의 RL 학습은 별개 |
| 현재 공개 구현 | 후속 SONIC·새 데이터 recipe 포함 | 논문 당시 checkpoint/data/controller와 버전 구분 |
| 성공 평가 | 실패 subtask 이후 보조 개입 가능 | Subtask와 무개입 full-task 성공을 구분 |

**Open question — 연구자 해석:** 고정 데이터·controller·물리 시간에서 VLA reward update가 지시별 행동 구별과 복구를 함께 개선하는가? 단순 unfreeze·데이터 선택·controller 차이로 설명되는 이득을 제외해야 한다. 기존 UNIFIED/LANGRET 질문의 통제변수를 보강하며 후보 gate·실행 우선순위는 변경하지 않는다. [구체적 평가 경계](../2026/RSS/2026_RSS_An-Open-Foundation-Model-Towards-Universal-Humanoid-Loco-M/04_evaluation.md).
