# 세계 모델, 안전과 복구 gap 신호

짝 문서(분야 정리): [05_safety.md](../synthesis/05_safety.md)

2026-12-05에 짝 문서의 열린 질문·한계·공백 절을 원문 그대로 옮겼다. 옮긴 서술은 규칙 이전의 연구자 해석(`CURATION-HYPOTHESIS`)이며 재개 승인이 아니다. 과거 후보 판정은 [종료·보류 결과](../../02_research/00_topics/RESULTS.md)를 따른다. `후속 연구 확인`과 `상태`는 `/goal-tree map`이나 `/blindspot`에서 이 신호를 다룰 때 채운다. 규칙은 [research/와 synthesis/의 역할](./README.md#research-vs-synthesis)에 있다.

| 신호 | 옮겨 온 곳 | 후속 연구 확인 | 상태 |
|---|---|---|---|
| [시각 실패 정보가 실제 복구 결정을 바꾸는가?](#시각-실패-정보가-실제-복구-결정을-바꾸는가) | 05_safety.md | — | 미확인 |
| [Recovery 평가와 action-conditioned 세계 모델의 출처 경계](#recovery-평가와-action-conditioned-세계-모델의-출처-경계) | 05_safety.md | — | 미확인 |
| [복구 행동뿐 아니라 복구 가능성을 보존하는 VLA 강화학습](#복구-행동뿐-아니라-복구-가능성을-보존하는-vla-강화학습) | 05_safety.md | — | 미확인 |
| [VLA의 시뮬레이션 RL 업데이트와 접촉·동역학 일반화](#vla의-시뮬레이션-rl-업데이트와-접촉동역학-일반화) | 05_safety.md | — | 미확인 |
| [World-model RL과 VLA policy RL의 평가 대상 — 2026-11-08](#world-model-rl과-vla-policy-rl의-평가-대상--2026-11-08) | 05_safety.md | — | 미확인 |
| [GAP-AUTH — 정책의 목표 추정 오류가 보호 대상 설정으로 전파되는가?](#gap-auth--정책의-목표-추정-오류가-보호-대상-설정으로-전파되는가) | 05_safety.md | — | 미확인 |
| [2026-10-23 외부 문헌으로 좁힌 범위](#2026-10-23-외부-문헌으로-좁힌-범위) | 05_safety.md | — | 미확인 |
| [GAP-WM — VLA 후보 수·분포가 바뀐 뒤에도 world-model 선택을 믿을 수 있는가?](#gap-wm--vla-후보-수분포가-바뀐-뒤에도-world-model-선택을-믿을-수-있는가) | 05_safety.md | — | 미확인 |
| [GAP-SYSID — 파라미터를 더 맞출 것인가, 모델의 상태·구조를 바꿀 것인가?](#gap-sysid--파라미터를-더-맞출-것인가-모델의-상태구조를-바꿀-것인가) | 05_safety.md | — | 미확인 |

## 05_safety.md 열린 질문에서 옮긴 서술

<a id="reliability-intervention-2026"></a>
### 시각 실패 정보가 실제 복구 결정을 바꾸는가?

**2026-11-17 / 탐색 가설.** [SAFE](https://proceedings.neurips.cc/paper_files/paper/2025/hash/392d0d05e2f514063e6ce6f8b370834c-Abstract-Conference.html)의 VLA 내부 특징, [SFF](https://arxiv.org/abs/2611.11688)의 배포 후 monitor 갱신은 일반 탐지·재보정의 선행이다. [B2FF §5](https://arxiv.org/html/2606.09258v1)는 회복 가능한 이탈과 기존 skill을 가정하고 [AHEAD §6.1](https://arxiv.org/html/2606.02486v1)는 운동 추정의 불확실성 전파를 한계로 둔다. 공식 게재와 2026 preprint, 초록 확인과 지정 절 확인을 구분한다.

새로 대조할 질문은 **시각 추정 오류와 행동 능력 부족을 구별하는 정보가 같은 비용의 재관측·재시도보다 유용한 복구 선택을 만드는가**다. Failure score·원인 설명·개입 성공 가능성은 서로 다르며 그 구분 자체는 기여가 아니다. 같은 상태의 정보 개입·기본 능력·단순 기준선 이후 남는 차이를 확인해야 한다. 근거·다음 비교와 기존 D1/FEEDBACK의 경계는 [주제 문서](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/visual_feedback/%EB%82%B4%EC%9A%A9/README.md#reliability-scout-2026)에 통합한다. 새 방법/공백은 아직 확정하지 않았다. 이전 후보 중 7개는 [폐기](../../02_research/00_topics/RESULTS.md)했고 아래 과거 문헌 질문을 자동 실행 계획으로 해석하지 않는다.

### Recovery 평가와 action-conditioned 세계 모델의 출처 경계

**2026-11-12 / 초록 기반 CURATION-HYPOTHESIS.** [Discounted Liveness OPE, RSS 2026](https://www.roboticsproceedings.org/rss22/p154.html)는 recovery 도중 끝나는 데이터의 truncation bias와 manipulation policy 평가를 다룬다. 관측된 실패가 정책 능력 부족인지 관측 기간·종료 규칙의 효과인지 구분할 직접 선행이다. RSS 초록의 두 simulation task 범위를 사용했으며 preprint의 추가 cloth demo를 같은 최종본의 실물 증거로 합치지 않았다. Offline 평가값의 개선은 native closed-loop 성공률의 검증이 아니다.

[Causal World Modeling for Robot Control, RSS 2026](https://www.roboticsproceedings.org/rss22/p016.html)의 공식 초록은 **CauVA**와 MoT·시간 이력 구조를 기술한다. 같은 제목의 arXiv `2601.21998`은 LingBot-VA 명칭·저자·구성 차이가 있어 동일 version 연결을 보류했다. 그 arXiv ID·code를 RSS entry에 전사하지 않았다. 앞으로 재현이나 직접 충돌 심사에서는 정확한 version·관측 이력·action conditioning을 먼저 고정한다. 이 두 등록과 [VLA의 WCM 비교](./vla_gaps.md#foundation-frontier-2026)는 model prediction·critic·offline 평가·정책 실행을 분리하기 위한 보강이며 기존 WM/HOLD 판정을 변경하지 않는다.

<a id="gap-recoverability-rl-2026"></a>
### 복구 행동뿐 아니라 복구 가능성을 보존하는 VLA 강화학습

**2026-11-09 / GAP-RECOVERABILITY-RL / 2순위 예비 탐색 / CURATION-HYPOTHESIS.** [Robotics 중심 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_RL_ADDITIONAL_GAPS_2026-11-09.md#robotics-reorientation), [근거 R12–R16·R21](../work/sources/vla_rl_additional_gaps_2026-11-09.json). C5의 reset 분포/학습 coverage, HINDSIGHT의 목표 재라벨링과 구별하며 기존 HOLD를 자동 해제하지 않는다.

**질문:** 물체를 작업 공간 밖으로 밀거나 더 깊이 끼우는 행동을 피하도록 단일 VLA를 RL 후학습하면, **원래 지시를 유지하면서** 실패 이후의 회복 여지를 보존하고 전체 자율 성공률을 높일 수 있는가? 실패 뒤 외부 planner를 호출하는 것이 아니라 정상 실행 단계의 행동 선택까지 바꾸는 방향이다. 실패 이후 성공한 다른 목표로 원 목표를 대체하지 않는다.

**이미 해결된 범위:** [ReCoVLA](https://arxiv.org/abs/2606.09630)는 실패 조건부 reward compilation과 residual recovery를, [OGPO](https://arxiv.org/abs/2610.12914)는 offline goal-conditioned post-training과 perturbation 복구를 다룬다. [Kintsugi-VLA](https://arxiv.org/abs/2609.31048)는 고정 expert의 simulator 분기 성공으로 recoverability와 recovery-data 선택을 이미 연구한다. [RESCUE](https://arxiv.org/abs/2610.13516)는 알람 정확도와 실제 개입 가치를 구분한다. 따라서 복구 데이터, reachability reward, 복구 시점/가능성 측정 자체를 최초 기여로 내세우지 않는다. 이 목록은 모두 이번 확인 범위에서 2026 arXiv이며 채택 논문으로 승격하지 않았다.

**좁은 가설:** 학습한 행동의 즉시 진행도와 이후 복구 비용이 충돌하는 자연 상황에서, 단일 VLA의 학습 목적/표현을 바꾸는 것이 성공 데이터 증강·단순 후퇴·표준 위험 민감 RL보다 유용한가? 이는 아직 선행 전체로 확인되지 않은 질문이다. Recovery RL·viability/safe RL와의 직접 차이는 다음 문헌 심사가 필요하다. 높은 로보틱스 관련성이 곧 새 방법의 근거는 아니다.

**비교 초안:** task reward-only RL, recovery data SFT, 단순 힘 제한/후퇴, 위험 또는 비용 penalty를 사용하는 표준 RL, residual recovery를 대조한다. 같은 seed의 원 정책 재실행도 포함한다. [Simple Retreat 분석](https://arxiv.org/abs/2610.06921)이 보여주는 것처럼 우연한 재시도 성공을 learned recovery 효과로 세지 않는다. 정상 episode 성공률·전체 completion time·human rescue 수·최대 힘/작업 공간 이탈을 함께 보고한다.

`Recoverable`은 **지정된 continuation 정책/행동 집합·시간·힘 예산으로 원 목표에 도달할 확률**이다. 고정 expert의 실패를 물리적 불가능으로 단정하지 않는다. Simulator 상태 복원뿐 아니라 물체 속도·접촉 내부 상태·controller/policy history도 맞춰야 한다. 이 확률은 평가 도구이며 정책이 privileged state를 입력받아도 된다는 뜻이 아니다. 회복 데이터/return-weighted imitation·고전 제어로 차이가 설명되면 새 RL 목적의 필요성을 철회한다. 현재는 작은 비실험 탐색만 가능하며 데이터·observer·성공 효과는 미확인이다.

<a id="gap-physics-2026"></a>
### VLA의 시뮬레이션 RL 업데이트와 접촉·동역학 일반화

**11/09 후속:** Robotics 중심 요청에 따라 행동 학습으로 좁힌 [접촉 적응 분기](./manipulation_gaps.md#gap-contact-rl-2026)를 먼저 검토한다. 아래 broad physics 진단은 예비 질문으로 보존한다.

- **2026-11-09 / GAP-PHYSICS / CURATION-HYPOTHESIS / 조건부 탐색.** [선정·제외 이력](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_RL_ADDITIONAL_GAPS_2026-11-09.md), [근거 S01·S07–S10](../work/sources/vla_rl_additional_gaps_2026-11-09.json). 단일 VLA의 학습 후 행동을 묻는다. Learned world-model의 candidate scoring(GAP-WM), reward audit(C4), online system identification(SYSID), stale/fresh visual feedback(FEEDBACK)과 같은 질문으로 취급하지 않는다.
- **직접 선행과 반대 증거:** [RL4VLA, NeurIPS 2025](https://proceedings.nips.cc/paper_files/paper/2025/hash/8c0fabe372177d2aded596be2d3b4544-Abstract-Conference.html)는 RL/SFT의 실행·시각·의미 일반화를 비교한다. [Grounding Sim-to-Real §4.3–4.4·B.3](https://arxiv.org/html/2603.22876v2)은 물리 왜곡 실험과 RL의 긍정적 실물 전이를 이미 제시한다. [SIMPLER, CoRL 2024/PMLR 2025](https://proceedings.mlr.press/v270/li25c.html)와 [PolaRiS, RSS 2026](https://roboticsproceedings.org/rss22/p062.html)는 simulation의 real-policy 평가 상관을 연구했다. 따라서 physics gap·sim-to-real 평가 자체는 새 공백이 아니며 RL이 전이를 해친다는 방향도 가정하지 않는다.
- **남은 질문 — 연구자 해석:** 같은 VLA action interface로 RL 업데이트를 진행할 때, 훈련 환경의 성공률 변화와 **실현 가능한 접촉/동역학 변화에 대한 민감도**는 언제 함께 개선되고 언제 분리되는가? Matched-data SFT 및 통상적인 domain randomization 이후에도 업데이트 단계×접촉 regime의 차이가 남는가? 확인한 선행 구간만으로 이 조건부 질문의 답은 결정할 수 없지만, 후속 전체 본문/코드 검토에서 직접 해결된 것으로 드러날 수 있다.
- **최소 비교 초안:** 원 reward/성공 판정·camera·action scaling·controller·control rate를 고정하고, 공통 초기 checkpoint에서 SFT 유지/동일 수집 데이터 추가 SFT/RL/RL+physics randomization을 비교한다. Visual-only, physics-only, 양쪽 변화, 원 환경의 조건을 나눈다. 처음에는 한 simulator에서 타당한 마찰·접촉 조건 범위를 개발 set으로 정하고 별도 범위/조합을 평가에 남긴다. 데이터 수·interaction·학습 계산의 차이를 기록한다. Task 자체가 불가능해진 조건은 별도 분류한다.
- **학습 진행의 비교:** Update budget을 맞춘 learning curve가 주 비교다. 원 환경 성공률을 맞춘 checkpoint 비교는 보조 분석으로 두며 별도 validation에서 선택하고 training cost를 공개한다. Test 성공을 보고 checkpoint를 고르거나 matched-success 선택만으로 RL의 인과 효과를 주장하지 않는다. 성공률 외 접촉 실패·미끄러짐·재시도 등은 simulator가 실제 제공하고 교정 가능한 경우에만 지표로 채택한다.
- **경쟁 설명:** 단순 시각 shift, controller 부정합, 행동 head 변경, 더 많은 online data, 더 어려워진 task가 민감도 차이를 만들 수 있다. 특히 직접 선행의 RL 비교에는 action head 변경 후 SFT 재학습이 포함되므로 이를 그대로 원 SFT와 무통제 비교하지 않는다. Physics 변화는 장래 관측 영상도 바꾸므로 visual/physics 조건 분할만으로 내부 표현의 원인을 식별했다고 주장하지 않는다.
- **기여·축소 조건:** 단순 DR·초기 중단·같은 데이터 SFT로 전부 설명되면 독립 방법 대신 평가 분석으로 축소한다. 반복되는 trade-off가 없으면 “RL의 simulator exploit” 가설을 포기한다. 현상이 있더라도 새로운 solver로 성능이 떨어졌다는 사실만으로 exploit나 실물 실패를 입증하지 못한다. 두 engine 간 비교에는 관측·controller·asset 동등성 교정이 필요하며 실제 sim-to-real 주장에는 실물 평가가 추가로 필요하다.
- **가치와 부담:** 접촉이 중요한 manipulation의 RL 후학습 신뢰성이라는 행동상의 중요성은 크다. 그러나 강한 선행 실증 연구가 있고 물리 타당성·여러 checkpoint 학습·실물 확인 부담이 높아 이번 두 후보 중 두 번째다. 현재 환경/adapter 확인이나 실험은 수행하지 않았다. 작은 진단 자체를 막지는 않되, 대규모 benchmark·새 강건 RL 방법의 개발은 현상 확인 후 결정한다.
- **다음 비실험 관측:** Grounding Sim-to-Real의 physics 및 RL 실험 교차 여부, RL4VLA의 execution shift 정의, 공개 trainer의 action-head/정규화/DR 범위를 본문과 코드로 대조한다. 이미 같은 update×physics 결과가 있으면 반복 연구로 명시하거나 질문을 수정한다. 현재는 외부 피드백·native 현상·방법 효과 모두 미확인이다.

### World-model RL과 VLA policy RL의 평가 대상 — 2026-11-08

**CURATION-HYPOTHESIS.** [RLVR-World](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b63a24a1832bd14fa945c71f535c0095-Abstract-Conference.html)는 decoded transition prediction 지표를 RL 보상으로 최적화한다. [RehearseVLA](https://openaccess.thecvf.com/content/CVPR2026/html/Xiao_RehearseVLA_Simulated_Post-Training_for_VLAs_with_Physically-Consistent_World_Model_CVPR_2026_paper.html)는 world model을 policy 후학습의 simulated environment로 활용한다. 두 논문에서 갱신하는 모델과 보상 대상은 다르다. 같은 planner/actor·상상 rollout·실제 평가 예산에서 예측 품질과 실제 행동 성공을 함께 측정해야 한다. RT-1 영상 예측 성능을 robot policy return으로 승격하지 않는다. [REG-R12](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/TOP_TIER_SUPPLEMENT_2026-11-08.md)의 신규 노트는 ABSTRACT_CHECKED·UNREAD이며 실행 효과는 미검증이다.

<a id="gap-authorization-2026"></a>
### GAP-AUTH — 정책의 목표 추정 오류가 보호 대상 설정으로 전파되는가?

- **2026-10-27 GAP-AUTH4:** [로컬 지각·baseline 심사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_CONTACT_AUTHORIZATION_BASELINE_REVIEW_2026-10-27.md), [source/비교/재개 gate](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/sources/vla_contact_authorization_baseline_review_2026-10-27.json). 공식 YOLOE 20파일·AEGIS 2파일 지정 구간과 checkpoint metadata로 공통 지각 후보를 좁혔다. 초기 지시 grounding+identity 고정+최신 geometry 이후 고유 이득 미확보로 **현재 방법 채택 NO-GO·진단 HOLD**. Packet PARTIAL·native/효과 미검증이며 실험적 반증이 아니다. `CURATION-HYPOTHESIS`와 기존 후보 보류 유지.
- **직접 선행:** [KNOWS §3–4](https://arxiv.org/html/2606.09749v1)는 attention 목표를 보호에서 제외하며 낮은 confidence에는 전부 보호한다. [AEGIS](https://arxiv.org/html/2512.11891v2)는 지시 기반 외부 VLM과 CBF를, [RoboGuard](https://arxiv.org/html/2503.07885v2)는 독립 의미 사양 생성을 다룬다. 모두 같은 방법이라고 묶지 않으며 KNOWS/AEGIS의 공식 conference/journal status는 미확인이다. 독립 guard·의미 제약 자체는 새 기여가 아니다.
- **남은 질문 — 연구자 해석:** 같은 geometry·tracking·controller·시점에서 **높은 신뢰도의 잘못된 목표**를 정책이 선택할 때, 내부 의도를 사용한 허용 판단도 같은 오선택을 하는가? 원 지시 기반 고정/독립 판단으로 바꾸면 정상 작업을 유지하면서 그 오류를 줄일 수 있는가? 물체 역할은 task contract에서 고정하며 위반을 물리적 손상과 동일시하지 않는다.
- **반례와 경계:** 보호해야 할 물체를 장애물 집합에서 제외하면, 설정된 제약의 만족이 그 물체의 비접촉을 보장하지 않는다. 이는 이론의 반증이나 실측이 아니다. 첫 pre-grasp gripper 접촉에 범위를 한정하고 모든 link·모든 phase로 확대하지 않는다.
- **최소 대조:** 내부 proxy/원 지시 관계라는 판단 출처 × 초기 identity 고정/query 재판단의 2×2. 특히 **R-init: 처음 지시로 목표를 정해 고정하되 geometry는 계속 갱신**하는 단순 대안을 포함한다. Confidence threshold·전부 보호/정지·oracle reference도 유지한다. 평가 truth는 guard와 분리하고 모든 예정 rollout의 위반·완료·방해·invalid·시간을 함께 센다. 자연 오류와 주입 오류를 분리한다.
- **측정 선행/자산 한계:** [SafeVLA-Bench v3](https://arxiv.org/html/2606.00773v3)는 이미 task별 적용 조건과 비대상 변화 등을 평가한다. Metric 추가만으로 기여를 주장하지 않는다. AUTH2의 두 과제는 목표와 다른 검은 그릇이 있지만 원 goal에 비접촉 조건이 없다. 따라서 새 wrong-instance contact는 native safety가 아닌 수정 진단이다. 평가용 target/geom ID와 guard의 visual track을 분리한다.
- **확인한 연결과 미완료:** 공식 π0.5-LIBERO JAX bundle/quantile norm을 로컬 비교 기준으로 특정했으며 저자 실행 weights와의 동일성은 미확인이다. 선택 config는 state 값을 policy conditioning에 쓰지 않는다. Attention은 camera-only/full-key 정규화를 구분하고 output transform 뒤 별도 export가 필요하다. Contact는 기존 physics forward 직후 기록하도록 명세했으며 step 뒤 정보를 새 state로 잘못 표기하지 않는다. 이들은 정적 확인/계약이지 구현·동일성 검사 결과가 아니다.
- **공정 비교의 잔여:** 단일 bbox/QP를 그대로 쓰면 geometry와 허용 판단 효과가 섞인다. 모든 arm의 공통 visual track·geometry·filter와 독립 evaluator가 필요하다. 평가용 truth ID는 guard에 주지 않으며 평균 attention proxy 실패만으로 validated head 계열을 반박하지 않는다. YOLOE/ByteTrack 자산과 기본 interface는 특정했지만 실제 scene 검출·ID 유지·camera/depth 정합·δ·solver/geometry calibration·native reset/equivalence는 미확정/미검증이다.
- **조건부 충분성/해석:** 초기 relation grounding이 맞고 track identity가 유지되며 task의 허용 instance가 고정이면 R-init의 오허용은 이미 0이다. 이는 조건부 논증이며 scene 검출·tracking 성능·무접촉의 실증이 아니다. 움직인 뒤 현재 on/between 관계를 만족하는 다른 물체로 다시 지칭하면 task를 바꾼 것이다. 지각 오류·초기 선택·갱신·identity 복구를 분리하지 않은 이득을 새로운 독립 guard 효과로 해석하지 않는다.
- **재개 gate:** [TODO](../../02_research/TODO.md)의 GAP-AUTH-R1은 자연 instance/RGB-D/time/action/contact packet과 validated readout, R-init/I-init/threshold/단순 재평가 이후의 예측이 새로 확보될 때만 심사한다. 현재 비실험 확장은 종료하며 같은 source 감사나 GPU 확보만으로 재개하지 않는다. 별도 [종료 평가 질문](./vla_gaps.md#gap-termination-2026)도 [TERM1 심사](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_TERMINATION_CONTRACT_REVIEW_2026-10-27.md)에서 현재 독립 후보 NO-GO·진단 HOLD로 정했으며 AUTH 재개와 구분한다.

| 질문 | 구별할 예측 | 최소 대조·중단 조건 | 근거/판정 |
|---|---|---|---|
| C4 reward의 downstream 효과 | 독립 outcome으로 측정한 policy ranking이 reward model/audit 선택 이후에도 유지되는가? | Versioned rollout·chronology·독립 evaluator·검수 비용이 없으면 정책 개선 주장 불가. 넓은 방법 NO-GO/진단 HOLD. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-21_c4_reward_audit/README.md) |
| C5 reset의 분모 | 성공·실패·retry·rescue 전체를 포함하면 coverage와 자율 학습 비용에 대한 결론이 달라지는가? | 성공 episode만 남은 자료로 reset 이득을 추정하지 않는다. Complete ledger 확보 전 HOLD. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-21_c5_reset_audit/README.md) |
| C6 선택 편향 | 동일 평가 예산에서 기존 sequential comparison보다 나은 독립 holdout 선택이 가능한가? | Trial-level data·정책 이력·독립 outcome 없이 best checkpoint 점수로 평가하지 않는다. 현재 독립 신규 방법 NO-GO. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-21_c6_checkpoint_audit/README.md) |
| World model·recovery | 동일 real rollout budget에서 fidelity/monitor score 개선이 실제 success·damage·intervention cost 개선을 예측하는가? | 모델 bias와 uncertainty calibration, human-video latent action의 contact/actuator 제약을 held-out 실제 실행에서 확인한다. Synthetic 성공은 대체 증거가 아니다. | 기존 track 비교의 연구자 질문; native 효과 미검증 |

### 2026-10-23 외부 문헌으로 좁힌 범위

[WorldEval](https://worldeval.github.io/)·[dWorldEval](https://dworldeval.github.io/)·[RoboWorld](https://arxiv.org/abs/2607.01060)은 world model 기반 policy 평가를, [DreamTrue](https://arxiv.org/abs/2610.12468)는 action fidelity를 직접 다룬다. [Decision-making-centric position](https://arxiv.org/abs/2606.15032)도 행동 중심 평가를 제안한다. 따라서 **video quality 대신 policy ranking을 보자**는 넓은 주장만으로 새 연구를 채택하지 않는다. Position과 project/abstract의 주장, 독립 실험 증거를 구분한다. 후속 [GAP-WM1](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/WORLD_MODEL_SELECTION_REVIEW_2026-10-23.md)에서 아래 직접 경쟁 5편의 지정 본문과 공개 interface를 대조했다.

dWorldEval은 [ICML 2026 공식 proceedings](https://proceedings.mlr.press/v306/li26hi.html)에서 **Scaling Robot Policy Evaluation via Discrete Diffusion World Model**로 확인했다. 최종 metadata와 preprint 제목/저자 목록을 구별한다. 이번 method 비교는 arXiv v1 지정 구간이며 최종 PDF 본문 전체 대조는 미실시다. 신규 registry 등록은 없고 C4/C6의 판단도 유지한다. [최초 검색 범위](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_GAP_SCOUT_2026-10-23.md)는 당시 snapshot이다.

<a id="gap-wm-2026"></a>
### GAP-WM — VLA 후보 수·분포가 바뀐 뒤에도 world-model 선택을 믿을 수 있는가?

- 갱신: 2026-10-23, GAP-WM1. `CURATION-HYPOTHESIS`; **일반 방법 NO-GO / 조건부 진단 REVISE·HOLD**. [13편 비교·공개 source·재개 조건](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/WORLD_MODEL_SELECTION_REVIEW_2026-10-23.md). 문헌 작업 완료와 native 효과를 구별한다.
- **직접 충돌:** [Cosmos Policy, ICLR 2026](https://iclr.cc/virtual/2026/poster/10006732)는 action/future/value 계획을, [VeriVLA §3](https://arxiv.org/html/2610.21985v1)는 adaptive sampling·latent verifier를 이미 다룬다. 고정 policy ranking은 dWorldEval/DreamTrue, 모델 오류 악용은 [planner overfitting](https://arxiv.org/abs/1812.01129)과 [Imperfect World Models](https://arxiv.org/html/2605.15960v2) 계보에 있다. 후보 평가·trigger·LCB 자체를 새 기여로 주장하지 않는다.
- **남은 질문 — 연구자 해석:** Frozen VLA·WM·scorer에서 calibration 이후 후보 수/분포를 바꿀 때 선택된 후보의 오류가 언제 커지는가? 평균 예측 오차와 다른 조건 예측이 새로운 task/proposal에도 통하는가? 유한 후보에서 역전이 필연적이거나 단조 증가한다고 전제하지 않는다. 이론의 transition TV를 pixel/latent error로 바꾸지 않는다.
- **최소 비교:** 같은 native state/controller와 실행 길이에서 nested 후보별 실제 outcome을 얻는다. 단일/무작위·작은 K·direct Q·mean/LCB·support 제한·짧은 예측 horizon을 비교한다. Policy 후보 수·WM/value 호출·denoising·wall time/control gap을 함께 센다. Calibration은 test 선택 전에 고정하고 task/proposal holdout을 둔다. Planner 계보와 frozen VLA의 interface 호환성이 확인되기 전 CEM/gradient를 즉시 구현하지 않는다.
- **증거 경계:** DreamTrue App C.2의 recorded-action 240개 조건부 비디오 평가는 모든 대안의 native outcome이 아니다. VeriVLA critical-state proxy도 추가 계산의 인과적 이득 oracle이 아니다. 후보 headroom·reward 오류·dynamics 오류·controller 불일치·latency를 분리한다. 단순 대안으로 설명되면 독립 method를 중단한다.
- **재개 조건:** 동일 상태의 후보–모델 점수–독립 실제 결과 packet과 단순 대안 이후 남는 예측이 필요하다. 공개 code 3개 revision을 정적으로 확인했으나 이 packet과 native 실행은 미확보다. Final dWorldEval 본문, robust MPC·선택 후 calibration 계보의 추가 감사도 방법 채택 전에 필요하다. GPU 확보나 같은 metadata 재검색만으로 재개하지 않는다. C4/C6·E2의 기존 판단은 유지한다.

<a id="gap-sysid-2026"></a>
### GAP-SYSID — 파라미터를 더 맞출 것인가, 모델의 상태·구조를 바꿀 것인가?

- 갱신: 2026-10-23. `CURATION-HYPOTHESIS`; system identification·sim-to-real·adaptive control 질문이다. Planning/control·RL·whole-body에서 교차 참조한다.
- **문제:** 마찰/질량 값이 틀린 경우와 actuator delay·접촉 이력 등 중요한 상태가 모델에서 빠진 경우는 다른 수정이 필요하다. 예측 잔차를 줄였다는 이유로 새 task에서의 control utility까지 확보됐다고 볼 수 없다.
- **직접 선행:** [SPI-Active, CoRL 2025](https://proceedings.mlr.press/v305/sobanbabu25a.html)은 parameter sampling과 Fisher-information 기반 명령 탐색을 이미 결합했다. [§7](https://arxiv.org/html/2505.14266v1)은 offline 동작, multi-behavior policy와 humanoid active exploration의 경계를 명시한다. [IROS 2025 online KF SysID](https://ieeexplore.ieee.org/document/11246753/)는 payload mass/COM을 online 보정한다. [ASTRA](https://pages.cs.wisc.edu/~gearless_joe/astra/)는 abstract state의 비-Markov성을 history로 다룬다(RA-L/IROS 2026은 저자 표기, 공식 status 재확인 필요). [RSS 2026 robust contact control](https://www.roboticsproceedings.org/rss22/p061.html)도 task-sensitive parameter uncertainty를 다룬다.
- **남은 질문 — 연구자 해석:** 제한된 calibration trajectory에서 residual이 비슷한 두 model family 중 어느 것이 새로운 command/contact에 충분한지 판별할 수 있는가? 추가 parameter 탐색을 중단하고 history/actuator 구조를 보강할 근거를 얻을 수 있는가? “task-aware ID”, “active ID”, “online adaptation” 자체는 차별점이 아니다.
- **최소 검증 설계:** parameter-only mismatch와 omitted-state/model-class mismatch를 구별 가능한 조건으로 만든다. 동일 interaction/force·시간 예산에서 passive ID, SPI류 active ID, KF/RLS, residual/history model, DR 및 oracle model을 비교한다. Calibration prediction error와 held-out control regret·constraint violation·probe cost를 별도로 측정한다. 동일 horizon/lag/input 정보의 baseline을 유지한다.
- **반증·기여 가능성:** 단순 delay 추정이나 history 하나로 결과가 설명되면 복잡한 model-selection method를 만들지 않는다. 잔차 기반 진단이 새로운 task에서 구조 오류를 가려내지 못하면 “언제 보정해야 하는가” 주장도 축소한다. 반대로 적은 interaction으로 불필요한 randomization/재학습을 줄이는 조건을 보여주면 식별/제어 사이의 재사용 가능한 지식이 된다.
- **GAP-W2에서 확인한 경계:** [ASTRA §III–IV·VI](https://arxiv.org/html/2604.15289v1)는 history와 task-relevant latent/reward prediction으로 non-Markov abstraction을 이미 보정하며 known state mapping·target trajectory를 요구한다. [SV-DRO §V-A3·VI](https://arxiv.org/html/2605.19029v1)는 parameter 정확도와 control 성공을 구별하면서 uncertainty class를 미리 알아야 하는 한계를 명시한다. 따라서 “잔차보다 task utility”, “누락 상태에 history를 더한다”는 일반 주장만으로 차별화할 수 없다.
- **현재 판단·재검토:** **REVISE / 진단 후보 HOLD**. [GAP-W2 직접 비교와 계약 초안](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/GAP_W2_COMPARATIVE_REVIEW_2026-10-23.md)에 본문 3편과 SPI-Active의 고정 source/config를 기록했다. 공개 경로는 Isaac Gym/CUDA·controller checkpoint를 요구하고 replay/sim2real release가 일부 미완료다. 같은 관측·probe 예산에서 두 model family를 구분할 구체적 물리 사례가 필요하다. 간단한 lag/history 보정으로 설명되면 독립 method를 중단한다. 작은 반례도 새 Docker 실험에 해당하며 이번에는 실행하지 않았다. Native VLA 현상·자산은 미확보이고 일반 model-validation/dual-control 계보의 신규성 감사도 남는다.
