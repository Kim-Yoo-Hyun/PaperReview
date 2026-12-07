# 계획과 제어

- Updated: 2026-10-23 KST
- 절별 근거 수준: [읽는 법](./README.md#절별-근거-수준)

## Scope

Recursive state estimation, heuristic graph search, configuration-space planning, trajectory optimization, task-space motion/force control, sampling MPC, simulation, TAMP와 hierarchical whole-body control을 비교한다. 핵심 질문은 학습 정책이 model-based component를 무엇까지 대체할 수 있고, 어떤 belief, constraint와 contact structure는 명시적으로 유지해야 하는가이다.

### Taxonomy boundary and curation schema

- **Primary axis:** observation/state estimation → planning/search → trajectory optimization → task-space or whole-body control.
- **In scope:** robot action을 직접 결정하거나 그 action interface의 가정·feasibility·feedback을 정의하는 formulation, planner, simulator, controller, TAMP system.
- **Out of scope:** downstream robot action interface가 없는 generic optimization, perception-only representation, 또는 단순 benchmark. 해당 논문은 다른 track이나 REFERENCE로 연결한다.
- **Inclusion test:** 논문을 `observation → state/belief → task/motion decision → policy/control → contact/feedback` 중 하나 이상의 경계에 배치하고, 입력·출력·제약·실행 조건을 비교할 수 있어야 한다.
- **Role vocabulary:** `foundation`, `formulation`, `method`, `controller`, `planner`, `simulator`, `system`, `benchmark`를 사용한다.

공통 matrix/evidence 규약은 [synthesis 안내](./README.md#공통-비교-규약과-질문-분류)를 따른다.

## Reading Path

2026-10-19 초점: VLA/RL가 실행할 action·controller interface와 partial observability를 중심으로 본다. POMDP·impedance·MuJoCo·NoMaD를 현재 기준으로 두고, 전신 QP/NMPC 및 일반 trajectory optimization은 선택한 실험에 필요할 때 참조한다.

Kalman filtering → A* heuristic search → POMDP belief-state planning → Hybrid Position/Force·Impedance·Operational Space Control → PRM/RRT → CHOMP/TrajOpt → MuJoCo·MPPI → LGP/FFRob/PDDLStream → Dynamic Whole-Body Control/HQP → Whole-Body NMPC → contact-aware planning and optimization.

### 2026-10-19 추가 논문 비교

| 비교할 논문 | 비교 축 | 본문에서 확인할 조건 |
|---|---|---|
| [NavDP](../2026/ICRA/2026_ICRA_NavDP-Learning-Sim-to-Real-Navigation-Diffusion-Policy-wit/01_overview.md) ↔ NoMaD | Goal/observation-conditioned navigation의 action interface 비교 | Privileged guidance가 training에만 쓰이는지, 실행 chunk·replanning·collision 비용이 어떻게 다른지 본문에서 확인한다. |

<!-- READING_QUEUE:START -->

## Assigned Reading Queue

### Planning, control, and whole-body foundations — 4

| Tier | Paper | Year / Venue | Evidence |
|---|---|---|---|
| CORE | [Planning and Acting in Partially Observable Stochastic Domains](../1960-2010/Artificial-Intelligence/1998_Artificial-Intelligence_Planning-and-Acting-in-Partially-Observable-Stochastic-Dom/01_overview.md) | 1998 / Artificial Intelligence | `FULL_TEXT_CHECKED` |
| CORE | [Impedance Control: An Approach to Manipulation: Part I—Theory](../1960-2010/Journal-of-Dynamic-Syste/1985_Journal-of-Dynamic-Syste_Impedance-Control-An-Approach-to-Manipulation-Part-ITheory/01_overview.md) | 1985 / Journal of Dynamic Systems, Measurement, and Control | `FULL_TEXT_CHECKED` |
| CORE | [MuJoCo: A Physics Engine for Model-Based Control](../2011-2020/IROS/2012_IROS_MuJoCo-A-Physics-Engine-for-Model-Based-Control/01_overview.md) | 2012 / IROS | `FULL_TEXT_CHECKED` |
| CORE | [NoMaD: Goal Masked Diffusion Policies for Navigation and Exploration](../2024/ICRA/2024_ICRA_NoMaD-Goal-Masked-Diffusion-Policies-for-Navigation-and-Ex/01_overview.md) | 2024 / ICRA | `FULL_TEXT_CHECKED` |

### Planning, control, simulation, and TAMP extensions — 17

| Tier | Paper | Year / Venue | Evidence |
|---|---|---|---|
| NEXT | [NavDP: Learning Sim-to-Real Navigation Diffusion Policy with Privileged Information Guidance](../2026/ICRA/2026_ICRA_NavDP-Learning-Sim-to-Real-Navigation-Diffusion-Policy-wit/01_overview.md) | 2026 / ICRA | `ABSTRACT_CHECKED` |
| NEXT | [Rapidly-Exploring Random Trees: A New Tool for Path Planning](../1960-2010/Technical-Report/1998_Technical-Report_Rapidly-Exploring-Random-Trees-A-New-Tool-for-Path-Plannin/01_overview.md) | 1998 / Technical Report | `FULL_TEXT_CHECKED` |
| NEXT | [Information Theoretic MPC for Model-Based Reinforcement Learning](../2011-2020/ICRA/2017_ICRA_Information-Theoretic-MPC-for-Model-Based-Reinforcement-Le/01_overview.md) | 2017 / ICRA | `FULL_TEXT_CHECKED` |
| NEXT | [PDDLStream: Integrating Symbolic Planners and Blackbox Samplers via Optimistic Adaptive Planning](../2011-2020/ICAPS/2020_ICAPS_PDDLStream-Integrating-Symbolic-Planners-and-Blackbox-Samp/01_overview.md) | 2020 / ICAPS | `FULL_TEXT_CHECKED` |
| NEXT | [Logic-Geometric Programming: An Optimization-Based Approach to Combined Task and Motion Planning](../2011-2020/IJCAI/2015_IJCAI_Logic-Geometric-Programming-An-Optimization-Based-Approach/01_overview.md) | 2015 / IJCAI | `FULL_TEXT_CHECKED` |
| NEXT | [FFRob: Leveraging Symbolic Planning for Efficient Task and Motion Planning](../2011-2020/The-International-Journa/2018_The-International-Journa_FFRob-Leveraging-Symbolic-Planning-for-Efficient-Task-and/01_overview.md) | 2018 / The International Journal of Robotics Research | `FULL_TEXT_CHECKED` |
| NEXT | [Kinodynamic Trajectory Following with STELA: Simultaneous Trajectory Estimation & Local Adaptation](../2025/RSS/2025_RSS_Kinodynamic-Trajectory-Following-with-STELA-Simultaneous-T/01_overview.md) | 2025 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [Instruction-Augmented Long-Horizon Planning: Embedding Grounding Mechanisms in Embodied Mobile Manipulation](../2025/AAAI/2025_AAAI_Instruction-Augmented-Long-Horizon-Planning-Embedding-Grou/01_overview.md) | 2025 / AAAI | `FULL_TEXT_CHECKED` |
| NEXT | [Neural Assembler: Learning to Generate Fine-Grained Robotic Assembly Instructions from Multi-View Images](../2025/AAAI/2025_AAAI_Neural-Assembler-Learning-to-Generate-Fine-Grained-Robotic/01_overview.md) | 2025 / AAAI | `FULL_TEXT_CHECKED` |
| NEXT | [Open-Vocabulary Spatio-Temporal Scene Graph for Robot Perception and Teleoperation Planning](../2026/ICRA/2026_ICRA_Open-Vocabulary-Spatio-Temporal-Scene-Graph-for-Robot-Perc/01_overview.md) | 2026 / ICRA | `FULL_TEXT_CHECKED` |
| NEXT | [Lookahead Exploration with Neural Radiance Representation for Continuous Vision-Language Navigation](../2024/CVPR/2024_CVPR_Lookahead-Exploration-with-Neural-Radiance-Representation/01_overview.md) | 2024 / CVPR | `FULL_TEXT_CHECKED` |
| NEXT | [FOCI: Trajectory Optimization on Gaussian Splats](../2025/IROS/2025_IROS_FOCI-Trajectory-Optimization-on-Gaussian-Splats/01_overview.md) | 2025 / IROS | `FULL_TEXT_CHECKED` |
| NEXT | [Partially Observable Task and Motion Planning with Uncertainty and Risk Awareness](../2024/RSS/2024_RSS_Partially-Observable-Task-and-Motion-Planning-with-Uncerta/01_overview.md) | 2024 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [Parallel and Proximal Linear-Quadratic Methods for Real-Time Constrained Model-Predictive Control](../2024/RSS/2024_RSS_Parallel-and-Proximal-Linear-Quadratic-Methods-for-Real-Ti/01_overview.md) | 2024 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [Differentiable Robust Model Predictive Control](../2024/RSS/2024_RSS_Differentiable-Robust-Model-Predictive-Control/01_overview.md) | 2024 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [Linear-time Differential Inverse Kinematics: an Augmented Lagrangian Perspective](../2024/RSS/2024_RSS_Linear-time-Differential-Inverse-Kinematics-an-Augmented-L/01_overview.md) | 2024 / RSS | `FULL_TEXT_CHECKED` |
| NEXT | [KinDER: A Physical Reasoning Benchmark for Robot Learning and Planning](../2026/RSS/2026_RSS_KinDER-A-Physical-Reasoning-Benchmark-for-Robot-Learning-a/01_overview.md) | 2026 / RSS | `ABSTRACT_CHECKED` |

<!-- READING_QUEUE:END -->

## Historical curation — 2026-09-02

아래는 해당 날짜의 변경 이력이다. 현재 membership과 수량은 위 generated queue를 따른다.

`Lookahead Exploration`과 `FOCI`를 `NEXT`에 반영했다. 전자는 active exploration을 연속 VLN decision loop에 연결하고, 후자는 Gaussian scene representation을 trajectory optimization과 collision-aware robot planning에 직접 연결한다. 따라서 3D representation 자체가 아니라 planning/control interface를 기준으로 읽는다.

## Comparison Matrix

> Matrix maturity: `MIXED`. 첫 다섯 행은 `READ + FULL_TEXT_CHECKED` note의 source audit를 반영하며, 나머지는 `CURATION-SEED`이다. `Paper` 링크는 local overview를 가리키고, official paper/project/code URL은 해당 note header에서 확인한다.
>
> Row convention: 한 행은 한 registry paper이다. `State / action / objective / timing`은 고정 순서로 기록하고, `Evaluation`은 `setup; data/split; metric; real/trials` 순서를 따른다. `Evidence / source`가 `CURATION-SEED`이면 수치나 세부 조건을 아직 주장하지 않는다.

| Paper | Year / Venue | Role | Facets | Problem | State / action / objective / timing | Why included / TL;DR | Evaluation (setup; data/split; metric; real/trials) | Evidence / source | Failure / assumption | Reusable idea |
|---|---|---|---|---|---|---|---|---|---|---|
| [Kalman Filter](../1960-2010/Journal-of-Basic-Enginee/1960_Journal-of-Basic-Enginee_A-New-Approach-to-Linear-Filtering-and-Prediction-Problems/01_overview.md) | 1960 / Journal of Basic Engineering | foundation; formulation | theory; noisy signals; model-based; state estimation | filtering, prediction, smoothing, and state reconstruction | linear transition/observation model; recursive estimate and innovation; minimum-error estimate; discrete update | canonical state-estimation interface for robotics belief | theory; data/split=two nonstationary prediction examples; metric=derivation/prediction error; real=no/trials=— | `READ`; `FULL_TEXT_CHECKED`; overview 01–04 | known linear model, second-order statistics, nonsingular covariance | learned detector와 calibrated uncertainty를 belief update 입력으로 분리 |
| [A*](../1960-2010/IEEE-Transactions-on-Sys/1968_IEEE-Transactions-on-Sys_A-Formal-Basis-for-the-Heuristic-Determination-of-Minimum/01_overview.md) | 1968 / IEEE Transactions on Systems Science and Cybernetics | foundation; planner | graph; symbolic cost; theory; task planning | minimum-cost path search with domain-informed guidance | graph state with `g(n)` and `h(n)`; node expansion/path reconstruction; admissible path cost; planning-time search | cost-to-go guided discrete planning baseline | theory/city graph; data/split=city example; metric=optimality/expansion; real=no/trials=— | `READ`; `FULL_TEXT_CHECKED`; overview 01–04 | graph abstraction, successor model, heuristic admissibility | candidate paths를 cost-to-go가 있는 discrete search로 비교 |
| [POMDP](../1960-2010/Artificial-Intelligence/1998_Artificial-Intelligence_Planning-and-Acting-in-Partially-Observable-Stochastic-Dom/01_overview.md) | 1998 / Artificial Intelligence | foundation; formulation | theory; partial observation; model-based; belief planning | expected-reward planning under stochastic action and partial observation | finite hidden-state belief; belief-conditioned policy tree; discounted return; finite/infinite horizon | partial observability를 planning interface의 1급 상태로 둔 기준점 | theory/Tiger and navigation toy domains; data/split=policy regions; metric=expected return/complexity; real=no/trials=— | `READ`; `FULL_TEXT_CHECKED`; overview 01–04 | known model, enumerative state space, belief/policy explosion | action을 task execution과 information gathering으로 구분 |
| [Hybrid Position/Force](../1960-2010/Journal-of-Dynamic-Syste/1981_Journal-of-Dynamic-Syste_Hybrid-Position-Force-Control-of-Manipulators/01_overview.md) | 1981 / Journal of Dynamic Systems, Measurement, and Control | foundation; controller | arm; position+force; real/sim; low-level; contact control | simultaneous constrained position and force trajectories | task-frame errors and compliance matrix `S`; complementary loops to joint actuation; directional tracking/contact stability; 60–120 Hz | semantic action 아래 directional force/compliance contract의 고전 기준 | Scheinman arm and planar insertion; data/split=simulation plus physical trials; metric=position/force tracking; real=yes/trials=UNVERIFIED | `READ`; `FULL_TEXT_CHECKED`; overview 01–04 | task-frame calibration, wrist sensor, friction, bandwidth, gains | action semantics와 directional force/compliance를 분리 |
| [Impedance Control](../1960-2010/Journal-of-Dynamic-Syste/1985_Journal-of-Dynamic-Syste_Impedance-Control-An-Approach-to-Manipulation-Part-ITheory/01_overview.md) | 1985 / Journal of Dynamic Systems, Measurement, and Control | foundation; controller | arm; contact mechanics; theory; low-level compliance | robust physical interaction through a desired mechanical relation | desired inertia-damping-stiffness relation; compliant actuation; interaction stability; low-level feedback | force control을 force target가 아닌 mechanical behavior contract로 정의 | theory; data/split=—; metric=mechanical relation/stability; real=not reported/trials=— | `READ`; `FULL_TEXT_CHECKED`; overview 01–04 | contact model, frame, model and bandwidth assumptions | semantic action 아래 force/compliance contract 유지 |
| [Operational Space Control](../1960-2010/IEEE-JRA/1987_IEEE-JRA_A-Unified-Approach-for-Motion-and-Force-Control-of-Robot-M/01_overview.md) | 1987 / IEEE JRA | foundation; controller | arm; proprioception+force; real/sim; task-space | task-space motion/force control with end-effector dynamics | operational state, Jacobian and apparent inertia; command force to joint torque with null-space term; dynamic decoupling; 100–200 Hz | learned policy 아래 explicit task-space controller를 두는 기준점 | PUMA 560/COSMOS and planar simulations; data/split=assembly and singularity cases; metric=rise time/force error; real=yes/trials=UNVERIFIED | `READ`; `FULL_TEXT_CHECKED`; overview 01–04 | model accuracy, sensing, torque limits, contact and singularity | policy와 task-space stabilization의 책임 분리 |
| [PRM](../1960-2010/IEEE-T-RA/1996_IEEE-T-RA_Probabilistic-Roadmaps-for-Path-Planning-in-High-Dimension/01_overview.md) | 1996 / IEEE T-RA | foundation; planner | arm; geometry/collision; theory/sim; global planning | high-dimensional multi-query feasible path search | sampled configuration roadmap; graph path; collision-free reachability; offline multi-query | global exploration과 query-time path extraction 분리 | motion-planning examples; data/split=UNVERIFIED; metric=success/time/path quality; real=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | narrow passages, sampling coverage, collision model | global exploration baseline 유지 |
| [RRT](../1960-2010/Technical-Report/1998_Technical-Report_Rapidly-Exploring-Random-Trees-A-New-Tool-for-Path-Plannin/01_overview.md) | 1998 / Technical Report | foundation; planner | arm; geometry/collision; sim; global planning | single-query feasible path search in high-dimensional space | expanding tree in configuration space; sampled edge/path; reachability objective; anytime planning | online exploration baseline for nonconvex geometry | motion-planning examples; data/split=UNVERIFIED; metric=success/time/path length; real=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | narrow passages, sample budget, steering and collision checking | global planner와 local refinement를 분리 |
| [CHOMP](../1960-2010/ICRA/2009_ICRA_CHOMP-Gradient-Optimization-Techniques-for-Efficient-Motio/01_overview.md) | 2009 / ICRA | method; optimizer | arm; geometry; sim; trajectory optimization | smooth collision-aware trajectory optimization | discretized trajectory and geometry cost; waypoint update; smoothness plus collision constraints; iterative local solve | differentiable trajectory cost를 robot planning interface로 제시 | motion-planning tasks; data/split=UNVERIFIED; metric=cost/solve time/success; real=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | initialization, local minima, signed-distance quality | differentiable cost와 hard feasibility를 분리 |
| [TrajOpt](../2011-2020/IJRR/2014_IJRR_Motion-Planning-with-Sequential-Convex-Optimization-and-Co/01_overview.md) | 2014 / IJRR | method; optimizer | arm/mobile; geometry; sim; trajectory optimization | constrained trajectory optimization with sequential convexification | waypoint trajectory and convexified collision constraints; optimized trajectory; smoothness/feasibility; iterative solve | fast local refinement baseline for planner/controller stacks | motion-planning tasks; data/split=UNVERIFIED; metric=solve time/cost/success; real=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | initialization, local minima, convexification and collision model | global sampler와 local optimizer interface |
| [MuJoCo](../2011-2020/IROS/2012_IROS_MuJoCo-A-Physics-Engine-for-Model-Based-Control/01_overview.md) | 2012 / IROS | simulator; system | articulated robot; contact dynamics; simulation; model-based control | fast contact-capable physics substrate for model-based control | articulated dynamics and contact solver; simulated state/force; physical consistency objective; batched/offline or online simulation | simulator fidelity와 controller throughput을 분리해 평가하는 substrate | physics/control examples; data/split=UNVERIFIED; metric=speed/contact behavior; real=no/trials=— | `CURATION-SEED`; overview + queue | simulator contact/model bias, timestep and solver settings | simulator와 real controller assumptions을 분리 |
| [Information-Theoretic MPC](../2011-2020/ICRA/2017_ICRA_Information-Theoretic-MPC-for-Model-Based-Reinforcement-Le/01_overview.md) | 2017 / ICRA | method; controller | robot; state/action; sim/real; receding-horizon | nonlinear control from sampled model-based rollouts | dynamics model and sampled control sequences; execute first action; trajectory cost; online horizon/sample budget | model-based sampling과 feedback replanning의 기준점 | control tasks; data/split=UNVERIFIED; metric=return/tracking/runtime; real=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | model bias, sample budget, horizon and contact discontinuity | learned dynamics를 receding-horizon controller에 연결 |
| [PDDLStream](../2011-2020/ICAPS/2020_ICAPS_PDDLStream-Integrating-Symbolic-Planners-and-Blackbox-Samp/01_overview.md) | 2020 / ICAPS | planner; system | manipulator; symbolic+geometry; sim; TAMP | discrete task planning with continuous feasibility | symbolic facts plus black-box samplers; action skeleton and continuous values; goal/feasibility; long-horizon planning | learned perception과 geometric sampler를 연결하는 TAMP baseline | manipulation domains; data/split=domain set UNVERIFIED; metric=planning success/time; real=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | predicate/sampler coverage, expensive checks, execution gap | symbolic planner와 geometric feasibility의 접점 |
| [LGP](../2011-2020/IJCAI/2015_IJCAI_Logic-Geometric-Programming-An-Optimization-Based-Approach/01_overview.md) | 2015 / IJCAI | planner; formulation | manipulator; symbolic+geometry; sim; TAMP | coupled logical and geometric task-and-motion planning | logic modes and geometric variables; optimized motion; logic goal plus continuous constraints; task-level search | symbolic mode와 continuous optimization을 한 formulation으로 비교 | TAMP domains; data/split=UNVERIFIED; metric=success/runtime/cost; real=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | predicate model, initialization, local minima, execution gap | task mode와 geometric refinement를 분리 |
| [FFRob](../2011-2020/The-International-Journa/2018_The-International-Journa_FFRob-Leveraging-Symbolic-Planning-for-Efficient-Task-and/01_overview.md) | 2018 / The International Journal of Robotics Research | planner; system | manipulator; symbolic+geometry; sim; TAMP | efficient TAMP through symbolic planning guidance | symbolic facts and sampled geometric feasibility; action skeleton/motion; planning efficiency; task-level search | symbolic heuristic이 black-box geometric checks를 줄이는지 보는 기준점 | TAMP domains; data/split=UNVERIFIED; metric=success/runtime; real=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | modelled predicates, sampler quality, execution mismatch | retry/replan을 symbolic option과 feasibility로 분해 |
| [Hierarchical Quadratic Programming](../2011-2020/IJRR/2014_IJRR_Hierarchical-Quadratic-Programming-Fast-Online-Humanoid-Ro/01_overview.md) | 2014 / IJRR | controller; method | humanoid; proprioception+contact; real/sim; whole-body | prioritized whole-body motion generation under constraints | whole-body state/tasks; joint acceleration/torque and contact variables; lexicographic task priorities; online QP | learned skill을 constraint-aware whole-body layer로 감싸는 기준 | humanoid motion tasks; data/split=UNVERIFIED; metric=tracking/feasibility/runtime; real=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | contact switching, model error, priority conflict, compute | task hierarchy를 explicit safety interface로 유지 |
| [Whole-Body NMPC](../2011-2020/RA-L/2018_RA-L_Whole-Body-Nonlinear-Model-Predictive-Control-Through-Cont/01_overview.md) | 2018 / RA-L | controller; method | quadruped; proprioception+contact; sim/real; whole-body | predictive whole-body control through contacts | dynamics/contact model; receding-horizon torque/force/trajectory; task and inequality constraints; online horizon | contact-aware predictive control의 deployment reference | legged whole-body tasks; data/split=UNVERIFIED; metric=tracking/feasibility/runtime; real=UNVERIFIED/trials=UNVERIFIED | `CURATION-SEED`; overview + queue | contact model, mode switching, compute and model mismatch | predictive feasibility와 feedback stabilization을 결합 |


## Dependency and Evolution

아래 표는 읽기 순서를 위한 **개념적 계보**다. 논문이 후속 논문을 직접 인용했다는 뜻은 아니며, 직접 영향 관계는 정독 시 별도로 확인한다.

### Relation type index

| Chain anchor | Relation type | Interpretation |
|---|---|---|
| Kalman Filter → POMDP | state estimation → decision interface | state estimate에서 belief-conditioned decision으로 확장 |
| A* → LGP/FFRob → PDDLStream | formulation → planner method | graph search에서 symbolic-geometric TAMP로 확장 |
| Hybrid Position/Force → Operational Space → Whole-Body NMPC | formulation → controller → deployment | contact law에서 task-space·whole-body execution으로 확장 |
| PRM/RRT → CHOMP/TrajOpt | planner method → optimization method | global sampling에서 local trajectory refinement로 전환 |
| POMDP → PDDLStream → SayPlan/MomaGraph | belief formulation → planning interface | partial observation과 geometry를 language/spatial plan으로 연결 |
| CHOMP/TrajOpt → Contact-Invariant/Global Contact-Rich | optimization method → contact formulation | smooth collision cost에서 contact sequence optimization으로 확장 |
| MuJoCo → Information-Theoretic MPC → learned model | simulator → controller → method | physics substrate가 model-based control로 연결 |
| force control → contact optimization → ForceVLA2 | controller interface → policy/deployment | explicit force/compliance를 learned action interface로 전달 |

| Foundation → transition → frontier | 계승·변화 | 아직 확인할 경계 |
|---|---|---|
| [Kalman Filter](../1960-2010/Journal-of-Basic-Enginee/1960_Journal-of-Basic-Enginee_A-New-Approach-to-Linear-Filtering-and-Prediction-Problems/01_overview.md) → [POMDP](../1960-2010/Artificial-Intelligence/1998_Artificial-Intelligence_Planning-and-Acting-in-Partially-Observable-Stochastic-Dom/01_overview.md) → runtime state belief | noisy observation의 recursive state estimate에서 hidden-state belief와 belief-conditioned decision으로 확장된다. | learned multimodal state에서 covariance/calibration이 실제 decision timing을 얼마나 예측하는가 |
| [A*](../1960-2010/IEEE-Transactions-on-Sys/1968_IEEE-Transactions-on-Sys_A-Formal-Basis-for-the-Heuristic-Determination-of-Minimum/01_overview.md) → [LGP](../2011-2020/IJCAI/2015_IJCAI_Logic-Geometric-Programming-An-Optimization-Based-Approach/01_overview.md) / [FFRob](../2011-2020/The-International-Journa/2018_The-International-Journa_FFRob-Leveraging-Symbolic-Planning-for-Efficient-Task-and/01_overview.md) → [PDDLStream](../2011-2020/ICAPS/2020_ICAPS_PDDLStream-Integrating-Symbolic-Planners-and-Blackbox-Samp/01_overview.md) | explicit cost-to-go search가 symbolic action skeleton과 continuous geometry/sampler를 함께 탐색하는 TAMP로 확장된다. | learned heuristic이 planning speed를 높이면서 feasibility와 completeness 성질을 얼마나 보존하는가 |
| [Hybrid Position/Force](../1960-2010/Journal-of-Dynamic-Syste/1981_Journal-of-Dynamic-Syste_Hybrid-Position-Force-Control-of-Manipulators/01_overview.md) / [Impedance Control](../1960-2010/Journal-of-Dynamic-Syste/1985_Journal-of-Dynamic-Syste_Impedance-Control-An-Approach-to-Manipulation-Part-ITheory/01_overview.md) → [Operational Space Formulation](../1960-2010/IEEE-JRA/1987_IEEE-JRA_A-Unified-Approach-for-Motion-and-Force-Control-of-Robot-M/01_overview.md) → [Dynamic Whole-Body Motion Generation](../2011-2020/T-RO/2013_T-RO_Dynamic-Whole-Body-Motion-Generation-under-Rigid-Contacts/01_overview.md) / [HQP](../2011-2020/IJRR/2014_IJRR_Hierarchical-Quadratic-Programming-Fast-Online-Humanoid-Ro/01_overview.md) → [Whole-Body NMPC](../2011-2020/RA-L/2018_RA-L_Whole-Body-Nonlinear-Model-Predictive-Control-Through-Cont/01_overview.md) | contact direction별 force/motion과 mechanical compliance에서 task-space dynamics, multi-contact constraints, hierarchy와 predictive control로 확장된다. | contact switching과 model error가 있을 때 compliance, feasibility와 real-time rate가 함께 유지되는가 |
| [PRM](../1960-2010/IEEE-T-RA/1996_IEEE-T-RA_Probabilistic-Roadmaps-for-Path-Planning-in-High-Dimension/01_overview.md) / [RRT](../1960-2010/Technical-Report/1998_Technical-Report_Rapidly-Exploring-Random-Trees-A-New-Tool-for-Path-Plannin/01_overview.md) → [CHOMP](../1960-2010/ICRA/2009_ICRA_CHOMP-Gradient-Optimization-Techniques-for-Efficient-Motio/01_overview.md) / [TrajOpt](../2011-2020/IJRR/2014_IJRR_Motion-Planning-with-Sequential-Convex-Optimization-and-Co/01_overview.md) | feasible configuration-space exploration에서 smooth cost와 constraint를 직접 최적화하는 trajectory representation으로 이동한다. | 초기화, narrow passage, dynamic obstacle와 빠른 replanning의 trade-off |
| [POMDP](../1960-2010/Artificial-Intelligence/1998_Artificial-Intelligence_Planning-and-Acting-in-Partially-Observable-Stochastic-Dom/01_overview.md) → PRM/RRT/trajectory optimization → [PDDLStream](../2011-2020/ICAPS/2020_ICAPS_PDDLStream-Integrating-Symbolic-Planners-and-Blackbox-Samp/01_overview.md) → [SayPlan](../2023/CoRL/2023_CoRL_SayPlan-Grounding-Large-Language-Models-using-3D-Scene-Gra/01_overview.md) / [MomaGraph](../2026/ICLR/2026_ICLR_MomaGraph-State-Aware-Unified-Scene-Graphs-with-Vision-Lan/01_overview.md) | hidden state/belief를 전제로 하는 stochastic decision에서 continuous feasibility, symbolic planning, language-conditioned scene abstraction과 장기 계획으로 이어진다. | learned scene state와 symbolic predicate가 실제 기하 feasibility·failure recoverability 및 실행 후 상태를 얼마나 충실히 반영하는가 |
| CHOMP/TrajOpt → [Contact-Invariant Optimization](../2011-2020/SCA/2012_SCA_Contact-Invariant-Optimization-for-Hand-Manipulation/01_overview.md) → [Global Contact-Rich Planning](../2023/T-RO/2023_T-RO_Global-Planning-for-Contact-Rich-Manipulation-via-Local-Sm/01_overview.md) / [Tight Convex Relaxations](../2024/RSS/2024_RSS_Towards-Tight-Convex-Relaxations-for-Contact-Rich-Manipula/01_overview.md) | collision 회피 중심 trajectory optimization에서 contact sequence와 nonsmooth dynamics를 결정변수로 다루는 방향으로 확장된다. | globality/relaxation quality가 실제 고차원 dexterous task에서도 계산 비용을 정당화하는가 |
| [MuJoCo](../2011-2020/IROS/2012_IROS_MuJoCo-A-Physics-Engine-for-Model-Based-Control/01_overview.md) → [Information-Theoretic MPC](../2011-2020/ICRA/2017_ICRA_Information-Theoretic-MPC-for-Model-Based-Reinforcement-Le/01_overview.md) → learned world-model planning/control | articulated contact simulation이 sampling-based receding-horizon optimization과 learned dynamics를 평가·제어하는 substrate가 된다. | simulator contact bias와 learned model error 아래 model-based utility가 real execution을 얼마나 예측하는가 |
| Hybrid/impedance/operational-space force control → contact optimization → [ForceVLA2](../2026/CVPR/2026_CVPR_ForceVLA2-Unleashing-Hybrid-Force-Position-Control-with-Fo/01_overview.md) | 명시적 force/position objective와 compliance가 language-conditioned learned policy의 action interface로 들어간다. | high-level semantic policy와 고주파 안정성 보장의 책임을 어디서 나눌 것인가 |

정독 시 sampling/optimization/control을 승패로 비교하지 않고, 각 component가 `global search`, `local refinement`, `constraint enforcement`, `feedback stabilization` 중 무엇을 맡는지 기록한다.

## 2026-10-23 근거 통합

| 비교 축 | 등록된 선행 | 현재 남길 구분 |
|---|---|---|
| D2: attachment를 포함한 실행 가능성 | [Geometric Fabrics](../2025/RA-L/2025_RA-L_Globally-Guided-Geometric-Fabrics-for-Reactive-Mobile-Mani/01_overview.md) (2025 RA-L); [WBAG](../2026/arXiv/2026_arXiv_WBAG-A-Whole-Body-and-Attached-Geometry-Safety-Framework-f/01_overview.md) (2026 arXiv) | Geometry를 유지한 planner·grasp ranking으로 충분한지 먼저 비교한다. VLA의 추가 선택이 필요한지는 미확보다. |
| D3: 사건 이후 새 목표 | [VoLo](../2026/CoRL/2026_CoRL_VoLo-A-Physical-Orchestrator-for-Open-Vocabulary-Long-Hori/01_overview.md) (2026 CoRL); [RePlan-Bot](../2026/CVPR-Workshop/2026_CVPR-Workshop_RePlan-Bot-Multi-Level-Replanning-for-Embodied-Instruction/01_overview.md) (2026 CVPR-Workshop) | 지시 교체·queue 취소·새 goal evaluator를 분리한다. 단순 predicate planner의 실패를 먼저 확인해야 한다. |

## 2026-12-05 추가 조사

### 범위와 검색

- 기간: 마지막 날짜 절(2026-10-19 추가 논문 비교·2026-10-23 근거 통합) 이후 2026-10-15~2026-12-05의 공개·갱신분. 창 직전 공개지만 기존 절에 없던 FreeBar(10-10)·PHRetune(10-05, v3 10-09)와 게재가 새로 확인된 arXiv:2603.16218도 넣었다. 목표 트리 [T3-B1·B2](../research/goal_tree.md#t3-b1-관측부터-첫-수정-명령까지의-지연-p95를-정의하고-잰다)(관측–명령 지연, 비동기·청크 실행)와 [T3-C2](../research/goal_tree.md#t3-c2-g1-하위-제어기wbc-경계와-제어-이득-의존)(하위 제어기·이득 경계)를 우선했다.
- arXiv MCP(cs.RO, 날짜순, 2026-12-05): ① `("action chunking" OR "action chunk") AND (asynchronous OR "real-time" OR latency OR delay)` 49건 ② `("low-level controller" OR "impedance control" OR "controller gains" OR "PD gains" OR "stiffness") AND ("vision-language-action" OR VLA OR "visuomotor policy" OR "imitation learning")` 10건 ③ `("model predictive control" OR MPC OR MPPI OR "whole-body control" OR "quadratic program") AND ("vision-language-action" OR VLA OR "learned policy" OR "diffusion policy" OR "foundation model")` 25건. 명령 주기·이득 보조 질의 2건(`"control frequency" OR "command rate" …`, `"controller gain" OR "PD gains" OR "impedance gains" …`)은 arXiv 429로 결과를 받지 못했다.
- WebSearch(2026-12-05): `CoRL 2026 accepted papers action chunking real-time control VLA`, `arXiv 2026 "controller gains" robot policy learning stiffness imitation learning November 2026`. 게재는 Crossref(IEEE DOI)로 확인했다. CoRL 2026 공식 목록 페이지와 OpenReview API는 본문을 받지 못해 CoRL 표기는 저자 표기로만 적는다.
- 서지·초록은 arXiv abs 페이지와 export API로 대조했다. 아래 `[외부]` 수치는 모두 초록이다. 실행 시간 방법의 비용 상세는 [VLA 경량화](./04-2_vla_efficiency.md)에 두고, 여기서는 제어 루프와 하위 제어기 경계만 본다.

### 새로 확인한 흐름

- **비동기 청크 실행의 초점이 지연 숨기기에서 청크 경계 정합과 실행 지평 선택으로 옮겨 갔다.** [외부] [FreeBar](https://arxiv.org/abs/2610.14997)는 연속 청크의 일관성을 CBF식 제약으로 두고 닫힌 형태로 보정해 단순 비동기 대비 성공률 +10–15%, RTC 대비 청크당 지연 45% 이상 감소를 보고한다. [PACT-VLA](https://arxiv.org/abs/2610.28019)는 추론 지연 중 도착한 관측으로 후보 청크를 고르고(실물 3과제 60→82%), [SAVE-WAM](https://arxiv.org/abs/2611.36361)은 비동기 청크를 동기 궤적 대비 이탈로 검증한다(Hanging Mug 2→42%). [AnyH](https://arxiv.org/abs/2612.04360)는 실행 지평을 런타임 입력으로 바꿔 고정 지평의 성공 0 구간(컨베이어 속도·지연 변화)을 없앴다고 한다(지연 주입 실물 59/60). 모두 (초록). 등록 근거로는 재학습 없는 가속이 이동 표적에서는 개선되지 않은 pr-1177 [관측]과 RTC pr-1002(`ABSTRACT_CHECKED`)가 있다.
- **반응성은 정책만큼 실행 파이프라인에서 갈린다는 통제 비교가 나왔다.** [외부] π0.5로 예측·실행 지평과 동기·비동기를 바꾼 [What Makes a VLA Reactive?](https://arxiv.org/abs/2611.15491)는 최적 예측 지평이 약 1초이고, 궤적 연속성을 지키는 방법이 지연만 줄이는 방법보다 낫고, 컨베이어 과제에서는 실행 지평 변경이 정책 적응(잠재 공간 RL)만큼의 이득을 냈다고 보고한다(초록). [Refinement vs. Replanning](https://arxiv.org/abs/2611.19034)은 동결 SmolVLA(동기 LIBERO, K=50)에서 실행 지평 2일 때 denoising 2회가 5회보다 139/160 대 122/160(+10.6pp)이었다고 한다(초록). 생성 반복보다 관측 갱신 빈도가 성공을 좌우하는 조건이 있다는 해석이다 [추론].
- **오프라인 비교에서 실행 지연과 청크 경계를 빼면 정책 순위가 바뀐다.** [외부] [Imagination Needs the Right History](https://arxiv.org/abs/2611.37173)는 같은 자료·행동 공간의 flow VLA와 video-diffusion WAM(양팔+20자유도 손, 9단계)을 비교했다. 조밀한 시각 이력에서는 WAM이 1.9 mm 앞서지만, 측정 지연(100 대 308 ms) 뒤 실제 실행되는 행동으로 채점하면 VLA가 4.0 mm 앞서고, 두 정책 모두 청크 경계에서 약 19 mm(자연 프레임 이동의 약 3배) 튄다(초록, 오프라인 held-out).
- **하위 제어기 경계의 오차를 정책 재학습 없이 실행층에서 보정하는 갈래가 생겼다.** [외부] [SPINDLE](https://arxiv.org/abs/2611.41225)은 동결 VLA 아래에서 국소 선형 명령–운동 모델과 0.18M 잔차로 고유감각 부족분을 역산해 다음 행동에 더한다(LIBERO-Object 감쇠·마찰 주입 +17.7–33.3pp, myCobot 실물 240회 +6.7–13.3pp, 단계당 CPU 0.4 ms). [Control-Aware Command Generation](https://arxiv.org/abs/2611.11089)은 불연속 예측에서 연속 목표를 만드는 일을 추적 제어 문제로 둔다(ACT·OpenVLA-OFT 양팔). [PHRetune](https://arxiv.org/abs/2610.05755)은 동결 정책의 임피던스 이득 배율을 시연에서 닫힌 형태로 구해 LIBERO에서 Diffusion Policy 최대 +9.4pp, SmolVLA·OpenVLA-OFT 모든 과제 개선을 보고한다. 모두 (초록). 저주기 자세만 내는 VLA가 높은 강성에 의존한다는 [속도 feedforward](https://arxiv.org/abs/2603.16218)는 Crossref에서 IROS 2026 게재를 확인했다. 기준점은 이득 선택이 BC 성공률을 바꾼다는 pr-1197 [관측]이다.
- **빠른 감각을 청크 사이에 넣는 2층 구조가 늘었다.** [외부] [T-WLA](https://arxiv.org/abs/2610.28814)는 시각 메모리를 캐시한 촉각 편집기로 미실행 행동을 보정해 실물 4과제 51.0% 대 23.0%를, [RT²C](https://arxiv.org/abs/2611.38170)는 동결 백본 위 촉각 모듈과 Feedback Replay를, [PEACH](https://arxiv.org/abs/2612.05027)는 수백 fps 영상과 약 100 Hz 행동 전문가로 컨베이어 파지 86.9% 대 15.0%(시뮬레이션 예비, 실물 미검증)를 보고한다. 모두 (초록).
- **계획·MPC와 학습 정책의 결합은 "제어기가 도달할 수 있는 계획"과 "planner 반복 감소"로 모인다.** [외부] [SWAN](https://arxiv.org/abs/2611.28616)은 MPPI 제안 전체를 청크 정책으로 학습·개선해 31개 연속 제어 과제에서 MPPI 반복을 50% 줄이고 Go2 실물로 옮겼다. [VQ-WM](https://arxiv.org/abs/2610.25600)은 이산 잠재 탐색과 시각 피드백 제어기를 제어기 도달 시간 기반 거리로 잇고, 기존 VLA·WAM은 해답 궤적이 학습 자료에 있을 때만 하노이 탑을 풀었다고 보고한다. [REA](https://arxiv.org/abs/2610.42053)는 "실행 중인 정책은 상위 모델을 기다리지 않는다"를 런타임 규칙으로 둔다(LIBERO-Pro 95.9%, G1 실물 이전). 모두 (초록).

### 기존 서술의 보완·정정

- [Reading Path](#reading-path)의 계보(Kalman → … → Whole-Body NMPC → contact-aware planning)는 학습 정책의 실행 타이밍(청크 길이·비동기 실행·관측 갱신)을 다루지 않는다. 위 첫 세 흐름은 이 시간 축을 제어 루프 설계 문제로 다루므로 보완이 필요하다. 해당 등록 논문(pr-1002, pr-1086, pr-1177, pr-1201)은 VLA 트랙에 있어 이 문서 queue에는 없다.
- [Dependency and Evolution](#dependency-and-evolution) 마지막 행(force control → contact optimization → ForceVLA2)의 "상위 정책과 고주파 안정성의 책임을 어디서 나눌 것인가"에 대해, 2026-10~12 후속은 정책을 고정하고 실행층(이득 재조정·명령 생성·고유감각 보정)이 책임지는 쪽으로 간다(PHRetune, SPINDLE, Control-Aware Command Generation, 속도 feedforward; 모두 [외부]). 정책 기여와 실행층 기여를 같은 예산에서 분리한 비교는 찾지 못했다 [추론].
- [Relation type index](#relation-type-index)의 "MuJoCo → Information-Theoretic MPC → learned model" 행은 learned dynamics를 MPC에 넣는 방향만 적는다. SWAN([외부] arXiv:2611.28616, 초록)은 반대로 MPPI 제안을 정책이 흡수해 planner 반복을 줄이는 방향을 보인다.
- 사실 오류로 정정할 서술은 없음.

### 추가 비교표

| 논문 | 공개·게재 | 바꾼 것 | 평가 조건 | 근거 |
|---|---|---|---|---|
| [FreeBar](https://arxiv.org/abs/2610.14997) | arXiv 2026-10-10 (저자 표기 CoRL 2026, 공식 미확인) | 연속 청크 일관성을 CBF식 제약으로 닫힌 형태 보정 | Kinetix·RoboCasa·실물 여러 기체, 여러 VLA | [외부] 초록 |
| [PACT-VLA](https://arxiv.org/abs/2610.28019) | arXiv 2026-10-20 | 추론 지연 중 도착한 관측으로 후보 청크 선택 | Kinetix(4-step 지연)·LIBERO(GR00T N1.7)·실물 3과제(π0.5) | [외부] 초록 |
| [SAVE-WAM](https://arxiv.org/abs/2611.36361) | arXiv 2026-11-26 | 비동기 청크를 동기 궤적 이탈로 검증해 재계획 | LingBot-VA+FDM, 시뮬레이션·실물 | [외부] 초록 |
| [AnyH](https://arxiv.org/abs/2612.04360) | arXiv 2026-12-02 | 실행 지평을 런타임 입력으로(한 번 생성) | A2A·Consistency Policy·π0.5, 컨베이어 속도·지연, Franka 실물 60회 | [외부] 초록 |
| [What Makes a VLA Reactive?](https://arxiv.org/abs/2611.15491) | arXiv 2026-11-11 (CoRL 2026 워크숍) | 예측·실행 지평, 동기·비동기, 잠재 RL 적응을 통제 비교 | π0.5, 동적 시뮬레이션 2종·실물 3과제 | [외부] 초록 |
| [Refinement vs. Replanning](https://arxiv.org/abs/2611.19034) | arXiv 2026-11-14 (NeurIPS 2026 워크숍) | denoising 횟수 대 재계획 빈도의 연산 배분 | 동결 SmolVLA, 동기 LIBERO, K=50, 조건당 160회 | [외부] 초록 |
| [Imagination Needs the Right History](https://arxiv.org/abs/2611.37173) | arXiv 2026-11-27 | 측정 지연 뒤 실행 행동으로 VLA·WAM 채점 | 양팔+20자유도 손 9단계, 시연 2,932개, 오프라인 held-out | [외부] 초록 |
| [SPINDLE](https://arxiv.org/abs/2611.41225) | arXiv 2026-11-30 | 동결 VLA 아래 고유감각 부족분 역산 보정 | LIBERO-Object 300 맥락(감쇠·마찰 주입), myCobot 320 실물 240회 | [외부] 초록 |
| [Control-Aware Command Generation](https://arxiv.org/abs/2611.11089) | arXiv 2026-11-08 (NeurIPS 2026 워크숍) | 불연속 예측 → 연속 목표를 추적 제어로 생성, 적응적 행동 건너뛰기 | ACT·OpenVLA-OFT, 양팔 실물 | [외부] 초록 |
| [Velocity Feedforward for VLA](https://arxiv.org/abs/2603.16218) | IROS 2026 (Crossref DOI 10.1109/IROS61738.2026.11777054) | 자세 청크에 속도 feedforward(유한차분·B-spline) 추가 | π0.5 미세조정, 접촉 큐브 삽입 1과제 | [외부] 초록 |
| [PHRetune](https://arxiv.org/abs/2610.05755) | arXiv 2026-10-05 (v3 10-09) | 동결 정책의 임피던스 이득 배율을 시연 기반 port-Hamiltonian 모델로 도출 | LIBERO(Diffusion Policy), SmolVLA·OpenVLA-OFT, 실물 4과제 | [외부] 초록 |
| [SWAN](https://arxiv.org/abs/2611.28616) | arXiv 2026-11-21 | MPPI 제안을 혼합 인자분석 청크 정책으로 표현하고 advantage로 개선 | DMControl·HumanoidBench·MyoSuite 31과제, Go2 실물 | [외부] 초록 |
| [VQ-WM](https://arxiv.org/abs/2610.25600) | arXiv 2026-10-19 (v3 11-23) | 이산 잠재 탐색 + 시각 피드백 제어기, 도달 시간 quasi-metric | 하노이 탑 실물, 조작·이동 시뮬레이션 | [외부] 초록 |
| [Same Path, Less Time](../2026/arXiv/2026_arXiv_Same-Path-Less-Time-Training-Free-Fast-Execution-of-Vision/01_overview.md) (pr-1177) | arXiv 2026-11-01 | 재학습 없이 지연 아래 실행 가속 | π0.5·SmolVLA, LIBERO·LIBERO-Dynamic, 조합당 100회 | [관측] [평가 노트](../2026/arXiv/2026_arXiv_Same-Path-Less-Time-Training-Free-Fast-Execution-of-Vision/04_evaluation.md) |

## Open Questions

질문마다 한 줄이다. 근거·서술과 후속 연구 확인은 [계획과 제어 gap 신호](../research/gaps/01_control_gaps.md)에 있다.

- [질문 표 (열린 질문 절 첫머리)](../research/gaps/01_control_gaps.md#질문-표-열린-질문-절-첫머리)
- [GAP-PLAN — 반응하는 상대가 있는 환경에서 안전 보장은 언제 유지되는가?](../research/gaps/01_control_gaps.md#gap-plan--반응하는-상대가-있는-환경에서-안전-보장은-언제-유지되는가)
- [GAP-HRI — 협업에서 질문·설명·행동 개입의 가치는 상대에 따라 어떻게 달라지는가?](../research/gaps/01_control_gaps.md#gap-hri--협업에서-질문설명행동-개입의-가치는-상대에-따라-어떻게-달라지는가)
- [실행 지연과 청크 경계를 반영해 채점하면 오프라인 정책 비교의 순위가 바뀌는가? (2026-12-05)](../research/gaps/01_control_gaps.md#신호)
- [학습 때 고정한 실행 지평은 지연·장면 속도가 바뀔 때 어디서 무너지는가? (2026-12-05)](../research/gaps/01_control_gaps.md#신호)
- [저가 매니퓰레이터의 구동기 오차와 정책 오차를 같은 예산에서 분리해 잴 수 있는가? (2026-12-05)](../research/gaps/01_control_gaps.md#신호)
