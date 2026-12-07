# 조작과 접촉 gap 신호

짝 문서(분야 정리): [03_manipulation.md](../../synthesis/03_manipulation.md)

맨 위 신호 표가 이 문서의 기준이다. 형식과 채우는 시점은 [research/와 synthesis/의 역할](../README.md#research-vs-synthesis) 4번에 있다.

## 신호

| 신호 | 출처 | 후속 연구 확인 | 상태 |
|---|---|---|---|
| 같은 시연으로 학습한 행동 복제 정책의 성공률이 정책이 아니라 고정 controller gain 선택만으로 달라진다(gain을 맞추지 않은 정책·VLA 비교에서 두 효과가 섞인다) | [pr-1197](../../2026/RSS/2026_RSS_Tune-to-Learn-How-Controller-Gains-Shape-Robot-Policy-Lear/05_insights.md) §5 · [옮긴 서술](#controller-gain과-정책-학습의-기여-분리) | 2026-12-05 · "Tune to Learn controller gains robot policy learning VLA follow-up"(WebSearch); Semantic Scholar 인용 조회는 요청 한도로 실패 · [외부] arXiv:2610.05755(PHRetune): 고정한 SmolVLA·OpenVLA-OFT의 impedance gain만 다시 정해 성공률이 오른다고 보고(초록). gain을 맞춘 VLA 간 비교 프로토콜은 미발견 | 미해결 |
| 고정 강성 controller 위에서 동작만 출력하는 VLA가 접촉 저항이 바뀌는 접촉 과제에서 힘 한도를 넘기거나 과제에 실패한다 | [pr-1163](../../2026/CoRL/2026_CoRL_CompVLA-A-Variable-Compliance-Vision-Language-Action-Model/05_insights.md)(초록 확인, vanilla VLA 대조) · [옮긴 서술](#gap-contact-rl-2026) | 2026-12-05 · `(abs:"variable impedance" OR abs:"stiffness" OR abs:"compliance") AND (abs:"vision-language-action" OR abs:"VLA") AND abs:"contact-rich"`(arXiv cs.RO, 2026~) · 9건(원장의 pr-1163·pr-1170 포함, [외부] arXiv:2606.00515·2609.05832). 잘 조정한 고정·과제별 impedance와 같은 튜닝 예산으로 맞춘 대조는 초록 수준에서 확인 못 함 · 2026-12-05 재확인: Crossref RA-L 2026 `force contact-rich policy learning` · arXiv:2609.05832는 arXiv comment에 RA-L 채택을 밝히고, 같은 부제의 RA-L 논문 "CC-VLA: Learning Control-Aware Compliance VLA Model for Robust Contact-Rich Robotic Manipulation"(DOI 10.1109/LRA.2026.3739025)이 있음. 튜닝 예산을 맞춘 고정 impedance 대조는 여전히 초록에서 확인 못 함 | 보류(pr-1163 본문 정독 필요: 원장 ABSTRACT_CHECKED, 대조군의 gain 튜닝 예산 확인) |
| action chunk 단위로 실행하는 VLA(π0.5)에 촉각 채널만 더하면 접촉 중 빠른 변화(미끄러짐·접촉 상태 변화)에 즉시 반응하지 못한다 | [pr-1233](../../2026/CoRL/2026_CoRL_T-Rex-Tactile-Reactive-Dexterous-Manipulation/05_insights.md) 실물 비교표(p. 7) · [pr-0751](../../2025/RSS/2025_RSS_Reactive-Diffusion-Policy-Slow-Fast-Visual-Tactile-Policy/05_insights.md)(action chunking은 실시간 촉각 피드백에 즉시 반응하지 못한다, p. 1) | 2026-12-05 · 원장 제목 검색(tactile·reactive·VLA)과 위 compliance VLA arXiv 검색 · [pr-1233]·[pr-0690](../../2026/CVPR/2026_CVPR_AT-VLA-Adaptive-Tactile-Injection-for-Enhanced-Feedback-Re/05_insights.md)이 다주기·촉각 주입 구조를 제시하나 개선 수치와 실행 주기는 노트에 없음. 경량·온보드 조건의 결과 미발견 · 2026-12-05 재확인: arXiv `(abs:tactile OR abs:"force feedback" OR abs:"force-aware" OR abs:visuotactile) AND (abs:"vision-language-action" OR abs:VLA)`(cs.RO, 2026-10-25~12-05, 18건) · [외부] arXiv:2611.38170(동결 백본 + 매 제어 단계 행동 창을 다시 잡는 반사 촉각 모듈, 실물 양팔 다지 10과제, 신선한 촉각·Feedback Replay ablation(초록)), arXiv:2611.37034(계획 유지·잔차 보정·조기 재계획 선택, 실물 UMI 4과제 63.8%(초록)), arXiv:2602.23648(NeurIPS 2026 채택: 예측한 힘 분산으로 action expert 실행 주기 조절). 실행 주기 수치와 1B 이하 백본 조건은 초록에 없음 | 보류(미등록 후속 arXiv:2611.38170 정독, pr-1233 실행 주기 확인 필요) |
| task별 specialist로 미세조정한 정책에 촉각을 더해도 일상 접촉 과제 다수에서 기본 성공률이 일관되게 오르지 않는다(language-conditioned generalist 조건은 미시험) | [pr-1167](../../2026/arXiv/2026_arXiv_ContactBench-1.0-A-Benchmark-for-Everyday-Contact-Rich-Rob/05_insights.md)(초록 확인) · [옮긴 서술](#gap-contact-2026) | 2026-12-05 · `abs:"humanoid" AND abs:"vision-language-action" AND abs:"loco-manipulation"`(arXiv cs.RO, 2025-06~) 28건 중 [외부] arXiv:2609.35450(Uni-VLaT): 휴머노이드 전신 촉각 VLA가 촉각 없는 기준보다 평균 43점 높음(초록). 신체·과제·센서가 달라 상충 결과로 보지 않음 · 2026-12-05 재확인: arXiv `(abs:tactile OR abs:"force feedback" OR abs:"force-aware" OR abs:visuotactile) AND (abs:"vision-language-action" OR abs:VLA)`(cs.RO, 2026-10-25~12-05, 18건) · [외부] arXiv:2611.26405(시각·행동으로 설명되지 않는 촉각 변화만 학습 목표로 써 가장 강한 시각·촉각 기준 대비 시뮬레이션 6과제 +10.7pp·실물 4과제 +9.0pp(초록)), arXiv:2603.15257(IROS 2026: 추론 때 촉각 없이 실물 평균 86.7%, 추론 때 촉각을 받은 기준 VLA보다 높음(초록)). 촉각을 정책 입력에 그냥 더하는 방식이 원인일 수 있다는 방향이며 generalist 조건 시험은 아님 | 보류(미등록 후속 arXiv:2611.26405 정독, pr-1167 본문 정독 필요) |
| VLA 입력에 force를 넣지 않아도 하위 force controller가 센서를 쓰는 시스템이 sensor-free로 보고돼, 개선이 센서 정보·학습 supervision·실행 controller 중 어디서 오는지 구별되지 않는다 | [옮긴 서술](#gap-contact-2026) 세 원인 표 · [pr-0185](../../2026/ICRA/2026_ICRA_FD-VLA-Force-Distilled-Vision-Language-Action-Model-for-Co/05_insights.md) · [pr-0691](../../2026/CVPR/2026_CVPR_ForceVLA2-Unleashing-Hybrid-Force-Position-Control-with-Fo/05_insights.md) | 2026-12-05 · 위 compliance VLA arXiv 검색 9건과 원장의 force VLA 제목(pr-0128·pr-1124·pr-1165) 확인 · 학습 supervision·VLA 실행 입력·controller 실행 입력을 나눠 같은 조건으로 비교한 연구 미발견 · 2026-12-05 재확인: arXiv `(abs:tactile OR abs:"force feedback" OR abs:"force-aware" OR abs:visuotactile) AND (abs:"vision-language-action" OR abs:VLA)`(cs.RO, 2026-10-25~12-05, 18건)·Crossref IROS 2026 `force contact-rich insertion policy` · [외부] arXiv:2607.14578(IROS 2026, DOI 10.1109/IROS61738.2026.11777438: 시연 데이터에 숨은 힘 단서와 명시 토크 입력을 분리했으나 controller 축은 없음(초록)), arXiv:2611.26405(촉각을 학습 목표로만)·arXiv:2612.05625(정책 밖 촉각 검증기)는 각각 한 경로만 시험 | 미해결 |
| 시각·촉각 VLA에서 촉각 변화 대부분(예: 그리퍼 닫힘 중 젤 변형)이 시각 관측과 실행 행동으로 예측되어, 일부 VLA는 촉각 채널에 거의 기대지 않는다(의존 정도의 수치는 초록에 없음). | [외부] [arXiv:2611.26405](https://arxiv.org/abs/2611.26405)(초록, 미등록) | 2026-12-05 · arXiv `(abs:tactile OR abs:"force feedback" OR abs:"force-aware" OR abs:visuotactile) AND (abs:"vision-language-action" OR abs:VLA)`(cs.RO, 2026-10-25~12-05, 18건) · 같은 논문의 해결 주장(+10.7·+9.0pp) 외 독립 측정 없음 | 보류(미등록 arXiv:2611.26405 정독 필요) |
| 동결 이미지·비디오·world·policy model 표현에 가벼운 readout을 붙이면 접촉 시점은 읽히지만 힘의 크기는 읽히지 않고, 로봇 후학습을 거친 모델도 나아지지 않는다(영상–힘 동기화 조작 데이터셋 2종, 수치는 초록에 없음). | [외부] [arXiv:2611.34422](https://arxiv.org/abs/2611.34422)(초록, 미등록) | 2026-12-05 · 제목·초록 확인(arXiv export API). 후속 연구 미검색 | 보류(미등록 arXiv:2611.34422 정독 필요) |
| 리더–팔로워 원격조작 시연으로 학습한 ACT는 추종 지연이 만드는 암묵적 힘 단서에 기대어, 이 단서를 지우면 실물 4과제(표면 추종·삽입·강성 구별·힘 기반 정지)의 힘 결정 구간에서 심하게 실패한다(수치는 초록에 없음). | [외부] [arXiv:2607.14578](https://arxiv.org/abs/2607.14578)(IROS 2026, DOI 10.1109/IROS61738.2026.11777438, 초록, 미등록) | 2026-12-05 · Crossref IROS 2026 `force contact-rich insertion policy` · 같은 논문이 관절 토크 대리 입력으로 회복을 보고. VLA나 다른 시연 수집 방식에서 같은 측정은 없음 | 보류(미등록 arXiv:2607.14578 정독 필요) |
| 사전학습 VLA를 시연 수십 개로 삽입 과제에 미세조정하면 시연한 peg 형상 65.6%, 시연에 없는 형상 18.8%에 그친다(실물 peg-in-hole). | [외부] [arXiv:2612.05625](https://arxiv.org/abs/2612.05625)(초록, 미등록) | 2026-12-05 · arXiv `(abs:"contact-rich" OR abs:dexterous OR abs:"in-hand") AND (abs:"vision-language-action" OR abs:VLA OR abs:"diffusion policy" OR abs:visuomotor)`(cs.RO, 2026-10-25~12-05, 76건 중 최신 50건) · 같은 논문의 정책 밖 촉각 기억 검증기가 84.4%·75.0%로 올림(초록) | 보류(미등록 arXiv:2612.05625 정독 필요) |
| 비동기 실시간 chunking에 매 단계 촉각 보정을 넣으면 실행 행동이 다음 계획의 조건 prefix와 어긋나 chunk 경계 불연속이 생길 수 있다. 오프라인 held-out 비교에서 VLA·world-action model 모두 연속 chunk 경계에서 약 19 mm 튀며, 이는 자연스러운 프레임당 움직임의 3배다(다지 양팔 장기 과제). | [외부] [arXiv:2611.38170](https://arxiv.org/abs/2611.38170) · [arXiv:2611.37173](https://arxiv.org/abs/2611.37173)(모두 초록, 미등록) | 2026-12-05 · arXiv `(abs:"contact-rich" OR abs:dexterous OR abs:"in-hand") AND (abs:"vision-language-action" OR abs:VLA OR abs:"diffusion policy" OR abs:visuomotor)`(cs.RO, 2026-10-25~12-05, 76건 중 최신 50건) · arXiv:2611.38170의 Feedback Replay가 해결을 주장(초록), 19 mm는 실물 폐루프가 아닌 오프라인 측정 | 보류(미등록 후속 arXiv:2611.38170 정독 필요) |
| 손 안 근접(ToF) 센서를 새 채널로 넣고 표준 미세조정(프롬프트에 관절각 포함, 처음부터 학습한 ToF 인코더)을 하면 VLA가 그 채널을 무시해, 처음 보는 16개 위치 시험에서 한 번도 접근하지 않았다(운영자가 정책을 아는 조건). | [외부] [arXiv:2611.36143](https://arxiv.org/abs/2611.36143)(초록, 미등록) | 2026-12-05 · arXiv `(abs:"contact-rich" OR abs:dexterous OR abs:"in-hand") AND (abs:"vision-language-action" OR abs:VLA OR abs:"diffusion policy" OR abs:visuomotor)`(cs.RO, 2026-10-25~12-05, 76건 중 최신 50건) · 같은 논문에서 관절각 제거·인코더 사전학습/동결·가장자리 시연 추가로 16/16 파지. 세 처치 중 무엇이 핵심인지는 초록에서 분리되지 않음 | 보류(미등록 arXiv:2611.36143 정독 필요) |
| 던지기 기반 동적 extrinsic dexterity 9과제(질량·형상·목적지 변화)에서 GR00T N1.7·DynamicVLA·ForceVLA의 성공률이 모두 3% 미만이고, 물성 참값을 주면 약 두 배가 된다(실패 대부분은 던지기 전 단계). | [외부] [arXiv:2611.26565](https://arxiv.org/abs/2611.26565)(초록, 미등록) | 2026-12-05 · arXiv `(abs:"contact-rich" OR abs:dexterous OR abs:"in-hand") AND (abs:"vision-language-action" OR abs:VLA OR abs:"diffusion policy" OR abs:visuomotor)`(cs.RO, 2026-10-25~12-05, 76건 중 최신 50건) · 해결 결과 없음 | 미해결 |
| π0.5+LEAP hand 시뮬레이션 2과제에서 SFT 성공률은 DSRL 후 성공률과 상관이 약해 SFT 최고 checkpoint가 RL 조향에 가장 좋은 경우가 드물고, LoRA 미세조정이 가장 조향되지 않는다(소수 시연). | [외부] [arXiv:2611.23676](https://arxiv.org/abs/2611.23676)(초록, 미등록, 저자 표기 CoRL 2026 workshop) | 2026-12-05 · arXiv `(abs:"contact-rich" OR abs:dexterous OR abs:"in-hand") AND (abs:"vision-language-action" OR abs:VLA OR abs:"diffusion policy" OR abs:visuomotor)`(cs.RO, 2026-10-25~12-05, 76건 중 최신 50건) · 1B 이하 VLA·실물 조건 측정 없음 | 미해결 |

## 옮긴 절 목록

2026-12-05에 짝 문서의 열린 질문·한계·공백 절을 원문 그대로 옮겼다. 연구자 해석(`CURATION-HYPOTHESIS`)이며 재개 승인이 아니다. 그 안의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#moved-verdicts-2026-12-05)로 다시 옮기고 절 머리에 링크를 남겼다. 서술 안의 TODO·주제 index·후보 번호 참조는 고정 커밋 `1c58a04`의 [TODO](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/TODO.md)와 [연구 주제 목록](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/work/research_topics/README.md) 기준이다.

| 절 | 옮겨 온 곳 |
|---|---|
| [Controller gain과 정책 학습의 기여 분리](#controller-gain과-정책-학습의-기여-분리) | 03_manipulation.md |
| [접촉 조작에서 VLA RL과 가변 임피던스 제어](#접촉-조작에서-vla-rl과-가변-임피던스-제어) | 03_manipulation.md |
| [GAP-CONTACT — 접촉 센서가 필요한 조건과 제어 개선으로 충분한 조건](#gap-contact--접촉-센서가-필요한-조건과-제어-개선으로-충분한-조건) | 03_manipulation.md |
| [GAP-DEFORM — 물성·고정 조건의 모호성이 언제 추가 탐색을 필요로 하는가?](#gap-deform--물성고정-조건의-모호성이-언제-추가-탐색을-필요로-하는가) | 03_manipulation.md |

## 03_manipulation.md 열린 질문에서 옮긴 서술

### Controller gain과 정책 학습의 기여 분리

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#manipulation--controller-gain과-정책-학습의-기여-분리)로 옮겼다.

**2026-11-12 / 초록 기반 CURATION-HYPOTHESIS.** [Tune to Learn, RSS 2026](https://www.roboticsproceedings.org/rss22/p139.html)은 controller gain이 robot policy learning과 sim-to-real 결과에 미치는 영향을 직접 다룬다. [등록 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/FOUNDATION_FRONTIER_SUPPLEMENT_2026-11-12.md)의 공식 제목은 *How Controller Gains Shape Robot Policy Learning*이다. 저자 페이지의 *Affect* 표기는 별도 논문으로 추가하지 않았다.

CONTACT-RL의 gain 적응을 비교할 때는 nominal gain 한 가지보다 **동일 튜닝 비용의 고정 gain, task별 gain, 단순 feedback rule**을 먼저 대조해야 한다. BC/RL·controller authority·접촉 stiffness·sensor/loop rate 중 무엇을 바꾼 실험인지 본문에서 확인한다. 이는 gain-aware 학습의 일반 동기를 이미 다룬 선행이라는 뜻이며, 현재 후보의 구체적 동적 적응을 해결했거나 부정했다는 판정은 아니다.

<a id="gap-contact-rl-2026"></a>
### 접촉 조작에서 VLA RL과 가변 임피던스 제어

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#manipulation--접촉-조작에서-vla-rl과-가변-임피던스-제어)로 옮겼다.

[REG-R13](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/REGISTRY_MAINTENANCE_2026-11-09.md#admissions)에서 직접 선행 10편의 registry identity를 연결했다. 최신 초록과 N1 지정 본문 버전의 차이는 [주제의 source 경계](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/research_topics/contact_adaptation/%EB%82%B4%EC%9A%A9/README.md#registry-sync)를 따른다.

**남은 질문:** 같은 관측·실행 제약에서 동작과 강성을 함께 후학습한 VLA가, 동작만 RL로 학습하고 잘 조정한 impedance controller를 쓰는 경우보다 언제 유용한가? 작은 charger 삽입으로 현상을 먼저 살피되 VLA의 언어/작업 공유 이득과 독립 방법 기여는 미확인이다.

**2026-10-27 GAP-S2 양팔 심사:** 양팔 marginal mode의 결합 실패는 가능한 사고실험이나 실제 VLA의 독립성 가정·실패율을 뜻하지 않는다. [TwinVLA, ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/65475a59e2a2cb707c9462e8a308e980-Abstract-Conference.html)와 RDT·imaginative coordination 이후에는 joint action head·공통 mode baseline 뒤의 실제 잔여 오류가 필요하다. [세부 비교](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/VLA_GAP_RESELECTION_2026-10-27.md#3-세-질문의-채택-심사).

| 질문 | 구별할 예측 | 최소 대조·중단 조건 | 근거/판정 |
|---|---|---|---|
| Grasp–transport–place | 동일 grasp 후보와 scene geometry에서 후속 운반을 고려한 선택이 supervised outcome ranking보다 필요한가? | Attachment/planner baseline과 실패 귀속을 고정한다. | [검토 근거](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/research_candidates/2026-10-22_d2_buildup/README.md) |
| Tactile/force feedback | 실제 접촉 정보, 학습 supervision, 실행 controller 중 무엇이 개선을 설명하는가? | 단순 센서 추가·고주파화·missing-modality 처리는 이미 선행이 있다. 아래 GAP-CONTACT의 범위와 기각 조건으로 좁힌다. | 2026-10-23 외부 문헌 대조; native 효과 미검증 |
| Grasp metric의 행동 utility | Analytic contact score와 learned proposal의 순위가 compliant execution에서 언제 교차하는가? | 물체·접촉 mode별 held-out 조건과 실제 trial 분모를 확인한다. 단순 object/task 평균으로 dexterity 일반화를 주장하지 않는다. | 기존 track 비교의 연구자 질문; native 효과 미검증 |

<a id="gap-contact-2026"></a>
### GAP-CONTACT — 접촉 센서가 필요한 조건과 제어 개선으로 충분한 조건

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#manipulation--gap-contact--접촉-센서가-필요한-조건과-제어-개선으로-충분한-조건)로 옮겼다.

- 질문: **관측 이력으로 구별하기 어려운 접촉 조건에서, 실측 접촉 정보가 필요한 경우와 기존 관측의 학습·controller 개선으로 충분한 경우를 실험 전에 구분할 수 있는가?**
- 가치: 답에 따라 sensor 위치·종류, 데이터 수집, VLA 입력, 저수준 controller 중 어디에 투자할지 달라져야 한다. 단순 tactile-VLA 성능 비교로 끝나면 독립 기여가 약하다.

**논문이 지지하는 범위.** [Visuotactile estimation/control, CoRL 2024](https://proceedings.mlr.press/v270/ferrandis25a.html)는 occlusion 아래 추정과 uncertainty-aware control을 연결한 VLA 밖의 비교 대상이다. [ForceVLA](https://papers.nips.cc/paper_files/paper/2025/hash/8633b46e12cc5f2ee1f05a6ca2c65b38-Abstract-Conference.html)는 force fusion, [ForceVLA2](https://arxiv.org/html/2603.15169v1)는 hybrid force-position 출력, [AT-VLA §3–4](https://arxiv.org/html/2605.07308v1)는 fast tactile feedback과 modality ablation을 이미 다룬다. [FD-VLA §III](https://arxiv.org/html/2602.02142v1)는 학습 때의 force를 vision/state-conditioned representation으로 증류한다. [ForceDelta-VLA abstract](https://arxiv.org/abs/2609.18242)는 force-conditioned action correction 증류이며 실행 중 force를 사용하므로 FD-VLA의 sensor-free inference와 구분한다.

[ContactBench 1.0 §V-A–D](https://arxiv.org/html/2610.24512v1)는 6개 실제 task 중 tactile을 수집한 4개에서 일관된 기본 성능 개선을 얻지 못했지만, 일부 숨은 기계 조건 변화에서는 RDP의 적응 이득을 보고한다. 센서 coverage·incidental cue·feedback 통합 방식까지 이미 분석하므로 **“촉각도 실패한다”와 “hidden mechanics를 시험한다” 자체는 새 공백이 아니다.** 또한 task별 specialist fine-tuning 평가이며 language-conditioned generalist 효과는 남겨 둔다. 이 결과를 ForceVLA2와 같은 조건의 상충 결과로 취급하지 않는다. ContactBench는 2026-10-17 preprint이고 채택 여부는 미확인이다.

**아직 검증되지 않은 공백 해석.** 위 연구들이 제시한 개별 설명을 넘어, 가용 관측의 구별 능력과 실행 가능한 행동의 차이로 **어떤 개입이 유효할지 다른 task에서도 예측하는 규칙**이 남는지 확인한다. 다음 세 구분이 기준이다.

| 구분할 원인 | 필요한 증거 | 설명을 무너뜨릴 대조 |
|---|---|---|
| 기존 관측에 필요한 정보가 없음 | 비슷한 RGB·proprio history에서도 요구 행동이 달라지는 물리 조건과 feasible witness | 충분한 history 또는 단순 proprio baseline만으로 같은 결정을 내릴 수 있음 |
| 센서는 정보를 갖지만 정책이 활용하지 못함 | 센서 위치·접촉 이벤트·timestamp를 확인하고 실제 입력과 조건부 shuffle을 대조 | 센서가 접촉 부위를 관측하지 못하거나 shuffle이 비현실적 분포만 만듦 |
| 정책 정보보다 실행 controller가 병목 | 같은 observation·시간·action 제한에서 controller만 바꾼 비교 | 고전적인 compliance/force controller로 차이가 모두 설명됨 |

향후 비교는 **학습 force supervision / VLA의 실행 입력 / 저수준 controller의 실행 입력**을 별도 열로 둔다. VLA에 force를 안 넣어도 하위 force controller가 센서를 사용하면 전체 시스템은 sensor-free가 아니다. Fingertip tactile과 wrist F/T는 다른 관측이며 대체 가능한 modality로 묶지 않는다. 같은 task·robot·train split·backbone·학습/추론 예산을 먼저 맞추고, 센서 미사용·force-distilled·실측 입력 및 단순 controller를 비교한다. Privileged mechanics는 원인 진단용으로만 쓰며 policy-visible input에 섞지 않는다.

**중단 조건.** ContactBench/AT-VLA/ForceVLA2 등의 부록·code가 이미 같은 개입과 held-out 예측을 제시하거나, 결과가 기존 관측 가능성·고전 제어의 설명을 반복하면 새 연구로 채택하지 않는다. 유용한 예측 규칙 없이 sensor/backbone별 평균 순위만 남아도 축소한다. 공개 task·센서 log·동일 controller를 묶은 실행 구성은 미확보이며 runtime은 미검증이다.

**공개 자산 경계:** [GAP-R2 code/source audit](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/sources/contact_interface_review_2026-10-23.json)에서 ForceVLA의 force 입력 경로·추론 코드 불일치, TaF-VLA의 공개 tactile dataset과 미확보 정책 구현을 구분했다. Code 정적 검토는 실행 검증이 아니다. TaF-VLA의 journal status는 독립 확인하지 못해 preprint로 유지한다. 범용 VLA로 확장하려면 instruction/task별 utility가 필요하며 specialist contact 성능만으로 대체할 수 없다. [GAP-LATENT](./04_vla_gaps.md#gap-latent-2026)는 학습용 영상 표현/추가 supervision, 이 질문은 실행 시 정보와 controller 투자 선택이 중심이다.

<a id="gap-deform-2026"></a>
### GAP-DEFORM — 물성·고정 조건의 모호성이 언제 추가 탐색을 필요로 하는가?

> 이 절의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#manipulation--gap-deform--물성고정-조건의-모호성이-언제-추가-탐색을-필요로-하는가)로 옮겼다.

- **기존 질문의 수정:** [JIGGLE §IV-C·VI](https://arxiv.org/html/2405.09743v1)의 joint는 state와 boundary다. [AdaptiGraph Appendix C.1](https://arxiv.org/html/2407.07889v1)과 [DPSI](https://journals.sagepub.com/doi/full/10.1177/02783649251334661)는 물성과 마찰의 공동 추정을 이미 다룬다. Material·friction·attachment 위치/강도·현재 state·model class를 구분하며, 일반 joint estimation의 부재를 주장하지 않는다.
- **가장 강한 충돌:** [IJRR 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4324691/)에 boundary active exploration, [RSS 2020](https://roboticsproceedings.org/rss16/p085.html)에 task-oriented exploration이 있다. AdaptiGraph Appendix C.2는 uncertainty probe와 최대 변위 heuristic 사이의 사후 분산 우위가 일관되지 않음을 보고한다. “task에 필요한 정보만 얻자”는 원리 자체도 새 기여가 아니다.
- **남겨 둔 질문 — 연구자 해석:** 같은 행동 전 관측 이력에 부합하는 material–attachment 조합에서, **목표/제약에 따른 feasible 행동 불일치**가 추가 probe의 순이득을 예측하는가? 새로운 조합에서도 fixed/max-displacement probe·충분한 history feedback·기존 task-oriented exploration·[robust control](https://roboticsproceedings.org/rss22/p061.html)·[ILC](https://roboticsproceedings.org/rss22/p126.html) 이후에 남는 조건 예측이 필요하다. 관측상 유사성과 실제 행동 차이를 연결한 사례는 아직 미확보다.
- **최소 비교·기각:** benign elastic object에서 material/attachment/task를 분리하고 정책이 보는 history·proprio·force까지 맞춘다. 공통 안전 행동이 있으면 식별 필요성을 주장하지 않는다. Probe의 직접 작업 진행 효과와 정보 효과를 분리하고 force·변위·시간·reset·계산 비용을 기록한다. Task success/제약 위반을 주 지표로 두며 parameter error는 보조다. Oracle에서도 실패하면 정책/제어 전제를 먼저 수정한다. [비교 계약 초안](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/cb650415f47a2a45ad883dabe5bd20c382b5c183/work/update/DEFORMABLE_IDENTIFICATION_REVIEW_2026-10-24.md#6-최소-비교-계약-초안--실행-manifest가-아님)은 executable=false다.
- **VLA·공개 자산 경계:** PGND의 text는 확인한 code에서 segmentation 입력이며 instruction-conditioned policy 근거가 아니다. FORM의 일부 positions-only 비교는 탄성값을 가정한다. PhysCoRe의 CoRL 2026 표기는 독립 확인하지 못했다. Native VLA에는 실제 목표/제약을 바꾸는 task pair와 정책 기본 능력이 추가로 필요하다. GPU만으로 fixture·동기화·공정 비교가 해결되지 않는다.
- **DE2에서 확인한 자료 경계:** AdaptiGraph의 cloth 생성은 물성과 마찰을 결합하고 `boundary_points`는 grasp 후보인 가장자리다. H5 timestamp는 frame 수이며 실행 후 버리는 시도의 총 비용 보존이 불충분하다. PGND는 버전 고정 데이터/모델을 제공하지만 trajectory window를 독립 시행으로 세지 않아야 하며, 지정 전처리에는 선택한 camera timestamp와 복사 image index가 달라질 수 있는 경로가 있다. 실제 payload의 영향은 미측정이다. DPSI의 workspace/table boundary와 JIGGLE의 환경 attachment도 구분했다. [고정 source·구간·한계](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/8303fdd74fedbd456c0ab94230bde5cfd64c40ba/work/sources/deformable_asset_sufficiency_review_2026-10-24.json).
