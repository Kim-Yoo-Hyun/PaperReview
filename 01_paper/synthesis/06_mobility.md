# 이동과 전신 제어

- Updated: 2026-10-23 KST
- 절별 근거 수준: [읽는 법](./README.md#절별-근거-수준)

## Scope

ZMP/model-based walking, learned motion priors, perpetual motion tracking, versatile neural whole-body control, rapid adaptation, perceptive locomotion, humanoid imitation, mobile manipulation과 loco-manipulation을 통합해서 비교한다.

### Taxonomy boundary and curation schema

- **Primary axis:** locomotion/body state → contact and balance control → motion prior or policy learning → whole-body/mobile deployment.
- **Taxonomy note:** humanoid는 별도 category가 아니라 locomotion, whole-body control, imitation 또는 mobile/loco-manipulation의 embodiment facet으로 기록한다.
- **In scope:** legged or humanoid locomotion, whole-body control, mobile manipulation, motion imitation, adaptation, balance/contact와 hardware deployment이 robot behavior를 직접 평가하는 경우.
- **Out of scope:** character animation without physical robot implications, arm-only manipulation, 또는 locomotion과 whole-body interface가 없는 generic motion generation.
- **Inclusion test:** embodiment, body/contact state, action/control level, adaptation or training setting, stability/task evaluation 중 최소 네 가지를 비교할 수 있어야 한다.
- **Role vocabulary:** `foundation`, `controller`, `motion prior`, `policy`, `adaptation`, `dataset`, `benchmark`, `simulator`, `system`을 사용한다.

공통 matrix/evidence 규약은 [synthesis 안내](./README.md#공통-비교-규약과-질문-분류)를 따른다.

## Reading Path

2026-10-19 초점: ViNT와 Mobile ALOHA를 중심으로 navigation에서 mobile manipulation으로 이어지는 data·policy interface를 다룬다. NaVILA와 연결되는 low-level adaptation은 선택적으로 읽고 순수 gait·human motion tracking은 필요시 참조한다.

ZMP preview control → Dynamic WBC/HQP/NMPC → DeepMimic/AMP → PHC/MaskedMimic → HOVER/SONIC → RMA/perceptive locomotion/parkour → human-to-humanoid imitation → mobile and humanoid loco-manipulation.

### 2026-10-19 추가 논문 비교

| 비교할 논문 | 비교 축 | 본문에서 확인할 조건 |
|---|---|---|
| ViNT·Mobile ALOHA ↔ NaVILA·NavDP·StreamVLN | Navigation에서 mobile manipulation으로 이어지는 interface | 신규 navigation 논문은 각 primary track에 한 번만 배정한다. 이 트랙에서는 base/arm command, low-level controller, 지연과 embodiment transfer 조건을 교차 비교한다. |

<!-- READING_QUEUE:START -->

## Assigned Reading Queue

### Locomotion, mobile manipulation, and humanoid systems — 2

| Tier | Paper | Year / Venue | Evidence |
|---|---|---|---|
| CORE | [ViNT: A Foundation Model for Visual Navigation](../2023/CoRL/2023_CoRL_ViNT-A-Foundation-Model-for-Visual-Navigation/01_overview.md) | 2023 / CoRL | `FULL_TEXT_CHECKED` |
| CORE | [Mobile ALOHA: Learning Bimanual Mobile Manipulation using Low-Cost Whole-Body Teleoperation](../2024/CoRL/2024_CoRL_Mobile-ALOHA-Learning-Bimanual-Mobile-Manipulation-using-L/01_overview.md) | 2024 / CoRL | `FULL_TEXT_CHECKED` |

### Locomotion, whole-body control, mobile manipulation, and humanoids — 20

| Tier | Paper | Year / Venue | Evidence |
|---|---|---|---|
| NEXT | [RMA: Rapid Motor Adaptation for Legged Robots](../2021/RSS/2021_RSS_RMA-Rapid-Motor-Adaptation-for-Legged-Robots/01_overview.md) | 2021 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [RoboPanoptes: The All-Seeing Robot with Whole-body Dexterity](../2025/RSS/2025_RSS_RoboPanoptes-The-All-Seeing-Robot-with-Whole-body-Dexterit/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [Demonstrating OK-Robot: What Really Matters in Integrating Open-Knowledge Models for Robotics](../2024/RSS/2024_RSS_Demonstrating-OK-Robot-What-Really-Matters-in-Integrating/01_overview.md) | 2024 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [Language-Grounded Dynamic Scene Graphs for Interactive Object Search with Mobile Manipulation](../2024/RA-L/2024_RA-L_Language-Grounded-Dynamic-Scene-Graphs-for-Interactive-Obj/01_overview.md) | 2024 / RA-L | `FULL_TEXT_CHECKED` |
| NEXT | [Dynamic Open-Vocabulary 3D Scene Graphs for Long-term Language-Guided Mobile Manipulation](../2025/RA-L/2025_RA-L_Dynamic-Open-Vocabulary-3D-Scene-Graphs-for-Long-term-Lang/01_overview.md) | 2025 / RA-L | `FULL_TEXT_CHECKED` |
| NEXT | [Demonstrating MOSART: Opening Articulated Structures in the Real World](../2025/RSS/2025_RSS_Demonstrating-MOSART-Opening-Articulated-Structures-in-the/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [HOMIE: Humanoid Loco-Manipulation with Isomorphic Exoskeleton Cockpit](../2025/RSS/2025_RSS_HOMIE-Humanoid-Loco-Manipulation-with-Isomorphic-Exoskelet/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [SPIN: Simultaneous Perception, Interaction and Navigation](../2024/CVPR/2024_CVPR_SPIN-Simultaneous-Perception-Interaction-and-Navigation/01_overview.md) | 2024 / CVPR | `FULL_TEXT_CHECKED` |
| NEXT | [GOAT: GO to Any Thing](../2024/RSS/2024_RSS_GOAT-GO-to-Any-Thing/01_overview.md) | 2024 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [Habitat 2.0: Training Home Assistants to Rearrange their Habitat](../2021/NeurIPS/2021_NeurIPS_Habitat-2.0-Training-Home-Assistants-to-Rearrange-their-Ha/01_overview.md) | 2021 / NeurIPS | `FULL_TEXT_CHECKED` |
| NEXT | [MoManipVLA: Transferring Vision-language-action Models for General Mobile Manipulation](../2025/CVPR/2025_CVPR_MoManipVLA-Transferring-Vision-language-action-Models-for/01_overview.md) | 2025 / CVPR | `ABSTRACT_CHECKED` |
| NEXT | [WholeBodyVLA: Towards Unified Latent VLA for Whole-body Loco-manipulation Control](../2026/ICLR/2026_ICLR_WholeBodyVLA-Towards-Unified-Latent-VLA-for-Whole-body-Loc/01_overview.md) | 2026 / ICLR | `ABSTRACT_CHECKED` |
| NEXT | [TidyBot++: An Open-Source Holonomic Mobile Manipulator for Robot Learning](../2024/CoRL/2024_CoRL_TidyBot%2B%2B-An-Open-Source-Holonomic-Mobile-Manipulator-for/01_overview.md) | 2024 / CoRL | `ABSTRACT_CHECKED` |
| NEXT | [Mobi-π: Mobilizing Your Robot Learning Policy](../2025/CoRL/2025_CoRL_Mobi-pi-Mobilizing-Your-Robot-Learning-Policy/01_overview.md) | 2025 / CoRL | `ABSTRACT_CHECKED` |
| NEXT | [SAGA: Open-World Mobile Manipulation via Structured Affordance Grounding](../2026/RA-L/2026_RA-L_SAGA-Open-World-Mobile-Manipulation-via-Structured-Afforda/01_overview.md) | 2026 / RA-L | `ABSTRACT_CHECKED` |
| NEXT | [MoMa-Kitchen: A 100K+ Benchmark for Affordance-Grounded Last-Mile Navigation in Mobile Manipulation](../2025/ICCV/2025_ICCV_MoMa-Kitchen-A-100K%2B-Benchmark-for-Affordance-Grounded-Las/01_overview.md) | 2025 / ICCV | `ABSTRACT_CHECKED` |
| NEXT | [Advancing Humanoid Locomotion: Mastering Challenging Terrains with Denoising World Model Learning](../2024/RSS/2024_RSS_Advancing-Humanoid-Locomotion-Mastering-Challenging-Terrai/01_overview.md) | 2024 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [CLONE: Closed-Loop Whole-Body Humanoid Teleoperation for Long-Horizon Tasks](../2025/CoRL/2025_CoRL_CLONE-Closed-Loop-Whole-Body-Humanoid-Teleoperation-for-Lo/01_overview.md) | 2025 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [HumanoidMimicGen: Data Generation for Loco-Manipulation via Whole-Body Planning](../2026/CoRL/2026_CoRL_HumanoidMimicGen-Data-Generation-for-Loco-Manipulation-via/01_overview.md) | 2026 / CoRL | `FULL_TEXT_CHECKED` |
| NEXT | [HuG: Learning Humanoid Whole-Body Affordance-Aware Grasping with Active Perception](../2026/CoRL/2026_CoRL_HuG-Learning-Humanoid-Whole-Body-Affordance-Aware-Grasping/01_overview.md) | 2026 / CoRL | `FULL_TEXT_CHECKED` |

<!-- READING_QUEUE:END -->

## Historical curation — 2026-09-02

아래는 해당 날짜의 변경 이력이다. 현재 membership과 수량은 위 generated queue를 따른다.

`AMO`, `MOSART`, `HOMIE`, `Flying Hand`, `SPIN`, `WoCoCo`를 `NEXT`에 반영했다. 이 논문들은 humanoid를 별도 taxonomy로 만들지 않고 whole-body control, contact switching, mobile/loco-manipulation, aerial manipulation의 실제 execution interface로 비교한다.

## Comparison Matrix

> Matrix maturity: `CURATION-SEED`. 읽는 법은 [절별 근거 수준](./README.md#절별-근거-수준)에 있다.

| Paper | Year / Venue | Role | Facets | Problem | State / action / objective / timing | Why included / TL;DR | Evaluation (setup; data/split; metric; real/trials) | Evidence / source | Failure / assumption | Reusable idea |
|---|---|---|---|---|---|---|---|---|---|---|
| [ZMP Preview Control](../1960-2010/ICRA/2003_ICRA_Biped-Walking-Pattern-Generation-by-using-Preview-Control/01_overview.md) | 2003 / ICRA | foundation; controller | biped; proprioception+ZMP; model-based; locomotion control | preview-based biped walking pattern generation | CoM/cart-table and future ZMP; walking trajectory; ZMP stability objective; preview horizon | learned policy와 비교할 explicit stability/reference baseline | walking simulation/robot; data/split=UNVERIFIED; metric=tracking/stability; real=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | simplified dynamics, flat terrain, fixed contact schedule | learned command에 classical stability signal을 남김 |
| [AMP](../2021/ACM-Transactions-on-Grap/2021_ACM-Transactions-on-Grap_AMP-Adversarial-Motion-Priors-for-Stylized-Physics-Based-C/01_overview.md) | 2021 / ACM Transactions on Graphics | motion prior; method | simulated character; proprioception+motion; simulation; joint policy | learn stylized physics-based motion from examples | proprioception and motion reference; joint-level policy; RL plus adversarial prior; simulation loop | motion prior와 task reward를 분리하는 기준 | simulated motion tasks; data/split=mocap/reference set; metric=motion quality/task return; real=no/trials=— | `CURATION-SEED`; overview + queue | motion coverage, fall/recovery, sim-to-real | prior가 behavior diversity에 주는 효과를 분리 |
| [PHC](../2023/ICCV/2023_ICCV_Perpetual-Humanoid-Control-for-Real-time-Simulated-Avatars/01_overview.md) | 2023 / ICCV | controller; motion prior | humanoid avatar; motion reference; simulation; full-body tracking | perpetual large-corpus humanoid motion tracking | reference and body state; joint-level action; tracking/fallback objective; real-time simulation | fallback/recovery structure를 포함한 whole-body tracking reference | simulated humanoid; data/split=motion corpus; metric=tracking/coverage/robustness; real=no/trials=— | `CURATION-SEED`; overview + queue | motion-data coverage, fall/recovery, physical transfer | tracking과 recovery controller를 분리 |
| [MaskedMimic](../2024/ACM-Transactions-on-Grap/2024_ACM-Transactions-on-Grap_MaskedMimic-Unified-Physics-Based-Character-Control-Throug/01_overview.md) | 2024 / ACM Transactions on Graphics | motion prior; controller | humanoid; masked motion commands+proprioception; simulation; whole-body | unified partial-motion-conditioned physics control | masked reference and body state; joint-level action; physics/tracking objective; simulation loop | partial command를 reusable whole-body interface로 만드는 기준 | simulated humanoid; data/split=motion/task conditions; metric=tracking/diversity/robustness; real=no/trials=— | `CURATION-SEED`; overview + queue | actuation/contact limits, command coverage, fall | command-conditioned controller를 상위 policy 아래 둠 |
| [HOVER](../2025/ICRA/2025_ICRA_HOVER-Versatile-Neural-Whole-Body-Controller-for-Humanoid/01_overview.md) | 2025 / ICRA | controller; system | humanoid; motion command+proprioception; sim/real; whole-body | versatile neural whole-body command tracking | command and humanoid state; joint-level action; tracking/contact objective; online control | real-humanoid reusable low-level controller reference | humanoid motion tasks; data/split=UNVERIFIED; metric=tracking/robustness; real=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | actuation limits, unseen hardware, object contact, fall severity | VLA command와 low-level feasibility contract 분리 |
| [SONIC](../2026/Science-Robotics/2026_Science-Robotics_SONIC-Supersizing-Motion-Tracking-for-Natural-Humanoid-Who/01_overview.md) | 2026 / Science Robotics | controller; system | humanoid; motion reference+proprioception; sim/real; whole-body | scaled natural humanoid motion tracking | motion/body state; whole-body action; tracking/naturalness objective; online controller | scale and naturalness frontier for whole-body deployment | humanoid motion tasks; data/split=UNVERIFIED; metric=tracking/naturalness/robustness; real=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | hardware limits, contact/task success, fall severity | tracking score와 physical task success 분리 |
| [RMA](../2021/RSS/2021_RSS_RMA-Rapid-Motor-Adaptation-for-Legged-Robots/01_overview.md) | 2021 / RSS | adaptation; policy | quadruped; proprioception+history; sim-to-real; locomotion policy | rapid adaptation to unknown dynamics | proprioception and history latent; joint-level action; locomotion reward; online latent update | adaptation state를 policy와 분리하는 canonical baseline | quadruped terrain; data/split=sim randomization/real transfer; metric=velocity/stability/traversal; real=yes/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | latent lag/averaging, randomization coverage, hardware shift | explicit adaptation state를 log |
| [Robust Perceptive Locomotion](../2022/Science-Robotics/2022_Science-Robotics_Learning-Robust-Perceptive-Locomotion-for-Quadrupedal-Robo/01_overview.md) | 2022 / Science Robotics | policy; perception-control system | quadruped; proprioception+terrain sensing; sim-to-real; locomotion | robust locomotion over natural terrain under perception uncertainty | body state and exteroceptive terrain; locomotion action; robustness/tracking objective; closed loop | perception uncertainty를 locomotion policy에 주입하는 reference | natural terrain; data/split=sim/real terrain split; metric=traversal/stability; real=yes/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | corrupted/stale perception, rare terrain, terrain shift | perception signal과 controller robustness를 분리 |
| [ANYmal Parkour](../2024/Science-Robotics/2024_Science-Robotics_ANYmal-Parkour-Learning-Agile-Navigation-for-Quadrupedal-R/01_overview.md) | 2024 / Science Robotics | policy; system | quadruped; onboard perception+state; sim-to-real; agile locomotion | agile obstacle traversal with learned skills | perception and robot state; skill/action policy; task reward/curriculum; online execution | perception-conditioned skill library의 real deployment reference | parkour/obstacle tasks; data/split=terrain curriculum; metric=completion/robustness; real=yes/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | curriculum coverage, recovery outside training, contact shift | skill coverage와 recovery를 별도 평가 |
| [Mobile ALOHA](../2024/CoRL/2024_CoRL_Mobile-ALOHA-Learning-Bimanual-Mobile-Manipulation-using-L/01_overview.md) | 2024 / CoRL | system; dataset/policy | mobile manipulator; multi-camera+proprioception; real; whole-body IL | bimanual mobile manipulation from whole-body demonstrations | visual/body state; base+arm action; imitation objective; closed-loop execution | data collection interface가 base-arm coupling을 결정하는 reference | household/mobile tasks; data/split=task demonstrations; metric=task success; real=yes/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | demonstration coverage, base-arm coordination, contact shift | whole-body data와 policy interface를 함께 설계 |
| [OmniH2O](../2024/CoRL/2024_CoRL_OmniH2O-Universal-and-Dexterous-Human-to-Humanoid-Whole-Bo/01_overview.md) | 2024 / CoRL | system; imitation policy | humanoid; human motion+robot state; sim/real; whole-body | universal human-to-humanoid whole-body transfer | reference and robot state; whole-body tracking action; imitation/control objective; online tracking | retargeting과 policy learning의 coupling을 비교 | humanoid motion/task; data/split=human reference/real transfer; metric=tracking/task success; real=yes/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | human-reference feasibility, object contact mismatch | retargeting error와 policy error 분리 |
| [LangWBC](../2025/RSS/2025_RSS_LangWBC-Language-Directed-Humanoid-Whole-Body-Control-via/01_overview.md) | 2025 / RSS | policy; controller interface | humanoid; language+proprioception; real/sim; hierarchical WBC | language-directed humanoid whole-body control | language/task and body state; hierarchical skill/low-level action; task/control objective; multi-rate hierarchy | semantic command와 whole-body controller의 interface reference | humanoid tasks; data/split=UNVERIFIED; metric=completion/stability; real/sim=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | command ambiguity, bandwidth conflict, contact feasibility | semantic command에 body/contact constraints 연결 |
| [HWC-Loco](../2026/ICLR/2026_ICLR_HWC-Loco-A-Hierarchical-Whole-Body-Control-Approach-to-Rob/01_overview.md) | 2026 / ICLR | controller; hierarchy | humanoid; language/task+proprioception; sim/real; loco-manipulation | hierarchical whole-body control for loco-manipulation | task and body state; high-level skill plus low-level control; stability/task objective; multi-rate hierarchy | locomotion과 manipulation objective를 hierarchy로 분리 | loco-manipulation; data/split=UNVERIFIED; metric=completion/stability/disturbance; real/sim=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | objective/bandwidth conflict, contact switching, hardware shift | high-level policy와 balance/contact layer 분리 |


## Dependency and Evolution

Humanoid를 별도 taxonomy로 분리하지 않고, control·adaptation·imitation·mobile manipulation 계보 안에서 읽는다. 직접 citation 관계는 정독 시 확인한다.

### Relation type index

| Chain anchor | Relation type | Interpretation |
|---|---|---|
| ZMP Preview → Dynamic WBC/HQP → Whole-Body NMPC | formulation → controller → deployment | simplified balance가 multi-contact predictive control로 확장 |
| Dynamic WBC/HQP/NMPC → learned whole-body policy → HWC-Loco | controller → policy hierarchy | explicit feasibility가 learned high-level hierarchy로 연결 |
| Domain Randomization → RMA/Perceptive Locomotion → ANYmal/ASAP/VIRAL | simulation/data → adaptation → deployment | randomization이 perception·adaptation·real alignment로 확장 |
| DeepMimic → AMP → PHC/MaskedMimic → HOVER/SONIC | motion prior → controller → deployment | reference tracking이 versatile real-humanoid control로 확장 |
| AMP/PHC/MaskedMimic → HumanPlus/OmniH2O → LangWBC | motion prior → embodiment/interface | motion controller가 human-to-humanoid와 language command로 확장 |
| Mobile ALOHA → RoboPanoptes → humanoid loco-manipulation | data/system → whole-body deployment | teleoperation data가 distributed whole-body interaction으로 확장 |
| locomotion/manipulation benchmark → HumanoidBench → real systems | benchmark → evaluation → deployment | single skill 평가가 whole-body hardware evaluation으로 확장 |

| Foundation → transition → frontier | 계승·변화 | 아직 확인할 경계 |
|---|---|---|
| [ZMP Preview Control](../1960-2010/ICRA/2003_ICRA_Biped-Walking-Pattern-Generation-by-using-Preview-Control/01_overview.md) → [Dynamic Whole-Body Motion Generation](../2011-2020/T-RO/2013_T-RO_Dynamic-Whole-Body-Motion-Generation-under-Rigid-Contacts/01_overview.md) / [HQP](../2011-2020/IJRR/2014_IJRR_Hierarchical-Quadratic-Programming-Fast-Online-Humanoid-Ro/01_overview.md) → [Whole-Body NMPC](../2011-2020/RA-L/2018_RA-L_Whole-Body-Nonlinear-Model-Predictive-Control-Through-Cont/01_overview.md) | simplified balance reference tracking에서 explicit multi-contact dynamics, task hierarchy와 predictive constraint handling으로 확장된다. | learned motion command와 contact schedule가 바뀔 때 classical stability quantity를 어떤 runtime signal로 유지할 것인가 |
| [Dynamic Whole-Body Motion Generation](../2011-2020/T-RO/2013_T-RO_Dynamic-Whole-Body-Motion-Generation-under-Rigid-Contacts/01_overview.md) / [HQP](../2011-2020/IJRR/2014_IJRR_Hierarchical-Quadratic-Programming-Fast-Online-Humanoid-Ro/01_overview.md) / [Whole-Body NMPC](../2011-2020/RA-L/2018_RA-L_Whole-Body-Nonlinear-Model-Predictive-Control-Through-Cont/01_overview.md) → learned whole-body policies → [HWC-Loco](../2026/ICLR/2026_ICLR_HWC-Loco-A-Hierarchical-Whole-Body-Control-Approach-to-Rob/01_overview.md) | explicit dynamics/contact hierarchy에서 대규모 policy learning으로 이동한 뒤, task policy와 safety-recovery policy를 계층화하는 방향이 나타난다. | learned high-level switch가 model-based feasibility와 stability guarantee를 얼마나 보존하는가 |
| [Domain Randomization](../2011-2020/IROS/2017_IROS_Domain-Randomization-for-Transferring-Deep-Neural-Networks/01_overview.md) / quadruped sim-to-real → [RMA](../2021/RSS/2021_RSS_RMA-Rapid-Motor-Adaptation-for-Legged-Robots/01_overview.md) / [Perceptive Locomotion](../2022/Science-Robotics/2022_Science-Robotics_Learning-Robust-Perceptive-Locomotion-for-Quadrupedal-Robo/01_overview.md) → [ANYmal Parkour](../2024/Science-Robotics/2024_Science-Robotics_ANYmal-Parkour-Learning-Agile-Navigation-for-Quadrupedal-R/01_overview.md) / [ASAP](../2025/RSS/2025_RSS_ASAP-Aligning-Simulation-and-Real-World-Physics-for-Learni/01_overview.md) / [VIRAL](../2026/CVPR/2026_CVPR_VIRAL-Visual-Sim-to-Real-at-Scale-for-Humanoid-Loco-Manipu/01_overview.md) | robustness randomization에서 latent adaptation, terrain perception, agile skill과 real-physics/visual alignment로 확장된다. | adaptation, perception과 privileged teacher가 각각 실제 deployment robustness에 기여하는 비율은 무엇인가 |
| [DeepMimic](../2011-2020/TOG-SIGGRAPH/2018_TOG-SIGGRAPH_DeepMimic-Example-Guided-Deep-Reinforcement-Learning-of-Ph/01_overview.md) → [AMP](../2021/ACM-Transactions-on-Grap/2021_ACM-Transactions-on-Grap_AMP-Adversarial-Motion-Priors-for-Stylized-Physics-Based-C/01_overview.md) → [PHC](../2023/ICCV/2023_ICCV_Perpetual-Humanoid-Control-for-Real-time-Simulated-Avatars/01_overview.md) / [MaskedMimic](../2024/ACM-Transactions-on-Grap/2024_ACM-Transactions-on-Grap_MaskedMimic-Unified-Physics-Based-Character-Control-Throug/01_overview.md) → [HOVER](../2025/ICRA/2025_ICRA_HOVER-Versatile-Neural-Whole-Body-Controller-for-Humanoid/01_overview.md) / [SONIC](../2026/Science-Robotics/2026_Science-Robotics_SONIC-Supersizing-Motion-Tracking-for-Natural-Humanoid-Who/01_overview.md) | reference tracking에서 adversarial style prior, perpetual/fallback tracking, masked multi-command unification과 scaled real-humanoid controller로 확장된다. | 자연스러운 tracking score, physical feasibility, fall/recovery와 object-level task success를 어떻게 공동 평가할 것인가 |
| AMP/PHC/MaskedMimic motion-controller backbone → [HumanPlus](../2024/CoRL/2024_CoRL_HumanPlus-Humanoid-Shadowing-and-Imitation-from-Humans/01_overview.md) / [OmniH2O](../2024/CoRL/2024_CoRL_OmniH2O-Universal-and-Dexterous-Human-to-Humanoid-Whole-Bo/01_overview.md) → [LangWBC](../2025/RSS/2025_RSS_LangWBC-Language-Directed-Humanoid-Whole-Body-Control-via/01_overview.md) | motion prior/controller가 human shadowing·teleoperation, retargeting과 language-conditioned compositional whole-body behavior의 저수준 substrate가 된다. | semantic command가 balance margin, contact feasibility와 recovery budget을 전달하는가 |
| [Mobile ALOHA](../2024/CoRL/2024_CoRL_Mobile-ALOHA-Learning-Bimanual-Mobile-Manipulation-using-L/01_overview.md) → [RoboPanoptes](../2025/RSS/2025_RSS_RoboPanoptes-The-All-Seeing-Robot-with-Whole-body-Dexterit/01_overview.md) → humanoid loco-manipulation | whole-body teleoperation과 mobile bimanual data에서 distributed whole-body perception 및 body-contact manipulation으로 확장된다. | base motion, arm action, distributed vision의 서로 다른 bandwidth를 하나의 policy가 안정적으로 다루는가 |
| locomotion/manipulation benchmark → [HumanoidBench](../2024/RSS/2024_RSS_HumanoidBench-Simulated-Humanoid-Benchmark-for-Whole-Body/01_overview.md) → real-world whole-body systems | 개별 motor skill을 넘어 locomotion과 manipulation을 한 embodiment에서 비교할 공통 평가로 이동한다. | simulator 순위가 hardware durability, fall severity, recovery와 일치하는가 |

## 2026-10-23 근거 통합

| 비교 축 | 등록된 선행 | 현재 남길 구분 |
|---|---|---|
| Attachment와 이동 중 제어 | [Geometric Fabrics](../2025/RA-L/2025_RA-L_Globally-Guided-Geometric-Fabrics-for-Reactive-Mobile-Mani/01_overview.md) (2025 RA-L); [WBAG](../2026/arXiv/2026_arXiv_WBAG-A-Whole-Body-and-Attached-Geometry-Safety-Framework-f/01_overview.md) (2026 arXiv) | 이동체·팔·부착 물체의 제약을 VLA의 고수준 명령과 연결한다. Attached geometry 안전성을 명령 생성 능력과 분리한다. |

### 2026-10-25 top-tier 보완 — 읽기 전 비교 연결

[TidyBot++](../2024/CoRL/2024_CoRL_TidyBot%2B%2B-An-Open-Source-Holonomic-Mobile-Manipulator-for/01_overview.md)는 Mobile ALOHA와 비교할 holonomic base·teleoperation 플랫폼이다. 다양한 arm을 지원하는 설계와 모든 arm 조합의 실증은 구분한다. Base의 planar 자유도와 reachability가 달라지면 같은 언어 과제도 action 난도가 달라질 수 있다.

Cross-embodiment 비교에서는 base/arm action 단위·제어 주기·시연 비용·충돌 제약을 먼저 맞춘다. 플랫폼 공개만으로 policy transfer나 clone 후 실행 가능성을 입증하지 않는다.

## 2026-12-05 추가 조사

### 범위와 검색

- 기간은 2026-10-15~12-05에 공개·갱신된 arXiv cs.RO와 2026년 가을 학회 채택 표기다. 검색일은 모두 2026-12-05이고, 목표 트리 T3-C2(G1 하위 제어기 경계)·T3-C5(한 시행 안 이동+조작)·휴머노이드 벤치마크·로봇 위 학습(T2-D)을 먼저 봤다.
- arXiv: `abs:humanoid AND (abs:"vision-language-action" OR abs:VLA) AND (abs:"whole-body controller" OR abs:"whole-body control" OR abs:WBC)`(10-15~, 11건) · `abs:humanoid AND (abs:"loco-manipulation" OR abs:"locomanipulation") AND (abs:policy OR abs:VLA)`(10-20~, 32건) · `abs:humanoid AND (abs:"real-world reinforcement learning" OR abs:"on-robot" OR abs:"real-world RL" OR abs:"online fine-tuning" OR abs:"self-improvement" OR abs:"post-training") AND (abs:manipulation OR abs:"loco-manipulation")`(10-01~, 114건 중 최근 30건) · `abs:"mobile manipulation" AND (abs:"vision-language-action" OR abs:VLA OR abs:"whole-body")`(10-15~, 19건) · `(abs:humanoid OR abs:"Unitree G1") AND (abs:"vision-language-action" OR abs:VLA) AND (abs:"reinforcement learning" OR abs:RL OR abs:PPO OR abs:GRPO)`(10-01~, 8건) · 같은 앞부분 `AND (abs:onboard OR abs:Jetson OR abs:latency OR abs:asynchronous)`(10-01~, 12건).
- 공식 채택: OpenReview API 검색으로 CoRL 2026(11-09~12, Austin; `humanoid loco-manipulation`·`whole-body controller VLA`·`mobile manipulation`)과 NeurIPS 2026(`humanoid whole-body control`·`humanoid vision-language-action`·`mobile manipulation`)의 venue 표기를 확인했다. IROS 2026과 Humanoids 2026(12-06~09, 프로그램 잠정)은 공식 목록을 얻지 못했다.
- 제목→arXiv ID는 Semantic Scholar 제목 대조로 찾았고, 인용한 arXiv ID는 모두 export.arxiv.org API로 제목을 검증했다. 새 논문은 전부 레지스트리 밖이라 `[외부]`·초록 수준이며 본문은 읽지 않았다.

### 새로 확인한 흐름

- **하위 제어기가 상위 정책과 따로 측정되는 변수가 됐다(T3-C2).** Humanoid Hanoi(CoRL 2026, Digit V3)는 공유 WBC 위 skill 조합에서 저수준 제어기 전환이 조합 손실의 상당 부분을 차지하고, skill별 WBC 특화보다 공유 WBC의 closed-loop 범위를 넓히는 쪽이 장기 강건성이 높았다고 보고한다(초록) [외부] [arXiv:2602.13850](https://arxiv.org/abs/2602.13850). Thor2는 같은 VLA 아래 WBC만 힘 인지형으로 바꿔 시뮬레이션 카트 밀고 당기기의 폐루프 성공률을 최대 50%p 올렸다(초록) [외부] [arXiv:2612.05666](https://arxiv.org/abs/2612.05666). DiffGR00T는 동결 SONIC(`pr-0872`)을 지나는 실행 손실을 world model로 역전파해 HumanoidArena 4과제 59.2%→71.7%(초록) [외부] [arXiv:2611.32665](https://arxiv.org/abs/2611.32665). LocoMan은 정책–제어기 호환성을 별도 평가 과제로 둔다 [외부] [arXiv:2612.01678](https://arxiv.org/abs/2612.01678).
- **상위→하위 명령 채널에 힘과 희소 자세가 더해진다.** Ctrl-F는 접촉 부위별 3D 힘 명령으로, 힘을 모르는 추종기가 실패한 20 kg 상자 밀기·차기를 실물에서 수행했다(초록) [외부] [arXiv:2611.05507](https://arxiv.org/abs/2611.05507). SP-HLM은 VLA가 신체 자세 5개와 손가락 관절만 내고 motion prior가 전신을 채운다 [외부] [arXiv:2610.30044](https://arxiv.org/abs/2610.30044). NeurIPS 2026 spotlight는 PD 위치 목표 인터페이스만으로 임피던스형 순응을 근사한 재사용 WBC 모듈을 냈다 [외부] [OpenReview](https://openreview.net/forum?id=GlpxwFNGx2).
- **전신 네이티브 행동 공간과 작은 정책이 Ψ₀(`pr-1204`)·GR00T N1.6(`pr-0918`)을 기준선으로 쓴다.** OpenHLM(CoRL 2026 spotlight)은 관절 기반 전신 VLA가 넓은 수직 범위의 장기 과제에서 두 기준선보다 높고 시연 시간은 절반 미만이었다(초록) [외부] [arXiv:2606.22174](https://arxiv.org/abs/2606.22174). Body Schema Policy는 시뮬레이션 G1 전신 9과제에서 Ψ₀와 같은 성능을 파라미터 75배 적게 냈고 실물 G1·Fetch에서도 같다고 한다(초록) [외부] [arXiv:2611.22713](https://arxiv.org/abs/2611.22713). Kimodo-Policy는 678M(학습 92M)으로 HumanoidArena 72.14%, 실물 8과제 60%(초록) [외부] [arXiv:2611.11554](https://arxiv.org/abs/2611.11554).
- **원격조작 없는 G1 자료가 실물 시연과 같거나 낫다는 보고가 나왔다.** LEGS(CoRL 2026)는 3DGS 합성 시연만으로 G1 3과제·VLA 3종(Ψ₀, π0.5, GR00T N1.6)에서 원격조작 시연 학습과 같거나 높았고, 물체·장면을 함께 바꾸면 원격조작 기준은 완전히 실패했다(초록) [외부] [arXiv:2606.01458](https://arxiv.org/abs/2606.01458). Zero-HLM은 G1 3과제에서 시뮬레이션 학습 GR00T N1.7 66.7%, 실물 시연 학습 46.7%였다(초록) [외부] [arXiv:2610.35075](https://arxiv.org/abs/2610.35075). HumanoidMimicGen(`pr-1240`)의 수동 skill 분절과 비교할 대상이다.
- **로봇 위 개선이 실물 가중치 RL을 우회한다(T2-D).** WEVO는 video world model 안 RL로 휴머노이드 실물 3과제 평균 23.3%→75.0%, 같은 과제 실물 RL은 48.3%였다(초록) [외부] [arXiv:2611.25251](https://arxiv.org/abs/2611.25251). RAPID는 블랙박스 교사를 작은 전신 student로 증류하고 사람 교정 IQL로 다듬어 소비자 GPU 1장·과제당 약 1시간에 4과제 20.51%→89.72%(초록) [외부] [arXiv:2611.41658](https://arxiv.org/abs/2611.41658). CLIFT(CoRL 2026)는 가중치 없이 관리형 SFT API만으로 Gemini Robotics On-Device를 휴머노이드에 적응시키고 [외부] [arXiv:2607.29172](https://arxiv.org/abs/2607.29172), WB-RSI는 가중치 갱신 없이 기억·skill만 쌓아 G1 5과제 90%(초록) [외부] [arXiv:2611.41697](https://arxiv.org/abs/2611.41697).
- **바퀴형 이동 조작은 한 시행 안 결합과 실물 미세조정으로 넘어간다(T3-C5).** HiRe-MoMa(CoRL 2026)는 동결 정책 위 잔차를 base·arm 헤드로 나눠 TIAGo++에서 온라인 약 30분으로 개선했다(초록) [외부] [arXiv:2610.20607](https://arxiv.org/abs/2610.20607). HALO는 base·arm을 반복 협응하는 6단계 과제 73.3%, 수집은 Mobile ALOHA(`pr-0574`)·VR 대비 최대 2.9배 빨랐다(초록) [외부] [arXiv:2611.16439](https://arxiv.org/abs/2611.16439). COWBOY(CoRL 2026)는 WBC+국소 RL 교사를 base·팔·손·카메라를 함께 내는 점군 정책 하나로 증류했다 [외부] [arXiv:2610.28948](https://arxiv.org/abs/2610.28948). AIRoA MoMa는 HSR 56대·80,000시간 수집 뒤 π0.5를 15,952시간 계속 사전학습했다(실물 60/70, 초록) [외부] [arXiv:2611.40310](https://arxiv.org/abs/2611.40310).
- **휴머노이드 벤치마크가 시뮬레이션–실물 상관과 기억을 직접 묻는다.** SIMPLE(CoRL 2026, 60과제)은 시뮬레이션과 실물 성능의 강한 상관을 보고한다(초록, 수치 미확인) [외부] [arXiv:2606.08278](https://arxiv.org/abs/2606.08278). LocoMan(121과제, 14,510궤적)은 zero-shot sim-to-real과 보지 못한 과제의 낮은 성공을 보고한다(초록). BiGym 2.0은 같은 WBC를 쓰는 G1 가정 20과제에서 VLA 미세조정이 9과제 평균 1위였으나 작업 공간을 가로지르는 쌓기는 풀리지 않았다(초록) [외부] [arXiv:2610.07594](https://arxiv.org/abs/2610.07594). MIKASA-Robo-MMM에서는 기억이 필요한 이동 조작에서 최고 VLA 10.7%, 기억 없는 대조 1.8%였다(초록) [외부] [arXiv:2611.41642](https://arxiv.org/abs/2611.41642).

### 기존 서술의 보완·정정

- `Comparison Matrix` SONIC 행의 `real=UNVERIFIED/trials=UNVERIFIED`는 낡았다. `pr-0872`는 지금 `FULL_TEXT_CHECKED`이고, 노트에 궤적 200개로 학습한 실물 loco-manipulation 정책의 70% 성공이 있다(04_evaluation, p. 9 §2.5) [관측].
- `Comparison Matrix` HOVER 행의 `real=UNVERIFIED`도 낡았다. `pr-0868`(`FULL_TEXT_CHECKED`) 노트는 IsaacGym과 실물 Unitree H1 평가를 기록한다(04_evaluation, p. 4–6 §III) [관측]. 실물 기체는 G1이 아니라 H1이다.
- `Dependency and Evolution`의 HumanoidBench 행 "simulator 순위가 hardware durability, fall severity, recovery와 일치하는가": 성공률 순위에 한해 SIMPLE과 LocoManiLab(arXiv:2610.30876)이 상관을 보고했다(둘 다 초록) [외부]. 내구성·넘어짐 심각도·회복과의 일치는 여전히 보고가 없다.
- `2026-10-25 top-tier 보완`의 교차 기체 비교 조건(행동 단위·제어 주기·시연 비용): 고정·바퀴형 양팔 사전학습이 휴머노이드 전체 행동 공간으로 잘 옮겨진다는 한 변수 비교가 OpenHLM(CoRL 2026 spotlight)에서 나왔다(초록) [외부]. 같은 조건을 맞추라는 요구는 그대로다.
- `Ψ₀–AMO–SONIC의 비교 경계`의 "Whole-body control token의 통합과 VLA backbone의 RL 공동 갱신을 구분한다": 그 사이에 동결 WBC를 지나는 미분 학습(DiffGR00T)과 WBC를 고리 안에 둔 world model RL(WEVO)이 나왔다(둘 다 초록) [외부]. 구분해야 할 갱신 경로가 둘에서 넷으로 늘었다.

### 추가 비교표

| 논문 | 공개·게재 | 바꾼 것 | 평가 조건 | 근거 |
|---|---|---|---|---|
| Humanoid Hanoi | arXiv v4(2026-10-11) · CoRL 2026 poster | 공유 WBC의 closed-loop 범위를 skill rollout으로 확장(skill별 WBC·잔차와 비교) | 시뮬레이션·Digit V3, 상자 재배치 장기 과제 | [외부] [arXiv:2602.13850](https://arxiv.org/abs/2602.13850) · [OpenReview](https://openreview.net/forum?id=3Ex2nEGqHP) |
| Thor2 | arXiv(2026-12-03) | 동기화한 동작–손 힘 시연으로 학습한 힘 인지 WBC, 배포 때 힘 센서 없음 | G1 시뮬레이션 하중 추종 85.3%(+7.2%p), 실물 zero-shot, VLA 아래 카트 과제 최대 +50%p(초록) | [외부] [arXiv:2612.05666](https://arxiv.org/abs/2612.05666) |
| DiffGR00T | arXiv(2026-11-24) | GR00T N1.7과 동결 SONIC을 학습한 world model로 미분 연결 | HumanoidArena 4과제 59.2%→71.7%(초록) | [외부] [arXiv:2611.32665](https://arxiv.org/abs/2611.32665) |
| OpenHLM | arXiv v2 · CoRL 2026 spotlight | 관절 기반 전신 원격조작·전신 VLA·HuMI 공동학습을 한 변수씩 | 넓은 수직 범위 장기 과제, GR00T N1.6·Ψ₀ 대비(초록) | [외부] [arXiv:2606.22174](https://arxiv.org/abs/2606.22174) · [OpenReview](https://openreview.net/forum?id=TTFZrb0Hw3) |
| Body Schema Policy | arXiv(2026-11-17) | 운동학 트리 위 관절·링크 토큰과 신체 부위별 시각 질의 | 시뮬레이션 G1 9과제(Ψ₀와 동급, 파라미터 1/75), 실물 G1·Fetch(초록) | [외부] [arXiv:2611.22713](https://arxiv.org/abs/2611.22713) |
| Kimodo-Policy | arXiv(2026-11-08) | 동결 text-to-motion 생성기를 행동 백본으로 사용(678M, 학습 92M) | HumanoidArena 72.14%, SIMPLE, 실물 8과제 60%(초록) | [외부] [arXiv:2611.11554](https://arxiv.org/abs/2611.11554) |
| LEGS | arXiv v2 · CoRL 2026 poster | 3DGS 배경+메시 전경 합성 시연, 원격조작 없음 | G1 실물 3과제 × VLA 3종(초록) | [외부] [arXiv:2606.01458](https://arxiv.org/abs/2606.01458) |
| Zero-HLM | arXiv(2026-10-26) | 스마트폰 촬영 real-to-sim 재구성, 물리 검증 시연 4,800개 | G1 3과제 66.7% 대 실물 시연 46.7%, 일반화 배치 23%→69%(초록) | [외부] [arXiv:2610.35075](https://arxiv.org/abs/2610.35075) |
| SIMPLE | arXiv v2 · CoRL 2026 poster | MuJoCo 동역학+IsaacSim 렌더링, 60과제·50장면 | 경량 IL·VLA·WAM 비교, 시뮬레이션–실물 상관(수치 미확인) | [외부] [arXiv:2606.08278](https://arxiv.org/abs/2606.08278) |
| LocoMan | arXiv v2(2026-12-02) | 121과제·14,510궤적·3DGS 장면 384개 | 정책 능력·상하위 통합·sim-to-real·미지 과제 평가(초록) | [외부] [arXiv:2612.01678](https://arxiv.org/abs/2612.01678) |
| WEVO | arXiv(2026-11-18) | VLA–WBC–video WM 폐루프 RL, 과제당 자율 실물 rollout 20개로 WM 정렬 | 실물 3과제 23.3%→75.0%, 실물 RL 48.3%(초록) | [외부] [arXiv:2611.25251](https://arxiv.org/abs/2611.25251) |
| RAPID | arXiv(2026-11-30) | 블랙박스 교사 증류+on-policy 증류+사람 교정 IQL | 실물 휴머노이드 4과제 20.51%→89.72%, 소비자 GPU 1장(초록) | [외부] [arXiv:2611.41658](https://arxiv.org/abs/2611.41658) |
| CLIFT | arXiv · CoRL 2026 poster | 배포 보상을 SFT API용 지도 자료로 바꾸는 반복 미세조정 | 실물 휴머노이드, 2회 반복 뒤 거의 완벽(초록, 수치 미확인) | [외부] [arXiv:2607.29172](https://arxiv.org/abs/2607.29172) |
| WB-RSI | arXiv(2026-11-30) | 가중치 갱신 없이 경험 기억·skill·world model 계획·능동 지각 | G1 실물 5과제 평균 90%(초록) | [외부] [arXiv:2611.41697](https://arxiv.org/abs/2611.41697) |
| HiRe-MoMa | arXiv · CoRL 2026 poster | 동결 정책 위 base·arm 분리 잔차와 희소 개입 value 정렬 | TIAGo++ 실물, 온라인 약 30분, 개입 20% 미만(초록) | [외부] [arXiv:2610.20607](https://arxiv.org/abs/2610.20607) |
| HALO | arXiv(2026-11-12) | 운동 감각 교시+저항 낮은 이동 플랫폼으로 수집 | 6단계 장기 과제 73.3%, 수집 최대 2.9배(초록) | [외부] [arXiv:2611.16439](https://arxiv.org/abs/2611.16439) |
| COWBOY | arXiv · CoRL 2026 poster | 장면 인지 WBC+국소 RL 교사를 점군 단일 정책으로 증류 | 수백 물체·야외 장면 zero-shot 전신 파지(초록) | [외부] [arXiv:2610.28948](https://arxiv.org/abs/2610.28948) |
| MIKASA-Robo-MMM | arXiv(2026-11-30) | 이동 중 앞선 관측을 뒤 행동에 써야 하는 6과제 | VLA 5종+기억 없는 대조, 최고 10.7% 대 1.8%, 3과제는 전부 실패(초록) | [외부] [arXiv:2611.41642](https://arxiv.org/abs/2611.41642) |
| POT-VLA | arXiv v2 · CoRL 2026 poster | 역할별 3D 물체 기록을 행동 토큰과 기하 술어 검사에 함께 사용 | G1 실물 8과제군 GR00T-N1.7 39/80→71/80(초록) | [외부] [arXiv:2607.18016](https://arxiv.org/abs/2607.18016) |

## Open Questions

질문마다 한 줄이다. 근거·서술과 후속 연구 확인은 [이동, 전신 제어와 휴머노이드 gap 신호](../research/gaps/06_mobility_gaps.md)에 있다.

- [접촉을 유지하는 이동 조작의 단일 VLA 강화학습](../research/gaps/06_mobility_gaps.md#접촉을-유지하는-이동-조작의-단일-vla-강화학습)
- [3D affordance와 whole-body 제어의 분리](../research/gaps/06_mobility_gaps.md#3d-affordance와-whole-body-제어의-분리)
- [정책 교체와 접근 조건](../research/gaps/06_mobility_gaps.md#정책-교체와-접근-조건)
- [GAP-THERMAL — 순간적으로 가능한 행동을 장시간 반복할 수 있는가?](../research/gaps/06_mobility_gaps.md#gap-thermal--순간적으로-가능한-행동을-장시간-반복할-수-있는가)
- [Ψ₀–AMO–SONIC의 비교 경계 — 2026-11-16에서 남은 질문](../research/gaps/06_mobility_gaps.md#ψ₀amosonic의-비교-경계--2026-11-16에서-남은-질문)
- [같은 VLA 아래 하위 WBC의 힘 인지 여부나 skill 전환이 G1 성공률을 얼마나 바꾸는가](../research/gaps/06_mobility_gaps.md#신호) (2026-12-05)
- [이동 중 앞서 본 정보를 뒤에 써야 하는 이동 조작에서 VLA가 거의 실패하는 이유는 무엇인가](../research/gaps/06_mobility_gaps.md#신호) (2026-12-05)
- [실물 원격조작 시연만으로 미세조정한 G1 VLA가 물체·장면 배치 변화에서 무너지는 조건은 무엇인가](../research/gaps/06_mobility_gaps.md#신호) (2026-12-05)
- [같은 초기 정책에서 G1 실물 RL이 world model 안 RL보다 낮은 이유는 예산 차이인가, 실물 탐색 자체의 한계인가](../research/gaps/06_mobility_gaps.md#신호) (2026-12-05)

## Ψ₀–AMO–SONIC의 비교 경계 — 2026-11-16

[AMO](../2025/RSS/2025_RSS_AMO-Adaptive-Motion-Optimization-for-Hyper-Dexterous-Human/01_overview.md)의 OCR 기반 노트를 지정 본문으로 교정했다. Ψ₀ v1의 직접 하위 controller이며 adaptation/trajectory optimization과 RL lower policy를 구분한다. [SONIC](../2026/Science-Robotics/2026_Science-Robotics_SONIC-Supersizing-Motion-Tracking-for-Natural-Humanoid-Who/01_overview.md)은 공개 code/DOI를 보완했지만 과거 본문 전체를 이번에 다시 검토한 것은 아니다.

[Ψ₀ 공개 repository](https://github.com/physical-superintelligence-lab/Psi0)의 후속 SONIC 모델은 논문 v1 AMO 결과와 같은 실행 조건이 아니다. Whole-body control token의 통합과 VLA backbone의 RL 공동 갱신을 구분한다. 새 효과를 입증하거나 기존 REFERENCE tier를 자동 승격한 것은 아니다.
