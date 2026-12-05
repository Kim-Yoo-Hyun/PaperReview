# 3D 인식 gap 신호

짝 문서(분야 정리): [07_perception.md](../../synthesis/07_perception.md)

맨 위 신호 표가 이 문서의 기준이다. 형식과 채우는 시점은 [research/와 synthesis/의 역할](../README.md#research-vs-synthesis) 4번에 있다.

## 신호

| 신호 | 출처 | 후속 연구 확인 | 상태 |
|---|---|---|---|

## 옮긴 절 목록

2026-12-05에 짝 문서의 열린 질문·한계·공백 절을 원문 그대로 옮겼다. 연구자 해석(`CURATION-HYPOTHESIS`)이며 재개 승인이 아니다. 그 안의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#moved-verdicts-2026-12-05)로 다시 옮기고 절 머리에 링크를 남겼다. 서술 안의 TODO·주제 index·후보 번호 참조는 고정 커밋 `1c58a04`의 [TODO](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/TODO.md)와 [연구 주제 목록](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/work/research_topics/README.md) 기준이다.

| 절 | 옮겨 온 곳 |
|---|---|
| [물체 pose 모호성과 작업에 필요한 geometry — 2026-11-17](#물체-pose-모호성과-작업에-필요한-geometry--2026-11-17) | 07_perception.md |
| [미지의 손목 카메라 장착 변화와 행동 기반 적응 — 2026-11-17](#미지의-손목-카메라-장착-변화와-행동-기반-적응--2026-11-17) | 07_perception.md |
| [GAP-GEOMETRY — 지도 안에서 안전한 경로가 실제 공간에서도 안전하려면 무엇이 필요한가?](#gap-geometry--지도-안에서-안전한-경로가-실제-공간에서도-안전하려면-무엇이-필요한가) | 07_perception.md |

## 07_perception.md 열린 질문에서 옮긴 서술

<a id="pose-reconstruction-2026"></a>
### 물체 pose 모호성과 작업에 필요한 geometry — 2026-11-17

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#perception--물체-pose-모호성과-작업에-필요한-geometry--2026-11-17)로 옮겼다.

**CURATION-HYPOTHESIS / 추가 탐색, 새 정독·실험 결과 아님.** [DISaM](https://proceedings.mlr.press/v270/dass25a.html)은 행동 불확실성에 따른 관측, [ATAP](https://arxiv.org/html/2609.23504v1)은 affordance 가설의 다음 시점 검증, [Naik 등](https://arxiv.org/abs/2403.10874)은 pose 오차와 허용 오차 분포의 성공 평가를 이미 다룬다. 남을 수 있는 질문은 **여러 pose에서 공통으로 성공하는 행동의 존재**를 학습하면 pose entropy·action disagreement와 달리 불필요한 재관측을 줄일 수 있는가다. N1에서 **공통 성공 행동 선택 원리도 기존 허용 오차 평가의 확장으로 구현 가능**함을 확인해, 공유 VLA 표현의 성공 양립성 학습이 같은 label의 lookup/분리 classifier보다 유용한지로 좁혔다. DISaM은 context별 행동 분포 간 KL이므로 같은 다봉 분포는 높은 원시 분산에도 KL이 0일 수 있다. Valid multimodality는 승리 예측이 아닌 음성 대조다. 네 사례는 논리 명세이며 측정 결과가 아니다. [POSE-ACTIVE의 선행·사례·대안](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/pose_active_perception/%EB%82%B4%EC%9A%A9/README.md). 원 VLA에 pose 조건이 없으므로 같은 RGB 반복 점수를 pose별 KL로 쓰지 않는다. Frozen feature head는 진단이며 공동 정책 학습과 구별한다.

**2026-11-18 TASK-GEOMETRY-N1 / CURATION-HYPOTHESIS.** [Robo3R](https://roboticsproceedings.org/rss22/p056.html)·[GeoPredict](https://arxiv.org/html/2512.16811v1)·[PRISM](https://arxiv.org/html/2610.14704v1)에 더해 [Estimate, Don't Imitate](https://arxiv.org/html/2609.34018v1)의 정책 민감도 기반 추정 학습, [geometry 영향 분석](https://arxiv.org/html/2605.24642v1)의 reconstruction-quality/성공률 비교를 확인했다. 일반적인 task-aware geometry loss나 단순 상관 분석으로는 기여가 부족하다. 질문을 **동일 state·정책에서 입력 geometry 오류를 개입하고 ROI·보정·행동 일치 이후 작업별 잔여 실패를 설명할 수 있는가**로 좁혔다. SpatialVLA는 camera-depth·area 축소·두 no-grad 경계를 가지므로 임의 robot-frame XYZ나 바로 미분 가능한 geometry 경로로 간주하지 않는다.

**2026-11-18 등록 연결 / CURATION-HYPOTHESIS.** [FoundationPose](../../2024/CVPR/2024_CVPR_FoundationPose-Unified-6D-Pose-Estimation-and-Tracking-of/01_overview.md)·[RFMPose](../../2025/NeurIPS/2025_NeurIPS_RFMPose-Generative-Category-level-Object-Pose-Estimation-v/01_overview.md)는 pose 가설의 생성/점수 가정, [ActiveODPE](../../2026/IJRR/2026_IJRR_Active-6D-pose-estimation-for-textureless-objects-using-mu/01_overview.md)는 pose 정확도 중심 관측, [다봉 pose 불확실성의 task 성공 평가](../../2025/Industrial-Robot/2025_Industrial-Robot_Robotic-task-success-evaluation-under-multi-modal-non-para/01_overview.md)는 성공 허용 집합의 직접 비교로 등록했다. [DISaM](../../2024/CoRL/2024_CoRL_Learning-to-Look-Seeking-Information-for-Decision-Making-v/01_overview.md)·[ATAP](../../2026/arXiv/2026_arXiv_Imagine-then-Verify-Affordance-Targeted-Active-Perception/01_overview.md)의 관측 목적을 함께 비교한다. 점수·likelihood를 보정된 posterior나 실제 행동 성공률로 간주하지 않는다. 추가/승격 문헌의 확인 범위는 [REG-R17](../../work/REGISTRY.md#reg-r18)을 따른다.

### 미지의 손목 카메라 장착 변화와 행동 기반 적응 — 2026-11-17

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#perception--미지의-손목-카메라-장착-변화와-행동-기반-적응--2026-11-17)로 옮겼다.

[CamVLA §5](https://arxiv.org/html/2607.05396v1#S5)는 손목 카메라 교란을 범위 밖으로 두며, [CoRe-VLA Fig.1](https://arxiv.org/html/2609.37150v1)은 외부 시점 변화 때 손목 장착을 유지한다. 알려지지 않은 wrist-to-EEF 변환을 영상·고유감각·행동 이력으로 추정하는 VLA가, 같은 시간의 고전적 보정/시점 증강보다 유용한가? 일반 능동 관측이나 hand–eye calibration 자체는 기존 방법이다. 외부 view만으로 충분한 경우와 구별하며 RL 필요성도 확인해야 한다. [새 분야 비교·최소 사례·대안](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/NEW_FIELD_SCOUT_2026-11-17.md#camera). 추가 확인한 [ICWM](https://arxiv.org/abs/2606.26025)은 짧은 자가 상호작용으로 시스템 구성을 추론해 카메라 변화에 적응하므로 기여 경계를 더 좁힌다. 아직 효과·독립 신규성을 검증하지 않았고 사용자 reading status는 바꾸지 않았다.

| 질문 | 구별할 예측 | 최소 대조·중단 조건 | 근거/판정 |
|---|---|---|---|
| C1 정보/행동 비용 | 관측 primitive의 정보 이득이 같은 시간·자세의 wait/move 대조 이후에도 남는가? | 추가 sensor/data·aligned adaptation을 통제한다. Native base competence와 물리 관측 primitive 미확보 상태를 유지한다. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-20_vla_rl/C1_REVIEW.md) |
| Stale spatial memory | Fresh/stale/masked memory에서 행동이 실제로 달라지고 uncertainty가 intervention threshold를 보정하는가? | Cache 존재를 visual memory로 해석하지 않는다. | [검토 근거](../../../02_research/00_topics/RESULTS.md#rp3) |
| Geometry의 action utility | 동일 policy/planner에서 pose noise·scale error·map staleness를 분리하면 dense/object-centric/implicit state의 순위가 달라지는가? | Registration covariance·semantic correspondence 충돌을 downstream collision/contact·recovery로 평가한다. Reconstruction metric만으로 승격하지 않는다. | 기존 track 비교의 연구자 질문; native 효과 미검증 |

<a id="gap-geometry-2026"></a>
### GAP-GEOMETRY — 지도 안에서 안전한 경로가 실제 공간에서도 안전하려면 무엇이 필요한가?

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#perception--gap-geometry--지도-안에서-안전한-경로가-실제-공간에서도-안전하려면-무엇이-필요한가)로 옮겼다.

- 갱신: 2026-10-23. `CURATION-HYPOTHESIS`; 3D vision·SLAM·uncertainty·motion planning 질문. [확장 조사·출처](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/BROAD_RESEARCH_GAP_SCOUT_2026-10-23.md).
- **직접 근거:** [VGGT, CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_VGGT_Visual_Geometry_Grounded_Transformer_CVPR_2025_paper.html)는 feed-forward geometry를, [CG-SLAM, ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/3580_ECCV_2024_paper.php)은 uncertainty-aware tracking/mapping을 다룬다. [Splat-Nav, T-RO 2025](https://doi.org/10.1109/tro.2025.3552348)는 Gaussian map의 안전 corridor와 localization을 결합한다. [SAFER-Splat §VIII](https://arxiv.org/html/2409.09868v1)은 지도 정확성 가정과 dynamic object·pose error 한계를 직접 명시한다. Rendering/geometry confidence와 실제 collision probability는 같은 양이 아니다.
- **이미 존재하는 확장:** [POMATO, ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_POMATO_Marrying_Pointmap_Matching_with_Temporal_Motions_for_Dynamic_3D_ICCV_2025_paper.html)는 dynamic pointmap/temporal motion을, [VGGT outlier-view rejection, CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Han_Emergent_Outlier_View_Rejection_in_Visual_Geometry_Grounded_Transformers_CVPR_2026_paper.html)은 distractor view를 다룬다. [AirSplan](https://arxiv.org/abs/2609.21226)은 normalized splat과 continuous-time collision constraint를 결합한다(IROS 2026은 저자 표기). Dynamic mapping·confidence filtering·GSplat safety filter 자체는 새 공백으로 제안하지 않는다.
- **좁힐 질문 — 연구자 해석:** 보이지 않거나 얇은 장애물이 지도에서 빠진 경우와 관측한 표면의 위치 오차를 구별할 수 있는가? 동일 pose/scale 보정 아래 **free-space로 오판한 영역**의 위험을 예측하는 confidence가 새로운 scene·sensor에서도 유효한가? 완전히 미관측된 공간은 추가 가정 없이 안전하다고 식별할 수 없으므로 unknown으로 처리하거나 관측을 요구하는 선택도 포함한다.
- **최소 비교:** 동일 planner/controller·RGB/RGB-D 입력·map resolution·latency에서 occupancy/TSDF의 unknown-space 처리, raw geometry confidence, depth/pose calibration, conservative inflation, calibrated residual을 비교한다. Scene 단위 holdout과 thin/occluded/dynamic 조건을 분리하고 ground-truth geometry로 swept-volume false-free-space rate·collision·통과율·추가 관측/정지 비용을 측정한다. 영상 PSNR·평균 depth error만으로 판정하지 않는다.
- **기각·기여 가능성:** Localization correction이나 고정 margin만으로 같은 collision–progress 곡선을 얻으면 새 representation의 주장을 줄인다. 의미 있는 결과는 지도의 오류 종류와 action 위험의 관계, confidence를 사용할 수 있는 조건, 또는 실패를 줄이는 표현/보정이다.
- **GAP-W2 직접 비교 후 수정:** [PwC, CoRL 2024/PMLR 2025](https://proceedings.mlr.press/v270/dixit25a.html)는 환경 단위 calibration으로 closed-loop state shift를 다루고, [v2 §3–4·F.3](https://arxiv.org/html/2403.08185v2)은 unknown-space와 일반 occupancy predictor까지 다룬다. [SemSafe-3DGS §III–IV](https://arxiv.org/html/2609.19330v1)는 trajectory-relevant active perception을 이미 제안한다(preprint). 따라서 calibration·unknown-space·active sensing의 결합 자체를 신규 기여로 삼지 않는다. PwC가 포괄하는 policy/state 변화와 환경·sensor 분포 가정 밖의 변화를 혼동하지 않는다.
- **공정성 보강:** [AirSplan §IV-B3·V-B](https://arxiv.org/html/2609.21226v1)의 conformal inflation은 FRS 근사의 보정이며 지도 완전성 보정과 다르다. 그 실험의 depth supervision도 baseline 간 동일하지 않다. 같은 입력·nominal planner에서 독립 GT와 collision–progress 곡선을 비교해야 한다. Splat-Nav/PwC 공개 source는 확인했지만 scene payload·calibration coverage·native runtime은 미검증이다.

**Metadata 정합 완료 (META-W1, 2026-10-23):** `pr-0284`의 canonical publication·경로를 T-RO 2025로 수정했다. IROS 2025 발표는 저자 연구실의 별도 기록이며 발표 형식은 미확인이다. 같은 paper ID·NEXT tier·기존 본문 분석과 읽기 상태를 보존했다. [출처·경로 이관 기록](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/SPLAT_NAV_METADATA_2026-10-23.md).
