# 분야별 검색 지도

공백 탐색과 블라인드 스팟의 새로움 검증에 쓰는 검색어다. 찾은 논문이 원장에 없으면 [후보 목록](./candidates.md)에 둔다. [문헌 작업 안내](./README.md)

<a id="search-map-2026-11-17"></a>


현상·가정·경쟁 설명을 동의어로 검색한다. 서베이·큐레이션·arXiv·연구실 발표로 후보를 찾고, 가장 가까운 3–5편의 본문·참고문헌·후속 인용을 따라간다. 최근 흐름은 현재 연도를 포함한 3개 연도로, 기반 연구는 연도 제한 없이 본다. 공개·게재 여부와 실험 조건은 원 출처에서 확인한다. 출처 확인 순서는 [레지스트리 규칙](../CLAUDE.md#문헌)을 따른다. 분야별 흐름은 [로보틱스 동향](../synthesis/ROBOTICS_TRENDS.md)에 있다.

| 분야 | 함께 돌려 검색할 표현 |
|---|---|
| VLA × RL 알고리즘 | RL fine-tuning, reinforced fine-tuning/RFT, post-training, off-policy/on-policy, offline-to-online, residual/action editing, advantage-conditioned, critic, Q-chunking, PPO/GRPO for diffusion/flow matching, noise-space steering, consistency policy, LoRA, test-time adaptation, self-improving |
| 보상·성공·진행도 | reward model, VLM-as-reward/judge, success detector/classifier, progress estimator, process reward, dense reward from video, reward hacking/calibration, failure analysis, goal-conditioned value, temporal distance |
| 실제 로봇 RL | real-world/sample-efficient RL, human intervention, DAgger, reset-free/autonomous reset, forward-backward policy, continual/lifelong/deployment-time learning |
| World model·상상 학습 | embodied world model, action-conditioned video, WAM, latent dynamics, imagination/model-based RL, Dreamer/MBPO, policy verification, real2sim/sim2real, digital twin, hallucination control, model-policy co-evolution |
| 3D·4D·동적 장면 | spatial/geometry-aware VLA, point-cloud policy, spatiotemporal/4D, scene flow, CoTracker/TAP, optical flow, dynamic manipulation, interception/catching/conveyor, 3D/4D Gaussian, VGGT/depth, multi-view consistency, viewpoint robustness |
| 물체 상태·추적 | 6D pose estimation/tracking, FoundationPose, novel-object/category-level/model-free pose, symmetry/occlusion/multi-hypothesis/SE(3) distribution, re-initialization/re-detection, object-centric policy/permanence, SAM2, grounding/keypoint/affordance, active perception/next-best-view |
| **신뢰성·불확실성·실패** | failure detection/prediction, runtime monitoring/verification, anomaly/OOD detection, covariate/policy/monitor drift, conformal prediction, ECE/calibration, selective prediction/abstention, epistemic/aleatoric UQ, hidden-state/latent probe, ensemble, failure attribution/root cause/taxonomy, perception vs policy failure, recovery/rollback/retry, confidence gate/fallback, graceful degradation |
| 기억·장기 작업 | memory-augmented/retrieval-augmented policy, episodic/working/spatial/object/failure memory, non-Markovian/POMDP, history compression/keyframe/recurrent/Mamba, negative experience, retrieve-then-steer, progress tracking |
| 안전 | safe/constrained RL/CMDP, safety filter/CBF, chunk-level safety, shielding/reachability/runtime assurance, semantic safety, fragile-object/HRI/whole-body safety, adversarial attack/backdoor |
| 일반화·평가 | LIBERO/Plus/PRO/Safety, VLABench, RoboTwin, SimplerEnv, ManiSkill, RoboMME, MIKASA-Robo, DOMINO, CALVIN, camera/light/layout/instruction shift, cross-embodiment, sim-real correlation, reproducibility/evaluation harness |
| 효율·배포 | small/efficient VLA, SmolVLA, quantization/distillation/token caching/early exit, action/real-time chunking, asynchronous/latency-aware control, on-device, inference-time compute/speculative decoding/dual system |
| 데이터 | augmentation/domain randomization, synthetic/video-to-action/latent action, egocentric video, UMI/teleoperation quality, curation/filtering, failure/counterfactual/recovery data, perturbation injection |
| 기반 모델의 역할 | hierarchical VLA, VLM planner, embodied reasoning/chain-of-thought, code-as-policy/skill library, agentic policy, closed-loop monitoring, 단일 정책·공유 학습과 배포 시 모듈 연결 구분 |
| 비전 + 촉각·힘 | visuo-tactile, force-aware VLA, contact-rich manipulation/insertion, proprioception fusion, adaptive/variable impedance |

## 검색식 예시

```text
("VLA" OR "vision-language-action") ("failure detection" OR "runtime monitoring")
"robot manipulation" "perception failure" "policy failure"
"VLA" "failure attribution" recovery
"VLA" "policy update" (calibration OR "monitor drift")
"object pose uncertainty" (manipulation OR "fallback policy")
"pose tracking" "failure recovery" manipulation
"VLA" "residual RL" perception
"VLM reward" "failure detector" "real-world RL"
"negative memory" "failure retrieval" "robot policy"
"conformal prediction" "VLA" recalibration
"perception uncertainty" ("safety filter" OR "control barrier function")
"dynamic manipulation" "motion uncertainty" policy
("diffusion policy" OR "flow matching") "reinforcement learning" contact
"vision-language-action" "language grounding" "reinforcement learning"
```
