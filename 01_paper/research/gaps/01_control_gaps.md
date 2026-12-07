# 계획과 제어 gap 신호

짝 문서(분야 정리): [01_control.md](../../synthesis/01_control.md)

맨 위 신호 표가 이 문서의 기준이다. 형식과 채우는 시점은 [research/와 synthesis/의 역할](../README.md#research-vs-synthesis) 4번에 있다.

## 신호

| 신호 | 출처 | 후속 연구 확인 | 상태 |
|---|---|---|---|
| 10Hz RL 전문가가 모은 자료로 추론 속도 때문에 4Hz로만 도는 VLA(OpenVLA)를 미세조정하면, 같은 1kHz 임피던스 하위 제어기 아래에서도 명령 주기 차이로 시스템 동역학이 달라져 정밀 과제의 개선이 덜 옮겨진다 | [pr-0886](../../2025/RSS/2025_RSS_RLDG-Robotic-Generalist-Policy-Distillation-via-Reinforcem/04_evaluation.md) 그림 2 p.5(10Hz·4Hz·1kHz)·§4.2 p.8(주기 차이를 원인으로 지목); [synthesis Reading Path](../../synthesis/01_control.md#reading-path)(VLA/RL이 실행할 action·controller interface 초점) | 2026-12-05 · ("control frequency" OR "action frequency" OR "frequency mismatch") AND (distillation OR distill) AND (VLA OR "vision-language-action" OR generalist)(arxiv, cs.RO, 2025 이후 1건, 무관) / ("control frequency" OR "control rate" OR "action frequency") AND "reinforcement learning" AND (VLA …)(arxiv, 2건, 무관) · 명령 주기 차이를 통제한 증류 후속 없음 | 미해결 |
| 같은 시연을 다른 위치 제어 이득(강성·감쇠)의 목표로 바꿔 BC를 학습하면 성공률이 크게 달라진다(시뮬레이션 6과제 모두 저강성·고감쇠 영역 우세; 식기세척기 70.1% 대 45.6%, 블록 쌓기 85.1% 대 39.0%) | [pr-1197](../../2026/RSS/2026_RSS_Tune-to-Learn-How-Controller-Gains-Shape-Robot-Policy-Lear/04_evaluation.md) 부록 표 II; [synthesis 계보](../../synthesis/01_control.md#dependency-and-evolution)(force control → ForceVLA2 행: 상위 정책과 고주파 안정성의 책임 분담) | 2026-12-05 · "controller gains stiffness imitation learning cross-embodiment VLA low-level controller mismatch"(WebSearch) → get_abstract(arxiv) · [외부] arXiv:2610.39280: 제어기 6종·이득·순응 변화가 섞인 자료에서 단순 병합 대비 평균 +33pp, 처음 보는 이득에서 52% 성공(초록). 2026-12-05 재확인: WebSearch `arXiv 2026 "controller gains" robot policy learning stiffness imitation learning November 2026` → arXiv abs · [외부] arXiv:2610.05755(PHRetune): 동결 정책의 임피던스 이득 배율을 시연 기반 port-Hamiltonian 모델로 닫힌 형태 도출, LIBERO Diffusion Policy 최대 +9.4pp, SmolVLA·OpenVLA-OFT 모든 과제 개선(초록). 학습 전 이득 선택이 아니라 배포 이득 재조정이다 | 보류(미등록 후속 arXiv:2610.39280·2610.05755 정독 필요) |
| 하위 제어 이득이 달라지면 RL은 이득마다 행동 배율 등 설정을 다시 탐색해야 성공 설정에 도달한다(이득당 50회 탐색) | [pr-1197](../../2026/RSS/2026_RSS_Tune-to-Learn-How-Controller-Gains-Shape-Robot-Policy-Lear/04_evaluation.md) 표 I·그림 10 | 2026-12-05 · 위 행과 같은 검색 · 이득 변화에 따른 RL 재탐색 비용을 다룬 후속 미발견. 2026-12-05 재확인: 위 WebSearch · [외부] arXiv:2611.19153(ImpedanceMimic)은 관절별 강성·감쇠를 RL 행동으로 둬 고정 이득의 운동·힘 추종 상충을 피한다(사람 동작 모방, 휴머노이드 zero-shot, 초록). 이득이 바뀔 때의 재탐색 비용 비교는 아니다 | 미해결 |
| 시뮬레이션에서 학습한 정책을 강성·감쇠가 모두 큰 이득으로 실물 FR3에 옮기면 고주파 진동으로 궤적 오차가 커지고, 도메인 랜덤화를 써도 차이가 남는다(관절 도달 0.043 대 0.010, DR 0.060 대 0.018) | [pr-1197](../../2026/RSS/2026_RSS_Tune-to-Learn-How-Controller-Gains-Shape-Robot-Policy-Lear/04_evaluation.md) §IV-C·부록 표 VIII | 2026-12-05 · 위 행과 같은 검색 · [외부] arXiv:2603.16218: 저주기 자세만 내는 VLA는 속도 feedforward가 없어 높은 강성에 의존한다고 보고(원인 쪽, 초록). 고강성 이득의 sim-to-real 진동을 다룬 후속 미발견. 2026-12-05 재확인: Crossref DOI 10.1109/IROS61738.2026.11777054 · arXiv:2603.16218은 IROS 2026 게재 확인, 속도 feedforward로 강성 의존을 줄인 평가는 접촉 큐브 삽입 1과제(초록). [외부] arXiv:2610.05755는 재조정 이득에서 VLA의 가속도·jerk 감소를 보고(초록). 고강성 sim-to-real 진동 자체를 다룬 후속은 여전히 미발견 | 미해결 |
| 소수 GPU로 학습한 휴머노이드 신경 전신 제어기는 제한된 동작 집합만 추종한다 | [pr-0872](../../2026/Science-Robotics/2026_Science-Robotics_SONIC-Supersizing-Motion-Tracking-for-Natural-Humanoid-Who/01_overview.md) p.1 초록; [평가](../../2026/Science-Robotics/2026_Science-Robotics_SONIC-Supersizing-Motion-Tracking-for-Natural-Humanoid-Who/04_evaluation.md) p.3·p.5(GPU 16→128장에서 같은 반복 수의 점근 성능 상승) | 2026-12-05 · ("whole-body controller" OR WBC) AND (VLA …) AND (interface OR command)(arxiv, cs.RO, 2025-06 이후 8건) · 저연산으로 같은 추종 범위를 얻은 후속 미발견. 원 논문은 GPU 128장·21k GPU시간(7일)으로 G1 범용 추종을 보고 | 해결됨 pr-0872(GPU 128장·21k GPU시간 학습, G1 조건) |
| 같은 자료·행동 공간으로 학습한 flow VLA와 video-diffusion WAM(양팔 7자유도+20자유도 손, 9단계 과제) 모두 연속 청크 경계에서 약 19 mm 튄다(자연 프레임 이동의 약 3배) | [외부] arXiv:2611.37173 초록(오프라인 held-out) — [synthesis 2026-12-05 추가 조사](../../synthesis/01_control.md#새로-확인한-흐름) | 2026-12-05 · arXiv `("action chunking" OR "action chunk") AND (asynchronous OR "real-time" OR latency OR delay)`(cs.RO, 2026-10-15~12-05, 49건) · 청크 경계 정합 방법 [외부] arXiv:2610.14997(FreeBar, 단순 비동기 대비 +10–15%)·2610.28019(PACT-VLA)는 있으나 고자유도 손 조건의 경계 점프는 재지 않았다(초록) | 보류(미등록 후속 arXiv:2610.14997 정독 필요) |
| 실행 지연을 무시한 오프라인 채점은 정책 순위를 뒤집는다: 조밀한 시각 이력에서는 WAM이 VLA보다 1.9 mm 정확하지만, 측정 지연(WAM 308 ms, VLA 100 ms) 뒤 실제 실행되는 행동으로 채점하면 VLA가 4.0 mm 더 정확하다 | [외부] arXiv:2611.37173 초록 — [synthesis](../../synthesis/01_control.md#새로-확인한-흐름); 목표 트리 [T3-B1](../goal_tree.md#t3-b1-관측부터-첫-수정-명령까지의-지연-p95를-정의하고-잰다) | 2026-12-05 · 위 검색 · 지연을 반영한 채점을 비교 기준으로 둔 후속 미발견. 저자도 운영자 블라인드 실물 비교는 가설·프로토콜로만 제시(초록) | 미해결 |
| 학습 때 실행 지평을 고정한 청크 정책은 추론 지연·장면(컨베이어) 속도가 바뀌면 성공률 0인 구간이 생기고, 최적 실행 지평은 체크포인트마다 다르다 | [외부] arXiv:2612.04360(AnyH)·2611.15491(π0.5 반응성 연구) 초록 — [synthesis](../../synthesis/01_control.md#새로-확인한-흐름); [T3-B2](../goal_tree.md#t3-b2-비동기청크-실행에서-성공률을-유지한다) | 2026-12-05 · 위 검색 · [외부] AnyH가 지평 조건부 정책으로 성공 0 구간을 없앴고 지연 주입 실물 59/60(초록). 등록 근거 pr-1177은 재학습 없는 가속이 이동 표적에서 개선되지 않음 [관측] | 보류(미등록 후속 arXiv:2612.04360 정독 필요) |
| 저가 6자유도 팔에서 50-step 청크를 open-loop로 실행하면 구동기 명령 감쇠·쿨롱 마찰·추종 지연에 취약하다. 정책은 그대로 두고 실행층에서 고유감각 부족분만 보정해도 LIBERO-Object 감쇠 주입에서 +24.3–32.3pp, 지속 마찰에서 +17.7–28.3pp가 회복된다 | [외부] arXiv:2611.41225(SPINDLE) 초록(시뮬레이션 300 맥락, myCobot 320 실물 240회 +6.7–13.3pp) — [synthesis](../../synthesis/01_control.md#새로-확인한-흐름); [T3-C2](../goal_tree.md#t3-c2-g1-하위-제어기wbc-경계와-제어-이득-의존) | 2026-12-05 · arXiv `("low-level controller" OR "impedance control" OR "controller gains" OR "PD gains" OR "stiffness") AND ("vision-language-action" OR VLA OR "visuomotor policy" OR "imitation learning")`(10건)·위 청크 검색 · 같은 논문이 동결 VLA용 실행층 보정기를 제안(초록). 독립 재현 없음 | 보류(미등록 후속 arXiv:2611.41225 정독 필요) |
| 장기 조합 과제(하노이 탑, 실물)에서 기존 VLA·WAM은 해답 궤적이 학습 자료에 있을 때만 성공한다 | [외부] arXiv:2610.25600(VQ-WM) 초록 — [synthesis](../../synthesis/01_control.md#새로-확인한-흐름) | 2026-12-05 · arXiv `("model predictive control" OR MPC OR MPPI OR "whole-body control" OR "quadratic program") AND ("vision-language-action" OR VLA OR "learned policy" OR "diffusion policy" OR "foundation model")`(25건) · [외부] VQ-WM이 짧은 play 자료와 이산 잠재 탐색+시각 피드백 제어기로 실물 100%, 시뮬레이션에서 기존 world model 대비 +13.3–85.3pp(초록) | 보류(미등록 후속 arXiv:2610.25600 정독 필요) |

## 옮긴 절 목록

2026-12-05에 짝 문서의 열린 질문·한계·공백 절을 원문 그대로 옮겼다. 연구자 해석(`CURATION-HYPOTHESIS`)이며 재개 승인이 아니다. 그 안의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#moved-verdicts-2026-12-05)로 다시 옮기고 절 머리에 링크를 남겼다. 서술 안의 TODO·주제 index·후보 번호 참조는 고정 커밋 `1c58a04`의 [TODO](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/TODO.md)와 [연구 주제 목록](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/work/research_topics/README.md) 기준이다.

| 절 | 옮겨 온 곳 |
|---|---|
| [질문 표 (열린 질문 절 첫머리)](#질문-표-열린-질문-절-첫머리) | 01_control.md |
| [GAP-PLAN — 반응하는 상대가 있는 환경에서 안전 보장은 언제 유지되는가?](#gap-plan--반응하는-상대가-있는-환경에서-안전-보장은-언제-유지되는가) | 01_control.md |
| [GAP-HRI — 협업에서 질문·설명·행동 개입의 가치는 상대에 따라 어떻게 달라지는가?](#gap-hri--협업에서-질문설명행동-개입의-가치는-상대에-따라-어떻게-달라지는가) | 01_control.md |

## 01_control.md 열린 질문에서 옮긴 서술

### 질문 표 (열린 질문 절 첫머리)

| 질문 | 구별할 예측 | 최소 대조·중단 조건 | 근거/판정 |
|---|---|---|---|
| 운반 feasibility | 동일 object/attachment 추정·grasp 후보·planning 시간에서 learned ranking이 planner 이후에도 실패를 줄이는가? | Planner timeout을 불가능 label로 쓰지 않는다. 동일 정보의 planner/ranker로 설명되면 새 방법 주장은 중단한다. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-22_d2_buildup/CLAIM_CONTRACT.md) |
| 사건 이후 instruction switch | 같은 observation/history와 continuation skill에서 새 목표의 가능성 판단이 native 실행과 분리되는가? | Predicate planner+동일 LL을 대조한다. 같은 물체의 불가능 goal과 pre/post feasible witness가 없으면 비교를 시작하지 않는다. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-22_d3_buildup/R1_REVIEW.md) |
| Navigation의 replanning | 동일 sensor·execution latency·replanning budget에서 NoMaD/NavDP의 순위가 유지되는가? | Privileged training과 controller를 맞추기 전 representation 개선으로 귀속하지 않는다. | 기존 track 비교의 연구자 질문; native 효과 미검증 |

<a id="gap-plan-2026"></a>
### GAP-PLAN — 반응하는 상대가 있는 환경에서 안전 보장은 언제 유지되는가?

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#control--gap-plan--반응하는-상대가-있는-환경에서-안전-보장은-언제-유지되는가)로 옮겼다.

- **직접 선행:** [GenSafeNav, CoRL 2025](https://proceedings.mlr.press/v305/yao25a.html)는 uncertainty-aware CRL뿐 아니라 부록의 robot visibility 교차 평가도 포함한다. [Who Moved My Distribution? §4](https://arxiv.org/html/2511.11567v1)는 내생적 shift를 직접 다루며 trajectory-max calibration·Lipschitz/contraction 조건을 사용한다. [Fb-CP, NeurIPS 2025](https://papers.nips.cc/paper_files/paper/2025/hash/ee1331338cdf0e4d1055304d875548df-Abstract-Conference.html)의 mission risk, [CERT-Replan, CoRL 2026](https://openreview.net/forum?id=xyRbF93MWh)의 위험 기반 mode 교체도 기존 결과다. 단순 reactive 비교·위험 trigger를 새 기여로 주장하지 않는다.
- **보장 경계:** trajectory/mission 보장이 있는 선행을 framewise 방법으로 낮춰 해석하지 않는다. 한편 [CoCoNav §IV](https://arxiv.org/html/2608.07751v1)의 실행 첫 step·미검출/미인증 fallback 빈도와 [CERT §6](https://arxiv.org/html/2610.09302v1)의 robot-responsive 반응 제외 조건은 episode 무충돌·교착 해소와 구별한다. CoCoNav·Who Moved·PopNavShift의 공식 채택은 미확인이다.
- **남길 질문 — 연구자 해석:** robot route/policy 변경이 상대 반응을 바꾼 직후 새 residual label이 도착하고 보정이 회복되기 전까지의 손실은, 단순 지연·예측 오류와 구별되는가? 동일 정보·예산에서 전환 event가 고정 wait/margin·adaptive CP보다 유용한 조건이 있는가? P4의 동결한 조건에서는 예상한 위험·보정 악화가 함께 나타나지 않았다.
- **비교·기각:** 1차 초안은 reactive/nonreactive × ego route 유지/변경 × actuator 지연이며, 동일 CV predictor·action 후보·물리 시간에서 fixed margin, timestamp-correct DtACI, rolling quantile, stop/wait/hysteresis를 비교한다. ORCA를 smooth/Lipschitz로 가정하지 않으며 별도 switching 반응법칙은 미정이라 제외했다. 실제 collision·coverage·near miss·진행/교착·fallback을 분리하며 단순 대안으로 설명되면 새 방법을 중단한다. Shadow calibration은 동일 관측열의 차이를 보지만 calibration의 인과 매개효과를 자동 입증하지 않는다.
- **자료·VLA 경계:** GenSafeNav의 실제 저장 설정·factory·ORCA human 반응은 연결되지만 valid-only ACI list·거리 정렬·자동 reset·truth lookahead baseline을 그대로 공정 비교에 쓰지 않는다. 현재 ABot point-goal은 pose/occupancy loop로, 반응형 human과 physical clock의 연결을 확인하지 못했다. THÖR-MAGNI는 실제 HRI 기록이지만 새 policy의 반사실 반응은 아니며 interpolation/best-marker 전처리를 online 관측으로 그대로 쓸 수 없다. 상태 기반 진단을 VLA 성능으로 부르지 않는다.
- **P4 결과:** 별도 episode-balanced calibration24개, dev12/test12 parameter-band scene에서384 branch를 실행했다. M1 무지연 위험 interaction +21.25pp지만 H5 miscoverage 변화 interaction −4.27pp로 joint gate 실패. 반응형 절대 위험은 유지5.42%→변경3.75%로 감소했으며, 양의 interaction은 비반응형의 더 큰 감소에서 왔다. 고정 margin/rolling quantile은 해당 변경 조건에서 유사한 진행·위험 screen 안에 있었고 wait의 낮은 위험에는 진행 손실이 따랐다. [분모·불확실성·shadow·한계](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/experiments/reactive_nav_pilot/RESULTS.md).

<a id="gap-hri-2026"></a>
### GAP-HRI — 협업에서 질문·설명·행동 개입의 가치는 상대에 따라 어떻게 달라지는가?

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#control--gap-hri--협업에서-질문설명행동-개입의-가치는-상대에-따라-어떻게-달라지는가)로 옮겼다.

- **직접 선행:** [RCIP, RSS 2024](https://www.roboticsproceedings.org/rss20/p027.html)·[UPS, RSS 2026](https://roboticsproceedings.org/rss22/p142.html)는 help routing을, [Ask-to-Clarify](https://arxiv.org/html/2509.15061v3)는 dialogue–manipulation 연결을 다룬다. [Failing Robot Ask §III-C·IV-C](https://arxiv.org/html/2609.21942v1)는 noisy scripted answerer와 비용을 이미 비교한다. [PACT §4–5](https://arxiv.org/html/2605.24350v1)는 partner/scene 변화, [UUPL, RSS 2025](https://www.roboticsproceedings.org/rss21/p091.html)은 user calibration을 다룬다. Noise·비용·개인화 하나를 추가하는 것만으로 차별화하지 않는다.
- **확인한 경계:** RCIP의 도움 후 정확 행동 가정과 low-level 실행 한계, UPS의 diffusion-policy 실험·faithful WM/narration·학습 후 재보정, PARTNR의 실제 참가자/simulator 평가와 재시도 집계, LLawCo의 통신 baseline 대비 주장을 구별했다. [CoRI](https://proceedings.mlr.press/v305/wang25e.html)의 communication clarity는 도움 선택의 task utility와 별도다. 특정 논문의 미평가 조건을 분야 공백으로 단정하지 않는다.
- **남은 질문 — 연구자 해석:** 질문 유형·상대 관측·작업 조건에 따라 응답 정확도와 지연이 함께 달라질 때, 평균 helper reliability로 정한 규칙과 조건부 규칙이 어떤 실제 행동 차이를 만드는가? [질문/정책 분리 평가](https://arxiv.org/abs/2604.00265)와 [혼잡에 따른 내생적 지연](https://arxiv.org/abs/2402.12237)도 기존 계보다. Known expected-cost rule·조건부 calibration 이후 남는 예측이 아직 미확보다.
- **최소 비교·기각:** 같은 base skill·정보·시간에서 no/always ask, best fixed choice, expected-cost threshold, RCIP/UPS식 gating, 재관측·safe wait를 비교한다. 질문·대기·teleoperation·모니터링 시간을 각각 측정하고 participant/task holdout과 first/retry 분모를 고정한다. 요청한 사례만의 답변으로 미요청 상태의 helper 신뢰도를 추정하지 않는다. 지연/state freshness만의 효과면 기존 E2 계보로, skill 부족이면 competence 문제로 귀속한다.
