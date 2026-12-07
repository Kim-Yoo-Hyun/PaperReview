# 세계 모델, 안전과 복구 gap 신호

짝 문서(분야 정리): [05_safety.md](../../synthesis/05_safety.md)

맨 위 신호 표가 이 문서의 기준이다. 형식과 채우는 시점은 [research/와 synthesis/의 역할](../README.md#research-vs-synthesis) 4번에 있다.

## 신호

| 신호 | 출처 | 후속 연구 확인 | 상태 |
|---|---|---|---|
| WM 후보 선택형 안전 필터에서, 한 정책의 자료로 학습한 critic은 위험 상태를 감지하지만(pooled AUROC 최대 0.864) 한 상태 안 후보 행동 청크의 순위는 우연 수준이다(within-decision AUROC 0.551–0.560). 시험한 학습 동역학·video 모델도 더 낫지 않다 | [외부] arXiv:2611.29553 초록(LIBERO·LIBERO-Plus, 저자 표기 CoRL 2026 워크숍) — [synthesis 2026-12-05 추가 조사](../../synthesis/05_safety.md#새로-확인한-흐름) | 2026-12-05 · S2 bulk `("safety filter" OR "control barrier" OR "safe reinforcement learning" OR "safety constraint" OR shield) AND ("vision-language-action" OR VLA)`(2026 이후, 42건) · 한 상태 안 순위를 개선한 후속 미발견. [외부] arXiv:2612.04466(CASC)은 후보 1개 추가 순위로 실패 15% 감소를 보고하나 주행 VLA다(초록) | 미해결 |
| 정확한 시뮬레이터 상태를 쓰는 lookahead 안전 필터(안전율 +11.5–25.7점)에 상태 오차를 넣으면 선택이 감지보다 먼저 무너진다: 중앙 위치 오차 3.18 mm가 LIBERO-Spatial 이득의 70%를 지우고, 중앙 오차가 작아도(화소 판독기 0.56 mm) 비슷한 중앙값의 Gaussian 오차보다 이득을 6.5점 더 잃는다(꼬리·조작 대상 물체 오차) | [외부] arXiv:2611.29553 초록 — [synthesis](../../synthesis/05_safety.md#새로-확인한-흐름) | 2026-12-05 · 위 검색 · 상태 추정 꼬리 오차와 필터 이득을 함께 잰 후속 미발견. LIBERO-10에서는 손실이 작고 구간이 겹친다고 저자가 보고(초록) | 미해결 |
| 테스트 시점 안전 필터 개입이 시연이 덮지 않는 상태로 로봇을 보내, 시연만으로 학습한 nominal VLA의 실물 Safe Success Rate가 0%다(VLA 2종, ID·OOD) | [외부] arXiv:2611.28289 초록 — [synthesis](../../synthesis/05_safety.md#새로-확인한-흐름) | 2026-12-05 · 위 검색 · [외부] 같은 논문은 같은 예산의 다양한 시연으로 최대 90%, arXiv:2611.01713은 CBF-QP 투영이 학습 궤적에서 멀어져 복귀 방향을 잃는다고 보고하고 우회 경로 항을 추가(SafeLIBERO), arXiv:2612.03665(NSC)는 noise-space CBF-QP로 학습 행동 근접성을 유지(모두 초록) | 보류(미등록 후속 arXiv:2611.28289·2612.03665 정독 필요) |
| 학습한 WM 안에서만 GRPO로 VLA를 사후학습하면 시각·동역학 예측 오차를 악용해 시뮬레이터·실물 전이가 나빠진다. 환경 rollout을 보정 비율로 섞으면 WM 단독보다 LIBERO 4종 평균 7.6점 높다(악용 크기 자체의 측정은 아님) | [외부] arXiv:2611.41252 초록; 화소 품질과 control utility의 차이는 [pr-1106](../../2026/NeurIPS/2026_NeurIPS_DRILL-Training-World-Models-to-Improve-Policies-Not-Predic/04_evaluation.md)(§3·§5.5, 시뮬레이션 한정 §6) | 2026-12-05 · S2 bulk `("world model" OR "world models") AND ("vision-language-action" OR VLA) AND ("reinforcement learning" OR "policy optimization" OR "post-training")`(65건) · [외부] arXiv:2611.41252(재생 보정 혼합), 2610.16517(MERL, 신뢰도 기반 상상 비율, LIBERO-PRO 79.7%), 2611.36926(GroundedDream, 잠재 critic 물리 정렬, 실물 +20.0pp) (모두 초록) | 보류(미등록 후속 arXiv:2611.41252 정독 필요) |
| Video WM이 예측한 보상이 높은 후보가 실행 품질이 나쁜 궤적일 수 있어, 상상 보상으로 감독 궤적을 고르면 과대평가가 그대로 들어온다. 실물 기록 영상 60개 후보 풀에서 감사 없이 고른 궤적의 clean completion은 58.33%(감사 시 70.00%)다 | [외부] arXiv:2611.04873 초록(LIBERO 4종·3 seed) — [synthesis](../../synthesis/05_safety.md#새로-확인한-흐름); [T3-D2](../goal_tree.md#t3-d2-배포-때도-쓸-수-있는-보상성공-판정) | 2026-12-05 · S2 bulk `("reward model" OR "success detector" OR "success detection" OR "progress estimation" OR "value model") AND (robot OR VLA OR manipulation) AND ("reinforcement learning" OR "real-world")`(95건) · 같은 논문의 감사기 외 후속 미발견. 온라인 RL에서의 영향은 미보고(초록은 offline 감독 선택) | 보류(미등록 후속 arXiv:2611.04873 정독 필요) |
| VLM zero-shot 진척 추정은 실패한 실행에서도 진척을 환각하고(성공 가정에 따른 확증 편향), 단순 prompting은 이진 성공 감지기로 붕괴해 부분 진척·실패를 구분하지 못한다. 크기는 초록에 없음 | [외부] arXiv:2611.03622 초록 — [synthesis](../../synthesis/05_safety.md#새로-확인한-흐름); [T3-D2](../goal_tree.md#t3-d2-배포-때도-쓸-수-있는-보상성공-판정) | 2026-12-05 · 위 보상 검색 · [외부] 같은 논문이 서술·rubric 분리 prompting으로 사후학습 보상 모델과 대등 이상이라고 보고(초록) | 보류(미등록 후속 arXiv:2611.03622 정독 필요) |
| 동결 image·video·world·policy model 표현은 접촉 시점은 대부분 잡지만 힘의 크기는 잡지 못하고, 로봇 사후학습도 이를 개선하지 않는다(동기화 영상·힘 조작 데이터셋 2종, 경량 readout). 수치는 초록에 없음 | [외부] arXiv:2611.34422 초록 — [synthesis](../../synthesis/05_safety.md#새로-확인한-흐름) | 2026-12-05 · 위 WM 검색 · 힘 크기를 시각 WM에 넣어 정책 결과를 비교한 후속 미발견 | 미해결 |
| 로봇 위에서 실시간으로 도는 소형 VLA(SmolVLA)는 서버 대형 VLA(π0.5)보다 자주 실패한다: 실패 예측 기반 전환이 SmolVLA 단독 대비 LIBERO 3종에서 +11–22pp이고, 서버 전용보다 2–4pp 낮다 | [외부] arXiv:2611.08987 초록(저자 표기 ICC 2027 투고) — [synthesis](../../synthesis/05_safety.md#새로-확인한-흐름) | 2026-12-05 · S2 bulk `("failure detection" OR "failure recovery" OR "runtime monitor" OR "failure prediction" OR "error recovery") AND ("vision-language-action" OR VLA OR "robot policy" OR "robot manipulation")`(107건) · 전환은 대형 모델에 기대며 소형 정책의 실패 자체를 줄이지 않는다. [외부] arXiv:2610.32941(Backtrack)은 동결 SmolVLA에 되감기 재시도를 붙여 MetaWorld 12 설정 모두 개선(초록) | 미해결 |
| Flow matching·diffusion ODE 정책에서 BayesDiff식 모멘트 전파의 인식 불확실성 총분산은 Euler step 수 T에 대해 O(1/T)로 줄어, step을 늘릴수록 불확실성을 과소추정한다(증명) | [외부] arXiv:2611.26855 초록(조작 벤치마크 3종) — [synthesis](../../synthesis/05_safety.md#새로-확인한-흐름) | 2026-12-05 · 위 실패 감지 검색 · [외부] 같은 논문이 상태–가중치 교차공분산 전파(CoMP)로 교정하고 실패 감지·시연 선택에서 여러 추정기와 대등 이상(초록) | 보류(미등록 후속 arXiv:2611.26855 정독 필요) |
| 미래 시각 이정표를 골라 예정 경로로 되돌리는 복구는 의미를 잘못 이해했거나 되돌릴 수 없는 상태에 도달한 실패를 다루지 못한다. 평가도 실패 주입 시점에 맞춘 복구라 독립 감지 성능을 포함하지 않는다 | [pr-1238](../../2026/CoRL/2026_CoRL_Back-to-the-Familiar-Future-Failure-Recovery-for-VLA-Polic/04_evaluation.md)(원문 6·9쪽) | 2026-12-05 · 위 실패 감지 검색 · [외부] arXiv:2610.32941(Backtrack)은 감지 head와 되감기 재시도를 함께 평가하지만 최근 경로를 되돌려 이전 자세에서 다시 시도하는 방식이라 비가역 상태는 대상 밖이고 [추론], arXiv:2611.15651(Embodied-Corrector)은 실패 원인 판정·복구 계획으로 동결 VLA 복합 과제 +6.1pp(모두 초록). 비가역 상태를 다룬 후속 미발견 | 미해결 |

## 옮긴 절 목록

2026-12-05에 짝 문서의 열린 질문·한계·공백 절을 원문 그대로 옮겼다. 연구자 해석(`CURATION-HYPOTHESIS`)이며 재개 승인이 아니다. 그 안의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#moved-verdicts-2026-12-05)로 다시 옮기고 절 머리에 링크를 남겼다. 서술 안의 TODO·주제 index·후보 번호 참조는 고정 커밋 `1c58a04`의 [TODO](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/TODO.md)와 [연구 주제 목록](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/work/research_topics/README.md) 기준이다.

| 절 | 옮겨 온 곳 |
|---|---|
| [시각 실패 정보가 실제 복구 결정을 바꾸는가?](#시각-실패-정보가-실제-복구-결정을-바꾸는가) | 05_safety.md |
| [Recovery 평가와 action-conditioned 세계 모델의 출처 경계](#recovery-평가와-action-conditioned-세계-모델의-출처-경계) | 05_safety.md |
| [복구 행동뿐 아니라 복구 가능성을 보존하는 VLA 강화학습](#복구-행동뿐-아니라-복구-가능성을-보존하는-vla-강화학습) | 05_safety.md |
| [VLA의 시뮬레이션 RL 업데이트와 접촉·동역학 일반화](#vla의-시뮬레이션-rl-업데이트와-접촉동역학-일반화) | 05_safety.md |
| [World-model RL과 VLA policy RL의 평가 대상 — 2026-11-08](#world-model-rl과-vla-policy-rl의-평가-대상--2026-11-08) | 05_safety.md |
| [GAP-AUTH — 정책의 목표 추정 오류가 보호 대상 설정으로 전파되는가?](#gap-auth--정책의-목표-추정-오류가-보호-대상-설정으로-전파되는가) | 05_safety.md |
| [2026-10-23 외부 문헌으로 좁힌 범위](#2026-10-23-외부-문헌으로-좁힌-범위) | 05_safety.md |
| [GAP-WM — VLA 후보 수·분포가 바뀐 뒤에도 world-model 선택을 믿을 수 있는가?](#gap-wm--vla-후보-수분포가-바뀐-뒤에도-world-model-선택을-믿을-수-있는가) | 05_safety.md |
| [GAP-SYSID — 파라미터를 더 맞출 것인가, 모델의 상태·구조를 바꿀 것인가?](#gap-sysid--파라미터를-더-맞출-것인가-모델의-상태구조를-바꿀-것인가) | 05_safety.md |

## 05_safety.md 열린 질문에서 옮긴 서술

<a id="reliability-intervention-2026"></a>
### 시각 실패 정보가 실제 복구 결정을 바꾸는가?

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#safety--시각-실패-정보가-실제-복구-결정을-바꾸는가)로 옮겼다.

**2026-11-17 / 탐색 가설.** [SAFE](https://proceedings.neurips.cc/paper_files/paper/2025/hash/392d0d05e2f514063e6ce6f8b370834c-Abstract-Conference.html)의 VLA 내부 특징, [SFF](https://arxiv.org/abs/2611.11688)의 배포 후 monitor 갱신은 일반 탐지·재보정의 선행이다. [B2FF §5](https://arxiv.org/html/2606.09258v1)는 회복 가능한 이탈과 기존 skill을 가정하고 [AHEAD §6.1](https://arxiv.org/html/2606.02486v1)는 운동 추정의 불확실성 전파를 한계로 둔다. 공식 게재와 2026 preprint, 초록 확인과 지정 절 확인을 구분한다.

새로 대조할 질문은 **시각 추정 오류와 행동 능력 부족을 구별하는 정보가 같은 비용의 재관측·재시도보다 유용한 복구 선택을 만드는가**다. Failure score·원인 설명·개입 성공 가능성은 서로 다르며 그 구분 자체는 기여가 아니다. 같은 상태의 정보 개입·기본 능력·단순 기준선 이후 남는 차이를 확인해야 한다. 근거·다음 비교와 기존 D1/FEEDBACK의 경계는 [주제 문서](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/visual_feedback/%EB%82%B4%EC%9A%A9/README.md#reliability-scout-2026)에 통합한다. 새 방법/공백은 아직 확정하지 않았다.

### Recovery 평가와 action-conditioned 세계 모델의 출처 경계

**2026-11-12 / 초록 기반 CURATION-HYPOTHESIS.** [Discounted Liveness OPE, RSS 2026](https://www.roboticsproceedings.org/rss22/p154.html)는 recovery 도중 끝나는 데이터의 truncation bias와 manipulation policy 평가를 다룬다. 관측된 실패가 정책 능력 부족인지 관측 기간·종료 규칙의 효과인지 구분할 직접 선행이다. RSS 초록의 두 simulation task 범위를 사용했으며 preprint의 추가 cloth demo를 같은 최종본의 실물 증거로 합치지 않았다. Offline 평가값의 개선은 native closed-loop 성공률의 검증이 아니다.

[Causal World Modeling for Robot Control, RSS 2026](https://www.roboticsproceedings.org/rss22/p016.html)의 공식 초록은 **CauVA**와 MoT·시간 이력 구조를 기술한다. 같은 제목의 arXiv `2601.21998`은 LingBot-VA 명칭·저자·구성 차이가 있어 동일 version 연결을 보류했다. 그 arXiv ID·code를 RSS entry에 전사하지 않았다. 앞으로 재현이나 직접 충돌 심사에서는 정확한 version·관측 이력·action conditioning을 먼저 고정한다. 이 두 등록과 [VLA의 WCM 비교](./04_vla_gaps.md#foundation-frontier-2026)는 model prediction·critic·offline 평가·정책 실행을 분리하기 위한 보강이며 기존 WM/HOLD 판정을 변경하지 않는다.

<a id="gap-recoverability-rl-2026"></a>
### 복구 행동뿐 아니라 복구 가능성을 보존하는 VLA 강화학습

**2026-11-09 / GAP-RECOVERABILITY-RL / 2순위 예비 탐색 / CURATION-HYPOTHESIS.** [Robotics 중심 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_RL_ADDITIONAL_GAPS_2026-11-09.md#robotics-reorientation), [근거 R12–R16·R21](../../work/sources/vla_rl_additional_gaps_2026-11-09.json). C5의 reset 분포/학습 coverage, HINDSIGHT의 목표 재라벨링과 구별하며 기존 HOLD를 자동 해제하지 않는다.

**질문:** 물체를 작업 공간 밖으로 밀거나 더 깊이 끼우는 행동을 피하도록 단일 VLA를 RL 후학습하면, **원래 지시를 유지하면서** 실패 이후의 회복 여지를 보존하고 전체 자율 성공률을 높일 수 있는가? 실패 뒤 외부 planner를 호출하는 것이 아니라 정상 실행 단계의 행동 선택까지 바꾸는 방향이다. 실패 이후 성공한 다른 목표로 원 목표를 대체하지 않는다.

**이미 해결된 범위:** [ReCoVLA](https://arxiv.org/abs/2606.09630)는 실패 조건부 reward compilation과 residual recovery를, [OGPO](https://arxiv.org/abs/2610.12914)는 offline goal-conditioned post-training과 perturbation 복구를 다룬다. [Kintsugi-VLA](https://arxiv.org/abs/2609.31048)는 고정 expert의 simulator 분기 성공으로 recoverability와 recovery-data 선택을 이미 연구한다. [RESCUE](https://arxiv.org/abs/2610.13516)는 알람 정확도와 실제 개입 가치를 구분한다. 따라서 복구 데이터, reachability reward, 복구 시점/가능성 측정 자체를 최초 기여로 내세우지 않는다. 이 목록은 모두 이번 확인 범위에서 2026 arXiv이며 채택 논문으로 승격하지 않았다.

**좁은 가설:** 학습한 행동의 즉시 진행도와 이후 복구 비용이 충돌하는 자연 상황에서, 단일 VLA의 학습 목적/표현을 바꾸는 것이 성공 데이터 증강·단순 후퇴·표준 위험 민감 RL보다 유용한가? 이는 아직 선행 전체로 확인되지 않은 질문이다. Recovery RL·viability/safe RL와의 직접 차이는 다음 문헌 심사가 필요하다. 높은 로보틱스 관련성이 곧 새 방법의 근거는 아니다.

**비교 초안:** task reward-only RL, recovery data SFT, 단순 힘 제한/후퇴, 위험 또는 비용 penalty를 사용하는 표준 RL, residual recovery를 대조한다. 같은 seed의 원 정책 재실행도 포함한다. [Simple Retreat 분석](https://arxiv.org/abs/2610.06921)이 보여주는 것처럼 우연한 재시도 성공을 learned recovery 효과로 세지 않는다. 정상 episode 성공률·전체 completion time·human rescue 수·최대 힘/작업 공간 이탈을 함께 보고한다.

`Recoverable`은 **지정된 continuation 정책/행동 집합·시간·힘 예산으로 원 목표에 도달할 확률**이다. 고정 expert의 실패를 물리적 불가능으로 단정하지 않는다. Simulator 상태 복원뿐 아니라 물체 속도·접촉 내부 상태·controller/policy history도 맞춰야 한다. 이 확률은 평가 도구이며 정책이 privileged state를 입력받아도 된다는 뜻이 아니다. 회복 데이터/return-weighted imitation·고전 제어로 차이가 설명되면 새 RL 목적의 필요성을 철회한다. 현재는 작은 비실험 탐색만 가능하며 데이터·observer·성공 효과는 미확인이다.

<a id="gap-physics-2026"></a>
### VLA의 시뮬레이션 RL 업데이트와 접촉·동역학 일반화

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#safety--vla의-시뮬레이션-rl-업데이트와-접촉동역학-일반화)로 옮겼다.

- **2026-11-09 / GAP-PHYSICS / CURATION-HYPOTHESIS / 조건부 탐색.** [선정·제외 이력](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_RL_ADDITIONAL_GAPS_2026-11-09.md), [근거 S01·S07–S10](../../work/sources/vla_rl_additional_gaps_2026-11-09.json). 단일 VLA의 학습 후 행동을 묻는다. Learned world-model의 candidate scoring(GAP-WM), reward audit(C4), online system identification(SYSID), stale/fresh visual feedback(FEEDBACK)과 같은 질문으로 취급하지 않는다.
- **직접 선행과 반대 증거:** [RL4VLA, NeurIPS 2025](https://proceedings.nips.cc/paper_files/paper/2025/hash/8c0fabe372177d2aded596be2d3b4544-Abstract-Conference.html)는 RL/SFT의 실행·시각·의미 일반화를 비교한다. [Grounding Sim-to-Real §4.3–4.4·B.3](https://arxiv.org/html/2603.22876v2)은 물리 왜곡 실험과 RL의 긍정적 실물 전이를 이미 제시한다. [SIMPLER, CoRL 2024/PMLR 2025](https://proceedings.mlr.press/v270/li25c.html)와 [PolaRiS, RSS 2026](https://roboticsproceedings.org/rss22/p062.html)는 simulation의 real-policy 평가 상관을 연구했다. 따라서 physics gap·sim-to-real 평가 자체는 새 공백이 아니며 RL이 전이를 해친다는 방향도 가정하지 않는다.
- **남은 질문 — 연구자 해석:** 같은 VLA action interface로 RL 업데이트를 진행할 때, 훈련 환경의 성공률 변화와 **실현 가능한 접촉/동역학 변화에 대한 민감도**는 언제 함께 개선되고 언제 분리되는가? Matched-data SFT 및 통상적인 domain randomization 이후에도 업데이트 단계×접촉 regime의 차이가 남는가? 확인한 선행 구간만으로 이 조건부 질문의 답은 결정할 수 없지만, 후속 전체 본문/코드 검토에서 직접 해결된 것으로 드러날 수 있다.
- **최소 비교 초안:** 원 reward/성공 판정·camera·action scaling·controller·control rate를 고정하고, 공통 초기 checkpoint에서 SFT 유지/동일 수집 데이터 추가 SFT/RL/RL+physics randomization을 비교한다. Visual-only, physics-only, 양쪽 변화, 원 환경의 조건을 나눈다. 처음에는 한 simulator에서 타당한 마찰·접촉 조건 범위를 개발 set으로 정하고 별도 범위/조합을 평가에 남긴다. 데이터 수·interaction·학습 계산의 차이를 기록한다. Task 자체가 불가능해진 조건은 별도 분류한다.
- **학습 진행의 비교:** Update budget을 맞춘 learning curve가 주 비교다. 원 환경 성공률을 맞춘 checkpoint 비교는 보조 분석으로 두며 별도 validation에서 선택하고 training cost를 공개한다. Test 성공을 보고 checkpoint를 고르거나 matched-success 선택만으로 RL의 인과 효과를 주장하지 않는다. 성공률 외 접촉 실패·미끄러짐·재시도 등은 simulator가 실제 제공하고 교정 가능한 경우에만 지표로 채택한다.
- **경쟁 설명:** 단순 시각 shift, controller 부정합, 행동 head 변경, 더 많은 online data, 더 어려워진 task가 민감도 차이를 만들 수 있다. 특히 직접 선행의 RL 비교에는 action head 변경 후 SFT 재학습이 포함되므로 이를 그대로 원 SFT와 무통제 비교하지 않는다. Physics 변화는 장래 관측 영상도 바꾸므로 visual/physics 조건 분할만으로 내부 표현의 원인을 식별했다고 주장하지 않는다.
- **기여·축소 조건:** 단순 DR·초기 중단·같은 데이터 SFT로 전부 설명되면 독립 방법 대신 평가 분석으로 축소한다. 반복되는 trade-off가 없으면 “RL의 simulator exploit” 가설을 포기한다. 현상이 있더라도 새로운 solver로 성능이 떨어졌다는 사실만으로 exploit나 실물 실패를 입증하지 못한다. 두 engine 간 비교에는 관측·controller·asset 동등성 교정이 필요하며 실제 sim-to-real 주장에는 실물 평가가 추가로 필요하다.
- **다음 비실험 관측:** Grounding Sim-to-Real의 physics 및 RL 실험 교차 여부, RL4VLA의 execution shift 정의, 공개 trainer의 action-head/정규화/DR 범위를 본문과 코드로 대조한다. 이미 같은 update×physics 결과가 있으면 반복 연구로 명시하거나 질문을 수정한다. 현재는 외부 피드백·native 현상·방법 효과 모두 미확인이다.

### World-model RL과 VLA policy RL의 평가 대상 — 2026-11-08

**CURATION-HYPOTHESIS.** [RLVR-World](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b63a24a1832bd14fa945c71f535c0095-Abstract-Conference.html)는 decoded transition prediction 지표를 RL 보상으로 최적화한다. [RehearseVLA](https://openaccess.thecvf.com/content/CVPR2026/html/Xiao_RehearseVLA_Simulated_Post-Training_for_VLAs_with_Physically-Consistent_World_Model_CVPR_2026_paper.html)는 world model을 policy 후학습의 simulated environment로 활용한다. 두 논문에서 갱신하는 모델과 보상 대상은 다르다. 같은 planner/actor·상상 rollout·실제 평가 예산에서 예측 품질과 실제 행동 성공을 함께 측정해야 한다. RT-1 영상 예측 성능을 robot policy return으로 승격하지 않는다. [REG-R12](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/TOP_TIER_SUPPLEMENT_2026-11-08.md)의 신규 노트는 ABSTRACT_CHECKED·UNREAD이며 실행 효과는 미검증이다.

<a id="gap-authorization-2026"></a>
### GAP-AUTH — 정책의 목표 추정 오류가 보호 대상 설정으로 전파되는가?

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#safety--gap-auth--정책의-목표-추정-오류가-보호-대상-설정으로-전파되는가)로 옮겼다.

- **직접 선행:** [KNOWS §3–4](https://arxiv.org/html/2606.09749v1)는 attention 목표를 보호에서 제외하며 낮은 confidence에는 전부 보호한다. [AEGIS](https://arxiv.org/html/2512.11891v2)는 지시 기반 외부 VLM과 CBF를, [RoboGuard](https://arxiv.org/html/2503.07885v2)는 독립 의미 사양 생성을 다룬다. 모두 같은 방법이라고 묶지 않으며 KNOWS/AEGIS의 공식 conference/journal status는 미확인이다. 독립 guard·의미 제약 자체는 새 기여가 아니다.
- **남은 질문 — 연구자 해석:** 같은 geometry·tracking·controller·시점에서 **높은 신뢰도의 잘못된 목표**를 정책이 선택할 때, 내부 의도를 사용한 허용 판단도 같은 오선택을 하는가? 원 지시 기반 고정/독립 판단으로 바꾸면 정상 작업을 유지하면서 그 오류를 줄일 수 있는가? 물체 역할은 task contract에서 고정하며 위반을 물리적 손상과 동일시하지 않는다.
- **반례와 경계:** 보호해야 할 물체를 장애물 집합에서 제외하면, 설정된 제약의 만족이 그 물체의 비접촉을 보장하지 않는다. 이는 이론의 반증이나 실측이 아니다. 첫 pre-grasp gripper 접촉에 범위를 한정하고 모든 link·모든 phase로 확대하지 않는다.
- **최소 대조:** 내부 proxy/원 지시 관계라는 판단 출처 × 초기 identity 고정/query 재판단의 2×2. 특히 **R-init: 처음 지시로 목표를 정해 고정하되 geometry는 계속 갱신**하는 단순 대안을 포함한다. Confidence threshold·전부 보호/정지·oracle reference도 유지한다. 평가 truth는 guard와 분리하고 모든 예정 rollout의 위반·완료·방해·invalid·시간을 함께 센다. 자연 오류와 주입 오류를 분리한다.
- **측정 선행/자산 한계:** [SafeVLA-Bench v3](https://arxiv.org/html/2606.00773v3)는 이미 task별 적용 조건과 비대상 변화 등을 평가한다. Metric 추가만으로 기여를 주장하지 않는다. AUTH2의 두 과제는 목표와 다른 검은 그릇이 있지만 원 goal에 비접촉 조건이 없다. 따라서 새 wrong-instance contact는 native safety가 아닌 수정 진단이다. 평가용 target/geom ID와 guard의 visual track을 분리한다.
- **공정 비교의 잔여:** 단일 bbox/QP를 그대로 쓰면 geometry와 허용 판단 효과가 섞인다. 모든 arm의 공통 visual track·geometry·filter와 독립 evaluator가 필요하다. 평가용 truth ID는 guard에 주지 않으며 평균 attention proxy 실패만으로 validated head 계열을 반박하지 않는다.
- **조건부 충분성/해석:** 초기 relation grounding이 맞고 track identity가 유지되며 task의 허용 instance가 고정이면 R-init의 오허용은 이미 0이다. 이는 조건부 논증이며 scene 검출·tracking 성능·무접촉의 실증이 아니다. 움직인 뒤 현재 on/between 관계를 만족하는 다른 물체로 다시 지칭하면 task를 바꾼 것이다. 지각 오류·초기 선택·갱신·identity 복구를 분리하지 않은 이득을 새로운 독립 guard 효과로 해석하지 않는다.

| 질문 | 구별할 예측 | 최소 대조·중단 조건 | 근거/판정 |
|---|---|---|---|
| C4 reward의 downstream 효과 | 독립 outcome으로 측정한 policy ranking이 reward model/audit 선택 이후에도 유지되는가? | Versioned rollout·chronology·독립 evaluator·검수 비용이 없으면 정책 개선 주장 불가. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-21_c4_reward_audit/README.md) |
| C5 reset의 분모 | 성공·실패·retry·rescue 전체를 포함하면 coverage와 자율 학습 비용에 대한 결론이 달라지는가? | 성공 episode만 남은 자료로 reset 이득을 추정하지 않는다. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-21_c5_reset_audit/README.md) |
| C6 선택 편향 | 동일 평가 예산에서 기존 sequential comparison보다 나은 독립 holdout 선택이 가능한가? | Trial-level data·정책 이력·독립 outcome 없이 best checkpoint 점수로 평가하지 않는다. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-21_c6_checkpoint_audit/README.md) |
| World model·recovery | 동일 real rollout budget에서 fidelity/monitor score 개선이 실제 success·damage·intervention cost 개선을 예측하는가? | 모델 bias와 uncertainty calibration, human-video latent action의 contact/actuator 제약을 held-out 실제 실행에서 확인한다. Synthetic 성공은 대체 증거가 아니다. | 기존 track 비교의 연구자 질문; native 효과 미검증 |

### 2026-10-23 외부 문헌으로 좁힌 범위

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#safety--2026-10-23-외부-문헌으로-좁힌-범위)로 옮겼다.

[WorldEval](https://worldeval.github.io/)·[dWorldEval](https://dworldeval.github.io/)·[RoboWorld](https://arxiv.org/abs/2607.01060)은 world model 기반 policy 평가를, [DreamTrue](https://arxiv.org/abs/2610.12468)는 action fidelity를 직접 다룬다. [Decision-making-centric position](https://arxiv.org/abs/2606.15032)도 행동 중심 평가를 제안한다. 따라서 **video quality 대신 policy ranking을 보자**는 넓은 주장만으로 새 연구를 채택하지 않는다. Position과 project/abstract의 주장, 독립 실험 증거를 구분한다. 후속 [GAP-WM1](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/WORLD_MODEL_SELECTION_REVIEW_2026-10-23.md)에서 아래 직접 경쟁 5편의 지정 본문과 공개 interface를 대조했다.

dWorldEval은 [ICML 2026 공식 proceedings](https://proceedings.mlr.press/v306/li26hi.html)에서 **Scaling Robot Policy Evaluation via Discrete Diffusion World Model**로 확인했다. 최종 metadata와 preprint 제목/저자 목록을 구별한다. 이번 method 비교는 arXiv v1 지정 구간이며 최종 PDF 본문 전체 대조는 미실시다. [최초 검색 범위](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_GAP_SCOUT_2026-10-23.md)는 당시 snapshot이다.

<a id="gap-wm-2026"></a>
### GAP-WM — VLA 후보 수·분포가 바뀐 뒤에도 world-model 선택을 믿을 수 있는가?

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#safety--gap-wm--vla-후보-수분포가-바뀐-뒤에도-world-model-선택을-믿을-수-있는가)로 옮겼다.

- 갱신: 2026-10-23, GAP-WM1. [13편 비교·공개 source·재개 조건](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/WORLD_MODEL_SELECTION_REVIEW_2026-10-23.md). 문헌 작업 완료와 native 효과를 구별한다.
- **직접 충돌:** [Cosmos Policy, ICLR 2026](https://iclr.cc/virtual/2026/poster/10006732)는 action/future/value 계획을, [VeriVLA §3](https://arxiv.org/html/2610.21985v1)는 adaptive sampling·latent verifier를 이미 다룬다. 고정 policy ranking은 dWorldEval/DreamTrue, 모델 오류 악용은 [planner overfitting](https://arxiv.org/abs/1812.01129)과 [Imperfect World Models](https://arxiv.org/html/2605.15960v2) 계보에 있다. 후보 평가·trigger·LCB 자체를 새 기여로 주장하지 않는다.
- **남은 질문 — 연구자 해석:** Frozen VLA·WM·scorer에서 calibration 이후 후보 수/분포를 바꿀 때 선택된 후보의 오류가 언제 커지는가? 평균 예측 오차와 다른 조건 예측이 새로운 task/proposal에도 통하는가? 유한 후보에서 역전이 필연적이거나 단조 증가한다고 전제하지 않는다. 이론의 transition TV를 pixel/latent error로 바꾸지 않는다.
- **최소 비교:** 같은 native state/controller와 실행 길이에서 nested 후보별 실제 outcome을 얻는다. 단일/무작위·작은 K·direct Q·mean/LCB·support 제한·짧은 예측 horizon을 비교한다. Policy 후보 수·WM/value 호출·denoising·wall time/control gap을 함께 센다. Calibration은 test 선택 전에 고정하고 task/proposal holdout을 둔다.
- **증거 경계:** DreamTrue App C.2의 recorded-action 240개 조건부 비디오 평가는 모든 대안의 native outcome이 아니다. VeriVLA critical-state proxy도 추가 계산의 인과적 이득 oracle이 아니다. 후보 headroom·reward 오류·dynamics 오류·controller 불일치·latency를 분리한다. 단순 대안으로 설명되면 독립 method를 중단한다.

<a id="gap-sysid-2026"></a>
### GAP-SYSID — 파라미터를 더 맞출 것인가, 모델의 상태·구조를 바꿀 것인가?

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#safety--gap-sysid--파라미터를-더-맞출-것인가-모델의-상태구조를-바꿀-것인가)로 옮겼다.

- 갱신: 2026-10-23. `CURATION-HYPOTHESIS`; system identification·sim-to-real·adaptive control 질문이다. Planning/control·RL·whole-body에서 교차 참조한다.
- **문제:** 마찰/질량 값이 틀린 경우와 actuator delay·접촉 이력 등 중요한 상태가 모델에서 빠진 경우는 다른 수정이 필요하다. 예측 잔차를 줄였다는 이유로 새 task에서의 control utility까지 확보됐다고 볼 수 없다.
- **직접 선행:** [SPI-Active, CoRL 2025](https://proceedings.mlr.press/v305/sobanbabu25a.html)은 parameter sampling과 Fisher-information 기반 명령 탐색을 이미 결합했다. [§7](https://arxiv.org/html/2505.14266v1)은 offline 동작, multi-behavior policy와 humanoid active exploration의 경계를 명시한다. [IROS 2025 online KF SysID](https://ieeexplore.ieee.org/document/11246753/)는 payload mass/COM을 online 보정한다. [ASTRA](https://pages.cs.wisc.edu/~gearless_joe/astra/)는 abstract state의 비-Markov성을 history로 다룬다(RA-L/IROS 2026은 저자 표기, 공식 status 재확인 필요). [RSS 2026 robust contact control](https://www.roboticsproceedings.org/rss22/p061.html)도 task-sensitive parameter uncertainty를 다룬다.
- **남은 질문 — 연구자 해석:** 제한된 calibration trajectory에서 residual이 비슷한 두 model family 중 어느 것이 새로운 command/contact에 충분한지 판별할 수 있는가? 추가 parameter 탐색을 중단하고 history/actuator 구조를 보강할 근거를 얻을 수 있는가? “task-aware ID”, “active ID”, “online adaptation” 자체는 차별점이 아니다.
- **최소 검증 설계:** parameter-only mismatch와 omitted-state/model-class mismatch를 구별 가능한 조건으로 만든다. 동일 interaction/force·시간 예산에서 passive ID, SPI류 active ID, KF/RLS, residual/history model, DR 및 oracle model을 비교한다. Calibration prediction error와 held-out control regret·constraint violation·probe cost를 별도로 측정한다. 동일 horizon/lag/input 정보의 baseline을 유지한다.
- **반증·기여 가능성:** 단순 delay 추정이나 history 하나로 결과가 설명되면 복잡한 model-selection method를 만들지 않는다. 잔차 기반 진단이 새로운 task에서 구조 오류를 가려내지 못하면 “언제 보정해야 하는가” 주장도 축소한다. 반대로 적은 interaction으로 불필요한 randomization/재학습을 줄이는 조건을 보여주면 식별/제어 사이의 재사용 가능한 지식이 된다.
- **GAP-W2에서 확인한 경계:** [ASTRA §III–IV·VI](https://arxiv.org/html/2604.15289v1)는 history와 task-relevant latent/reward prediction으로 non-Markov abstraction을 이미 보정하며 known state mapping·target trajectory를 요구한다. [SV-DRO §V-A3·VI](https://arxiv.org/html/2605.19029v1)는 parameter 정확도와 control 성공을 구별하면서 uncertainty class를 미리 알아야 하는 한계를 명시한다. 따라서 “잔차보다 task utility”, “누락 상태에 history를 더한다”는 일반 주장만으로 차별화할 수 없다.
