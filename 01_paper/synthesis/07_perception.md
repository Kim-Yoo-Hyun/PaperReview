# 3D 인식

- Updated: 2026-10-23 KST
- 절별 근거 수준: [읽는 법](./README.md#절별-근거-수준)

## Scope

Rigid registration, point-cloud representation, feed-forward geometry, SLAM, dense correspondence, semantic mapping, 3D scene graphs, active perception, articulation flow와 3D-aware VLA를 downstream robot behavior 관점에서 비교한다.

### Taxonomy boundary and curation schema

- **Primary axis:** geometric state estimation → spatial/semantic memory → active perception → planning or policy interface.
- **In scope:** 3D perception and representation that changes robot localization, navigation, manipulation, active sensing, collision avoidance or policy input, plus the benchmark needed to evaluate that interface.
- **Out of scope:** reconstruction/rendering quality alone, language-vision representation without a robot downstream contract, 또는 generic 3D benchmark whose action consequence is not identified.
- **Inclusion test:** input geometry, spatial state, temporal update, semantic uncertainty, downstream action/planning interface와 robot-level consequence 중 최소 네 가지를 비교할 수 있어야 한다.
- **Role vocabulary:** `foundation`, `representation`, `state estimator`, `mapping`, `scene graph`, `active perception`, `policy`, `benchmark`, `dataset`, `system`을 사용한다.

공통 matrix/evidence 규약은 [synthesis 안내](./README.md#공통-비교-규약과-질문-분류)를 따른다.

## Reading Path

2026-10-19 초점: ConceptFusion·RVT·VLFM·VLN-CE를 중심으로 spatial representation이 manipulation/navigation 실행을 바꾸는 조건을 비교한다. DP3·spatial VLA와 연결하되 reconstruction 점수만으로 priority를 올리지 않는다.

ICP → PointNet → DROID-SLAM/3DGS/DUSt3R/VGGT → Dense Object Nets/NDF/DenseMatcher → ConceptFusion/VLMaps/Open3DSG → Where2Act/FlowBot3D/RVT → PointVLA/Any3D-VLA/ActiveVLA.

### 2026-10-19 추가 논문 비교

| 비교할 논문 | 비교 축 | 본문에서 확인할 조건 |
|---|---|---|
| [LoGoPlanner](../2026/ICRA/2026_ICRA_LoGoPlanner-Localization-Grounded-Navigation-Policy-with-M/01_overview.md) / VLFM·VLN-CE ↔ [PointWorld](../2026/CVPR/2026_CVPR_PointWorld-Scaling-3D-World-Models-for-In-The-Wild-Robotic/01_overview.md) | Localization/metric geometry와 action-conditioned 3D dynamics | Pose 오차·scale·map 갱신이 navigation collision과 manipulation planning에 주는 효과를 비교한다. PointWorld의 primary queue는 world-model 트랙이다. |

<!-- READING_QUEUE:START -->

## Assigned Reading Queue

### Robotics-enabling 3D perception — 4

| Tier | Paper | Year / Venue | Evidence |
|---|---|---|---|
| CORE | [ConceptFusion: Open-set Multimodal 3D Mapping](../2023/RSS/2023_RSS_ConceptFusion-Open-set-Multimodal-3D-Mapping/01_overview.md) | 2023 / RSS | `FULL_TEXT_CHECKED` |
| CORE | [RVT: Robotic View Transformer for 3D Object Manipulation](../2023/CoRL/2023_CoRL_RVT-Robotic-View-Transformer-for-3D-Object-Manipulation/01_overview.md) | 2023 / CoRL | `FULL_TEXT_CHECKED` |
| CORE | [VLFM: Vision-Language Frontier Maps for Zero-Shot Semantic Navigation](../2024/ICRA/2024_ICRA_VLFM-Vision-Language-Frontier-Maps-for-Zero-Shot-Semantic/01_overview.md) | 2024 / ICRA | `FULL_TEXT_CHECKED` |
| CORE | [Beyond the Nav-Graph: Vision-and-Language Navigation in Continuous Environments](../2011-2020/ECCV/2020_ECCV_Beyond-the-Nav-Graph-Vision-and-Language-Navigation-in-Con/01_overview.md) | 2020 / ECCV | `FULL_TEXT_CHECKED` |

### Active and embodied 3D Vision — 36

| Tier | Paper | Year / Venue | Evidence |
|---|---|---|---|
| NEXT | [LoGoPlanner: Localization Grounded Navigation Policy with Metric-aware Visual Geometry](../2026/ICRA/2026_ICRA_LoGoPlanner-Localization-Grounded-Navigation-Policy-with-M/01_overview.md) | 2026 / ICRA | `ABSTRACT_CHECKED` |
| NEXT | [Vision-and-Language Navigation: Interpreting Visually-Grounded Navigation Instructions in Real Environments](../2011-2020/CVPR/2018_CVPR_Vision-and-Language-Navigation-Interpreting-Visually-Groun/01_overview.md) | 2018 / CVPR | `FULL_TEXT_CHECKED` |
| NEXT | [PointNet: Deep Learning on Point Sets for 3D Classification and Segmentation](../2011-2020/CVPR/2017_CVPR_PointNet-Deep-Learning-on-Point-Sets-for-3D-Classification/01_overview.md) | 2017 / CVPR | `FULL_TEXT_CHECKED` |
| NEXT | [DROID-SLAM: Deep Visual SLAM for Monocular, Stereo, and RGB-D Cameras](../2021/NeurIPS/2021_NeurIPS_DROID-SLAM-Deep-Visual-SLAM-for-Monocular-Stereo-and-RGB-D/01_overview.md) | 2021 / NeurIPS | `FULL_TEXT_CHECKED` |
| NEXT | [Where2Act: From Pixels to Actions for Articulated 3D Objects](../2021/ICCV/2021_ICCV_Where2Act-From-Pixels-to-Actions-for-Articulated-3D-Object/01_overview.md) | 2021 / ICCV | `FULL_TEXT_CHECKED` |
| NEXT | [FlowBot3D: Learning 3D Articulation Flow to Manipulate Articulated Objects](../2022/RSS/2022_RSS_FlowBot3D-Learning-3D-Articulation-Flow-to-Manipulate-Arti/01_overview.md) | 2022 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [Ditto: Building Digital Twins of Articulated Objects from Interaction](../2022/CVPR/2022_CVPR_Ditto-Building-Digital-Twins-of-Articulated-Objects-from-I/01_overview.md) | 2022 / CVPR | `FULL_TEXT_CHECKED` |
| NEXT | [Visual Language Maps for Robot Navigation](../2023/ICRA/2023_ICRA_VLMaps-Visual-Language-Maps-for-Robot-Navigation/01_overview.md) | 2023 / ICRA | `FULL_TEXT_CHECKED` |
| NEXT | [SUGAR: Pre-training 3D Visual Representations for Robotics](../2024/CVPR/2024_CVPR_SUGAR-Pre-training-3D-Visual-Representations-for-Robotics/01_overview.md) | 2024 / CVPR | `FULL_TEXT_CHECKED` |
| NEXT | [Splat-Nav: Safe Real-Time Robot Navigation in Gaussian Splatting Maps](../2025/T-RO/2025_T-RO_Splat-Nav-Safe-Real-Time-Robot-Navigation-in-Gaussian-Spla/01_overview.md) | 2025 / T-RO | `FULL_TEXT_CHECKED` |
| NEXT | [RoboSpatial: Teaching Spatial Understanding to 2D and 3D Vision-Language Models for Robotics](../2025/CVPR/2025_CVPR_RoboSpatial-Teaching-Spatial-Understanding-to-2D-and-3D-Vi/01_overview.md) | 2025 / CVPR | `FULL_TEXT_CHECKED` |
| NEXT | [PointVLA: Injecting the 3D World into Vision-Language-Action Models](../2026/RA-L/2026_RA-L_PointVLA-Injecting-the-3D-World-into-Vision-Language-Actio/01_overview.md) | 2026 / RA-L | `FULL_TEXT_CHECKED` |
| NEXT | [Vysics: Object Reconstruction Under Occlusion by Fusing Vision and Contact-Rich Physics](../2025/RSS/2025_RSS_Vysics-Object-Reconstruction-Under-Occlusion-by-Fusing-Vis/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [Act the Part: Learning Interaction Strategies for Articulated Object Part Discovery](../2021/ICCV/2021_ICCV_Act-the-Part-Learning-Interaction-Strategies-for-Articulat/01_overview.md) | 2021 / ICCV | `FULL_TEXT_CHECKED` |
| NEXT | [Where2Explore: Few-shot Affordance Learning for Unseen Novel Categories of Articulated Objects](../2023/NeurIPS/2023_NeurIPS_Where2Explore-Few-shot-Affordance-Learning-for-Unseen-Nove/01_overview.md) | 2023 / NeurIPS | `FULL_TEXT_CHECKED` |
| NEXT | [Clio: Real-time Task-Driven Open-Set 3D Scene Graphs](../2024/RA-L/2024_RA-L_Clio-Real-time-Task-Driven-Open-Set-3D-Scene-Graphs/01_overview.md) | 2024 / RA-L | `FULL_TEXT_CHECKED` |
| NEXT | [HAMMER: Heterogeneous, Multi-Robot Semantic Gaussian Splatting](../2025/RA-L/2025_RA-L_HAMMER-Heterogeneous-Multi-Robot-Semantic-Gaussian-Splatti/01_overview.md) | 2025 / RA-L | `FULL_TEXT_CHECKED` |
| NEXT | [VISTA: Open-Vocabulary, Task-Relevant Robot Exploration with Online Semantic Gaussian Splatting](../2026/RA-L/2026_RA-L_VISTA-Open-Vocabulary-Task-Relevant-Robot-Exploration-with/01_overview.md) | 2026 / RA-L | `FULL_TEXT_CHECKED` |
| NEXT | [RoboRefer: Towards Spatial Referring with Reasoning in Vision-Language Models for Robotics](../2025/NeurIPS/2025_NeurIPS_RoboRefer-Towards-Spatial-Referring-with-Reasoning-in-Visi/01_overview.md) | 2025 / NeurIPS | `FULL_TEXT_CHECKED` |
| NEXT | [Volumetric Environment Representation for Vision-Language Navigation](../2024/CVPR/2024_CVPR_Volumetric-Environment-Representation-for-Vision-Language/01_overview.md) | 2024 / CVPR | `FULL_TEXT_CHECKED` |
| NEXT | [IGL-Nav: Incremental 3D Gaussian Localization for Image-goal Navigation](../2025/ICCV/2025_ICCV_IGL-Nav-Incremental-3D-Gaussian-Localization-for-Image-goa/01_overview.md) | 2025 / ICCV | `FULL_TEXT_CHECKED` |
| NEXT | [Move to Understand a 3D Scene: Bridging Visual Grounding and Exploration for Efficient and Versatile Embodied Navigation](../2025/ICCV/2025_ICCV_Move-to-Understand-a-3D-Scene-Bridging-Visual-Grounding-an/01_overview.md) | 2025 / ICCV | `FULL_TEXT_CHECKED` |
| NEXT | [PhysTwin: Physics-Informed Reconstruction and Simulation of Deformable Objects from Videos](../2025/ICCV/2025_ICCV_PhysTwin-Physics-Informed-Reconstruction-and-Simulation-of/01_overview.md) | 2025 / ICCV | `ABSTRACT_CHECKED` |
| NEXT | [FoundationPose: Unified 6D Pose Estimation and Tracking of Novel Objects](../2024/CVPR/2024_CVPR_FoundationPose-Unified-6D-Pose-Estimation-and-Tracking-of/01_overview.md) | 2024 / CVPR | `ABSTRACT_CHECKED` |
| NEXT | [Active 6D pose estimation for textureless objects using multi-view RGB frames](../2026/IJRR/2026_IJRR_Active-6D-pose-estimation-for-textureless-objects-using-mu/01_overview.md) | 2026 / IJRR | `ABSTRACT_CHECKED` |
| NEXT | [RFMPose: Generative Category-level Object Pose Estimation via Riemannian Flow Matching](../2025/NeurIPS/2025_NeurIPS_RFMPose-Generative-Category-level-Object-Pose-Estimation-v/01_overview.md) | 2025 / NeurIPS | `ABSTRACT_CHECKED` |
| NEXT | [Robo3R: Enhancing Robotic Manipulation with Accurate Feed-Forward 3D Reconstruction](../2026/RSS/2026_RSS_Robo3R-Enhancing-Robotic-Manipulation-with-Accurate-Feed-F/01_overview.md) | 2026 / RSS | `ABSTRACT_CHECKED` |
| NEXT | [Robotic task success evaluation under multi-modal non-parametric object pose uncertainty](../2025/Industrial-Robot/2025_Industrial-Robot_Robotic-task-success-evaluation-under-multi-modal-non-para/01_overview.md) | 2025 / Industrial Robot | `ABSTRACT_CHECKED` |
| NEXT | [ActivePose: Active 6D Object Pose Estimation and Tracking for Robotic Manipulation](../2025/arXiv/2025_arXiv_ActivePose-Active-6D-Object-Pose-Estimation-and-Tracking-f/01_overview.md) | 2025 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [Imagine then Verify: Affordance-Targeted Active Perception for Task-Oriented Grasping in Cluttered Scenes](../2026/arXiv/2026_arXiv_Imagine-then-Verify-Affordance-Targeted-Active-Perception/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [Estimate, Don't Imitate: Reusing Differentiable State-Based Policies for Visuomotor Control](../2026/arXiv/2026_arXiv_Estimate-Don-t-Imitate-Reusing-Differentiable-State-Based/01_overview.md) | 2026 / arXiv | `ABSTRACT_CHECKED` |
| NEXT | [Vision in Action: Learning Active Perception from Human Demonstrations](../2025/CoRL/2025_CoRL_Vision-in-Action-Learning-Active-Perception-from-Human-Dem/01_overview.md) | 2025 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [Active Perception for Grasp Detection via Neural Graspness Field](../2024/NeurIPS/2024_NeurIPS_Active-Perception-for-Grasp-Detection-via-Neural-Graspness/01_overview.md) | 2024 / NeurIPS | `FULL_TEXT_CHECKED` |
| NEXT | [UniTac2Pose: A Unified Approach Learned in Simulation for Category-level Visuotactile In-hand Pose Estimation](../2025/CoRL/2025_CoRL_UniTac2Pose-A-Unified-Approach-Learned-in-Simulation-for-C/01_overview.md) | 2025 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [ViTaSCOPE: Visuo-tactile Implicit Representation for In-hand Pose and Extrinsic Contact Estimation](../2025/RSS/2025_RSS_ViTaSCOPE-Visuo-tactile-Implicit-Representation-for-In-han/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [ActiveMimic: Egocentric Video Pretraining with Active Perception](../2026/CoRL/2026_CoRL_ActiveMimic-Egocentric-Video-Pretraining-with-Active-Perce/01_overview.md) | 2026 / CoRL | `FULL_TEXT_CHECKED` |

<!-- READING_QUEUE:END -->

## Historical curation — 2026-09-02

아래는 해당 날짜의 변경 이력이다. 현재 membership과 수량은 위 generated queue를 따른다.

`VLFM`, `Volumetric Environment Representation`, `IGL-Nav`, `Move to Understand`를 `NEXT`에 반영했다. 이들은 3D map/reconstruction을 navigation, image-goal localization, active exploration의 decision loop에 연결한다. 반대로 `VGGT`, `Open3DSG`, `EmbodiedSplat`은 generic geometry/scene representation의 가치가 크지만 현재 reported robot behavior contribution이 제한되어 `REFERENCE`로 이동했다.

## Comparison Matrix

> Matrix maturity: `CURATION-SEED`. 읽는 법은 [절별 근거 수준](./README.md#절별-근거-수준)에 있다.

| Paper | Year / Venue | Role | Facets | Problem | State / action / objective / timing | Why included / TL;DR | Evaluation (setup; data/split; metric; real/trials) | Evidence / source | Failure / assumption | Reusable idea |
|---|---|---|---|---|---|---|---|---|---|---|
| [ICP](../1960-2010/IEEE-Transactions-on-Pat/1992_IEEE-Transactions-on-Pat_A-Method-for-Registration-of-3-D-Shapes/01_overview.md) | 1992 / IEEE Transactions on Pattern Analysis and Machine Intelligence | foundation; formulation | generic 3D; point sets; model-based; registration | rigid alignment of partially matched 3D shapes | point/shape sets and rigid transform; pose/map estimate; alignment objective; iterative update | classical registration and pose-consistency baseline | shape registration; data/split=UNVERIFIED; metric=alignment error; real=no/trials=— | `CURATION-SEED`; overview + queue | initialization, overlap, outliers, local minima | learned geometry와 classical consistency를 비교 |
| [PointNet](../2011-2020/CVPR/2017_CVPR_PointNet-Deep-Learning-on-Point-Sets-for-3D-Classification/01_overview.md) | 2017 / CVPR | foundation; representation | generic 3D; point cloud; sim/real; point-set encoder | unordered point-set representation | point set feature; downstream action/state; classification/segmentation objective; per-observation | point-set encoder의 robotics input 기준점 | 3D classification/segmentation; data/split=benchmark splits; metric=accuracy/IoU; real/sim=UNVERIFIED/trials=— | `CURATION-SEED`; overview + queue | permutation handling, occlusion, domain shift | 동일 policy head로 2D와 3D input을 ablate |
| [RVT](../2023/CoRL/2023_CoRL_RVT-Robotic-View-Transformer-for-3D-Object-Manipulation/01_overview.md) | 2023 / CoRL | policy; representation | tabletop arm; RGB-D/multi-view; real/sim; manipulation policy | action-centric multi-view 3D manipulation | rendered multi-view tokens and task state; 3D action; imitation objective; per-step loop | 3D representation을 action prediction에 직접 연결 | tabletop manipulation; data/split=task/object splits; metric=task success; real/sim=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | sensor/data confound, view coverage, calibration | representation과 policy head를 함께 비교 |
| [DROID-SLAM](../2021/NeurIPS/2021_NeurIPS_DROID-SLAM-Deep-Visual-SLAM-for-Monocular-Stereo-and-RGB-D/01_overview.md) | 2021 / NeurIPS | state estimator; method | mobile robot; monocular/stereo/RGB-D; real/sim; SLAM | online camera state estimation | image sequence; camera pose/depth/map; tracking/reconstruction objective; recurrent iterative update | robot state estimator와 downstream planning의 geometry baseline | SLAM datasets; data/split=sequence splits; metric=pose/depth; real/sim=UNVERIFIED/trials=— | `CURATION-SEED`; overview + queue | dynamic scenes, scale/calibration, stale state | pose uncertainty를 downstream decision에 전달 |
| [DUSt3R](../2024/CVPR/2024_CVPR_DUSt3R-Geometric-3D-Vision-Made-Easy/01_overview.md) | 2024 / CVPR | foundation; representation | generic 3D; multi-view images; real/sim; feed-forward geometry | feed-forward multi-view geometry without calibrated setup | image pair/sequence; point map and camera geometry; geometric reconstruction objective; feed-forward inference | geometry accuracy와 latency의 새로운 state interface | multi-view geometry; data/split=benchmark splits; metric=pose/depth/reconstruction; real/sim=UNVERIFIED/trials=— | `CURATION-SEED`; overview + queue | scale, calibration, dynamic object, downstream freshness | feed-forward geometry를 robot state 후보로 평가 |
| [VGGT](../2025/CVPR/2025_CVPR_VGGT-Visual-Geometry-Grounded-Transformer/01_overview.md) | 2025 / CVPR | foundation; state estimator | generic 3D; multi-view images; real/sim; transformer geometry | transformer-based visual geometry prediction | multi-view image tokens; camera/depth/point geometry; supervised geometry objective; feed-forward inference | geometry foundation을 robot state estimation과 연결 | multi-view geometry; data/split=benchmark splits; metric=pose/depth; real/sim=UNVERIFIED/trials=— | `CURATION-SEED`; overview + queue | dynamic scene, calibration, scale, computation | representation quality와 control consequence를 분리 |
| [ConceptFusion](../2023/RSS/2023_RSS_ConceptFusion-Open-set-Multimodal-3D-Mapping/01_overview.md) | 2023 / RSS | mapping; representation | mobile robot; RGB-D+language; real/sim; semantic mapping | open-vocabulary 3D mapping | spatial map with language-aligned features; queried object/location target; map fusion objective; online update | semantic map을 navigation/manipulation target interface로 사용 | scene mapping; data/split=UNVERIFIED; metric=retrieval/localization/task success; real/sim=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | semantic confidence, staleness, occlusion | language map에 uncertainty와 expiry를 추가 |
| [VLMaps](../2023/ICRA/2023_ICRA_VLMaps-Visual-Language-Maps-for-Robot-Navigation/01_overview.md) | 2023 / ICRA | mapping; system | mobile robot; RGB-D+language; real/sim; navigation | visual-language map for semantic navigation | map with language features; language query to navigation target; map alignment objective; online query/update | language grounding을 navigation action으로 닫는 기준 | navigation scenes; data/split=UNVERIFIED; metric=localization/navigation success; real/sim=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | map alignment, semantic ambiguity, stale state | semantic retrieval과 path feasibility 분리 |
| [3D Gaussian Splatting](../2023/SIGGRAPH/2023_SIGGRAPH_3D-Gaussian-Splatting-for-Real-Time-Radiance-Field-Renderi/01_overview.md) | 2023 / SIGGRAPH | foundation; representation | generic 3D; multi-view images; simulation/rendering; scene representation | real-time radiance-field scene representation | multi-view images and Gaussians; rendered scene/query; reconstruction/rendering objective; optimized/offline update | rendering speed과 robot map use의 representation baseline | scene reconstruction; data/split=benchmark scenes; metric=rendering/geometry; real=no/trials=— | `CURATION-SEED`; overview + queue | visual fidelity vs free-space safety, dynamic scene, map query | neural rendering과 conservative occupancy를 분리 |
| [Splat-Nav](../2025/T-RO/2025_T-RO_Splat-Nav-Safe-Real-Time-Robot-Navigation-in-Gaussian-Spla/01_overview.md) | 2025 / T-RO | system; planner interface | mobile robot; RGB-D/3DGS; real/sim; navigation | safe real-time navigation in Gaussian maps | Gaussian scene and free-space state; collision-aware path; navigation/safety objective; online query/planning | 3D representation을 safety-aware navigation으로 연결 | navigation scenes; data/split=UNVERIFIED; metric=collision/success/latency; real/sim=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | visual/free-space mismatch, dynamic objects, latency | representation quality와 collision certificate 분리 |
| [Perceiver-Actor](../2022/CoRL/2022_CoRL_Perceiver-Actor-A-Multi-Task-Transformer-for-Robotic-Manip/01_overview.md) | 2023 / CoRL | policy; representation | arm; RGB-D/3D tokens; simulation; multi-task action | multi-task 3D action prediction | voxel/3D token and task context; 6-DoF action; imitation objective; per-step loop | 3D token과 multi-task action interface 기준 | tabletop manipulation; data/split=task/object splits; metric=multi-task success; real=no/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | simulator bias, token resolution, task interference | common action head로 representation을 비교 |
| [ActiveVLA](../2026/CVPR/2026_CVPR_ActiveVLA-Injecting-Active-Perception-into-Vision-Language/01_overview.md) | 2026 / CVPR | policy; active perception | arm; vision+language+3D; real/sim; active sensing | action-relevant view acquisition for manipulation | task-conditioned 3D observation; camera/view plus manipulation action; task success/value-of-information; active re-observation loop | perception–action loop을 sensing cost까지 포함해 평가 | precise manipulation; data/split=UNVERIFIED; metric=success/sensing cost/latency; real/sim=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | sensing delay, occlusion, view/action coupling | value-of-information을 action change와 budget으로 정의 |


## Dependency and Evolution

아래 계보는 3D benchmark의 발전 자체보다 representation이 robot state와 action interface로 들어가는 과정을 나타낸다. 직접 citation 관계는 정독 시 확인한다.

### Relation type index

| Chain anchor | Relation type | Interpretation |
|---|---|---|
| ICP → DROID-SLAM/DUSt3R/VGGT | formulation → state estimator | rigid registration이 learned temporal/feed-forward geometry로 확장 |
| PointNet → RVT/SUGAR → PointVLA/Any3D-VLA | representation → policy interface | point-set representation이 3D robot policy input으로 확장 |
| DROID-SLAM/3DGS/DUSt3R → VGGT → Splat-Nav/EmbodiedSplat | representation → deployment | geometry foundation이 online map과 navigation safety로 연결 |
| ConceptFusion/VLMaps → Open3DSG → SayPlan/MomaGraph | mapping → planning/memory | semantic map이 relation graph와 language planning memory로 확장 |
| Where2Act → FlowBot3D → DenseMatcher/G3Flow/EquAct | affordance → policy transfer | articulation affordance가 correspondence와 equivariant action으로 확장 |
| Dense Object Nets → NDF → DenseMatcher | representation → correspondence method | dense descriptor가 equivariant category correspondence로 확장 |
| passive 3D input → ActiveVLA | perception → action | passive geometry가 view-selection decision loop로 확장 |
| RLBench → Perceiver-Actor/RVT | benchmark → policy evaluation | standardized task가 3D action representation 비교 substrate가 됨 |

| Foundation → transition → frontier | 계승·변화 | 아직 확인할 경계 |
|---|---|---|
| [ICP](../1960-2010/IEEE-Transactions-on-Pat/1992_IEEE-Transactions-on-Pat_A-Method-for-Registration-of-3-D-Shapes/01_overview.md) → feature/robust registration → [DROID-SLAM](../2021/NeurIPS/2021_NeurIPS_DROID-SLAM-Deep-Visual-SLAM-for-Monocular-Stereo-and-RGB-D/01_overview.md) / [DUSt3R](../2024/CVPR/2024_CVPR_DUSt3R-Geometric-3D-Vision-Made-Easy/01_overview.md) / [VGGT](../2025/CVPR/2025_CVPR_VGGT-Visual-Geometry-Grounded-Transformer/01_overview.md) | explicit closest-point correspondence와 rigid fitting에서 learned iterative state estimation 및 feed-forward multi-view pose/geometry prediction으로 확장된다. | learned geometry가 poor initialization, dynamic object, scale/calibration shift에서 classical failure를 실제로 줄이는가 |
| [PointNet](../2011-2020/CVPR/2017_CVPR_PointNet-Deep-Learning-on-Point-Sets-for-3D-Classification/01_overview.md) → [RVT](../2023/CoRL/2023_CoRL_RVT-Robotic-View-Transformer-for-3D-Object-Manipulation/01_overview.md) / [SUGAR](../2024/CVPR/2024_CVPR_SUGAR-Pre-training-3D-Visual-Representations-for-Robotics/01_overview.md) → [PointVLA](../2026/RA-L/2026_RA-L_PointVLA-Injecting-the-3D-World-into-Vision-Language-Actio/01_overview.md) / [Any3D-VLA](../2026/ICML/2026_ICML_Any3D-VLA-Enhancing-VLA-Robustness-via-Diverse-Point-Cloud/01_overview.md) | unordered point-set representation에서 action-centric 3D token, robotics pretraining과 generalist VLA input으로 확장된다. | representation, 추가 depth sensor와 data augmentation의 효과를 분리할 수 있는가 |
| [DROID-SLAM](../2021/NeurIPS/2021_NeurIPS_DROID-SLAM-Deep-Visual-SLAM-for-Monocular-Stereo-and-RGB-D/01_overview.md) / [3D Gaussian Splatting](../2023/SIGGRAPH/2023_SIGGRAPH_3D-Gaussian-Splatting-for-Real-Time-Radiance-Field-Renderi/01_overview.md) / [DUSt3R](../2024/CVPR/2024_CVPR_DUSt3R-Geometric-3D-Vision-Made-Easy/01_overview.md) → [VGGT](../2025/CVPR/2025_CVPR_VGGT-Visual-Geometry-Grounded-Transformer/01_overview.md) → [Splat-Nav](../2025/T-RO/2025_T-RO_Splat-Nav-Safe-Real-Time-Robot-Navigation-in-Gaussian-Spla/01_overview.md) / [EmbodiedSplat](../2026/CVPR/2026_CVPR_EmbodiedSplat-Online-Feed-Forward-Semantic-3DGS-for-Open-V/01_overview.md) | iterative state estimation, differentiable rendering과 pairwise geometry가 feed-forward multi-view geometry 및 online semantic map으로 수렴한다. | offline geometry quality가 dynamic online state, planning latency와 safety에 그대로 전달되는가 |
| [ConceptFusion](../2023/RSS/2023_RSS_ConceptFusion-Open-set-Multimodal-3D-Mapping/01_overview.md) / [VLMaps](../2023/ICRA/2023_ICRA_VLMaps-Visual-Language-Maps-for-Robot-Navigation/01_overview.md) → [Open3DSG](../2024/CVPR/2024_CVPR_Open3DSG-Open-Vocabulary-3D-Scene-Graphs-from-Point-Clouds/01_overview.md) → [SayPlan](../2023/CoRL/2023_CoRL_SayPlan-Grounding-Large-Language-Models-using-3D-Scene-Gra/01_overview.md) / [MomaGraph](../2026/ICLR/2026_ICLR_MomaGraph-State-Aware-Unified-Scene-Graphs-with-Vision-Lan/01_overview.md) | open-vocabulary feature map에서 object/relation graph와 state-aware language planning memory로 확장된다. | semantic confidence, temporal freshness와 geometric feasibility가 plan에 함께 전달되는가 |
| [Where2Act](../2021/ICCV/2021_ICCV_Where2Act-From-Pixels-to-Actions-for-Articulated-3D-Object/01_overview.md) → [FlowBot3D](../2022/RSS/2022_RSS_FlowBot3D-Learning-3D-Articulation-Flow-to-Manipulate-Arti/01_overview.md) → [DenseMatcher](../2025/ICLR/2025_ICLR_DenseMatcher-Learning-3D-Semantic-Correspondence-for-Categ/01_overview.md) / [G3Flow](../2025/CVPR/2025_CVPR_G3Flow-Generative-3D-Semantic-Flow-for-Pose-aware-and-Gene/01_overview.md) / [EquAct](../2026/ICLR/2026_ICLR_EquAct-An-SE3-Equivariant-Multi-Task-Transformer-for-3D-Ro/01_overview.md) | affordance point에서 articulation flow, semantic correspondence와 equivariant action policy로 확장된다. | semantic/geometric correspondence가 contact feasibility와 cross-category task success를 충분히 제약하는가 |
| [Dense Object Nets](../2011-2020/CoRL/2018_CoRL_Dense-Object-Nets-Learning-Dense-Visual-Object-Descriptors/01_overview.md) → [Neural Descriptor Fields](../2022/ICRA/2022_ICRA_Neural-Descriptor-Fields-SE3-Equivariant-Object-Representa/01_overview.md) → [DenseMatcher](../2025/ICLR/2025_ICLR_DenseMatcher-Learning-3D-Semantic-Correspondence-for-Categ/01_overview.md) | self-supervised dense image/surface descriptor가 SE(3)-equivariant object field와 category-level semantic correspondence로 확장된다. | correspondence metric 향상이 grasp/contact success와 recovery under occlusion에 인과적으로 연결되는가 |
| passive 3D input → [ActiveVLA](../2026/CVPR/2026_CVPR_ActiveVLA-Injecting-Active-Perception-into-Vision-Language/01_overview.md) | 관측된 geometry를 소비하는 policy에서 task-relevant view를 직접 선택하는 perception–action loop로 이동한다. | 추가 view의 sensing cost와 action decision value를 동일 budget에서 평가하는가 |
| [RLBench](../2011-2020/RA-L/2020_RA-L_RLBench-The-Robot-Learning-Benchmark-and-Learning-Environm/01_overview.md) → [Perceiver-Actor](../2022/CoRL/2022_CoRL_Perceiver-Actor-A-Multi-Task-Transformer-for-Robotic-Manip/01_overview.md) / [RVT](../2023/CoRL/2023_CoRL_RVT-Robotic-View-Transformer-for-3D-Object-Manipulation/01_overview.md) | 표준화된 multi-task RGB-D manipulation suite가 voxel 및 multi-view 3D action representation을 비교하는 공통 evaluation substrate가 된다. | simulator success가 real sensing noise, calibration error와 contact robustness를 얼마나 예측하는가 |

## 2026-10-23 근거 통합

| 비교 축 | 등록된 선행 | 현재 남길 구분 |
|---|---|---|
| C1: active perception의 직접 선행 | [ActiveAlign](../2026/arXiv/2026_arXiv_Look-Before-You-Act-Bridging-Active-Perception-and-Vision/01_overview.md) (2026 arXiv); [EyeRobot 2.0](../2026/arXiv/2026_arXiv_EyeRobot-2.0-Active-Gaze-for-Precise-Manipulation-without/01_overview.md) (2026 arXiv) | 추가 관측과 policy adaptation의 결합이 이미 있다. 이미지 개선을 native continuation 개선으로 자동 연결하지 않는다. |
| D1/D2: 행동에 필요한 geometry | [WBAG](../2026/arXiv/2026_arXiv_WBAG-A-Whole-Body-and-Attached-Geometry-Safety-Framework-f/01_overview.md) (2026 arXiv); [Cooperative Grasping](../2026/RA-L/2026_RA-L_Cooperative-Grasping-for-Collective-Object-Transport-in-Co/01_overview.md) (2026 RA-L) | 공간 표현의 완성도보다 correction 선택·collision·운반 가능한 grasp에 필요한 정보와 비용을 비교한다. |

### Registry 연결 갱신 — 2026-10-25

- [Robo-ABC: Affordance Generalization Beyond Categories via Semantic Correspondence for Robot Manipulation](../2024/ECCV/2024_ECCV_Robo-ABC-Affordance-Generalization-Beyond-Categories-via-S/01_overview.md)

Robo-ABC는 contact correspondence를 실제 manipulation에 연결하는 참조다. 시각 대응의 정확도와 도달 가능성·파지 실행 성공을 분리한다.

### 2026-10-25 top-tier 보완 — 읽기 전 비교 연결

[PhysTwin](../2025/ICCV/2025_ICCV_PhysTwin-Physics-Informed-Reconstruction-and-Simulation-of/01_overview.md)을 AdaptiGraph·JIGGLE와 연결한다. 영상 재현에 맞는 geometry/appearance, 역추정된 물리 특성, 새로운 interaction의 예측, 실제 planning utility를 별도 축으로 읽는다.

동일한 영상 적합도를 갖는 모델들의 action ranking이 다른지 확인해야 reconstruction을 robot behavior의 근거로 연결할 수 있다. 새로운 state/material/boundary 증거 없이 GAP-DE의 종료된 자산 심사를 반복하지 않는다.

## Open Questions

질문마다 한 줄이다. 근거·서술과 후속 연구 확인은 [3D 인식 gap 신호](../research/gaps/07_perception_gaps.md)에 있다.

- [물체 pose 모호성과 작업에 필요한 geometry — 2026-11-17](../research/gaps/07_perception_gaps.md#물체-pose-모호성과-작업에-필요한-geometry--2026-11-17)
- [미지의 손목 카메라 장착 변화와 행동 기반 적응 — 2026-11-17](../research/gaps/07_perception_gaps.md#미지의-손목-카메라-장착-변화와-행동-기반-적응--2026-11-17)
- [GAP-GEOMETRY — 지도 안에서 안전한 경로가 실제 공간에서도 안전하려면 무엇이 필요한가?](../research/gaps/07_perception_gaps.md#gap-geometry--지도-안에서-안전한-경로가-실제-공간에서도-안전하려면-무엇이-필요한가)
