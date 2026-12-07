# 로보틱스 연구 동향

2026-11-19 KST · 2024~2026년 로보틱스 문헌과 실험실 장비를 기준으로 한 후속 검토

**최근 논문에서 반복되는 변화는 개별 알고리즘 성능을 넘어 실제 작업이 막히는 지점을 측정하는 것이다.** 접촉 조작은 파지의 성립뿐 아니라 힘·미끄러짐·재파지를 다룬다. 이동에서는 추정 오차와 지연이 정지·재계획·재개를 어떻게 바꾸는지 본다. 현장에서는 장비·지형·통신·작업자 개입이 바뀌어도 같은 임무를 지속하는지가 중요하다. 이러한 문제는 학습, 모델 기반 제어, 기구 설계 모두에서 나타난다.

**처음의 24편 조사를 확장하면서 좁혀진 질문이 있다.** 위험 기반 재계획, 감각 오차를 반영한 지도, 물성을 확인하는 짧은 시험 동작은 이미 선행이 있다. 석사 연구의 초기 가설은 이런 방법이 존재하는지보다, 비교 조건을 맞춘 뒤 어떤 실패 원인이나 비용 차이가 남는지에 두는 편이 구체적이다. [CERT-Replan](https://arxiv.org/html/2610.09302) · [Certifiably-Correct Mapping](https://roboticsproceedings.org/rss21/p007.html) · [AdaptiGraph](https://arxiv.org/html/2407.07889)

## 조사 범위와 읽기 수준

| 확인 단계 | 편수와 범위 |
|---|---:|
| 출판 목록에서 수집한 고유 URL | **22,274**. 로보틱스 키워드 선별 전 목록 규모 |
| 관련 키워드 후보 | **6,590편**. URL·정규화 제목 중복 제거 후 자동 선별. 관련성이 약한 후보도 포함될 수 있음 |
| 초록 본문을 확보해 주제를 분류한 논문 | **3,016편**. 공식 초록·출판사 기탁·동일 제목 저자 초록 **2,834편**, CoRL 공개 목록과 ID·제목을 맞춘 초록 사본 **182편** |
| 제목 수준 후보 | **3,574편**. 이 행을 초록·내용 검토에 포함하지 않음 |
| 초록의 방법·결과 문장을 대조한 표본 | **144편**. 12개 분야에서 2026년 6편·2025년 3편·2024년 2편씩 뽑고, ACM THRI 12편으로 사용자 연구를 보완. 위 초록 확보 집합에 포함 |
| 본문 구간을 대조한 비교 논문 | **21편**. 실험·한계·배포 절에서 비교 조건을 확인했다. 초록 표본과 16편이 겹친다. 본문 검토 중 18편은 CSV에 있으며, 보완 확인 3편을 포함한 전체 목록은 아래 표에 있다. |

초록 전체 텍스트는 자동 선별과 분야 분류에 사용했다. 같은 분야·연도 내에서 제목과 초록의 관련어가 두드러지고 출판처가 분산된 항목을 뽑았다. 이 표본의 지정 문장을 읽고 대표 연구의 본문 절을 확인했다. CSV에서 논문마다 제목·venue·연도·원출처·읽기 범위를 찾을 수 있다. CoRL의 연도는 행사 기준이다. [논문별 조사 근거 CSV](../work/sources/robotics_trends_2026-11-18.csv)

| 출판처 | 2024 후보 / 초록 | 2025 후보 / 초록 | 2026 후보 / 초록 |
|---|---:|---:|---:|
| ACM THRI | 68 / 67 | 79 / 79 | 83 / 83 |
| CoRL | 233 / 233 | 217 / 217 | 435 / 423 |
| CVPR | 56 / 43 | 76 / 67 | 113 / 99 |
| ICCV | — | 71 / 63 | — |
| IJRR | 99 / 99 | 116 / 116 | 99 / 98 |
| Journal of Field Robotics | 179 / 179 | 222 / 222 | 199 / 199 |
| L4DC | 4 / 4 | 8 / 8 | 9 / 9 |
| RA-L | 858 / 0 | 990 / 0 | 1,110 / 0 |
| RSS | 119 / 119 | 146 / 146 | 159 / 159 |
| Science Robotics | 95 / 95 | 100 / 100 | 75 / 75 |
| Swarm Intelligence | 10 / 5 | 8 / 6 | 8 / 3 |
| T-RO | 151 / 0 | 237 / 0 | 158 / 0 |

RSS 2024–2026의 전체 proceedings와 CoRL 2024–2025 PMLR 목록 및 CoRL 2026 공식 채택 목록을 출발점으로 삼았다. CVPR 2024–2026·ICCV 2025·L4DC 2024–2026은 제목에서 로봇 시스템과 연결되는 항목을 중심으로 골랐다. 저널은 Crossref의 출판사 기탁 레코드를 사용했다. ICRA, IROS, IEEE 저널 및 ECCV·ICLR·NeurIPS는 관련 개별 논문을 보완 대조했다. 기존 registry는 선행 확인과 중복 판별에 사용했다. [RSS 2024](https://roboticsproceedings.org/rss20/) · [RSS 2025](https://roboticsproceedings.org/rss21/) · [RSS 2026](https://roboticsproceedings.org/rss22/) · [CoRL 2024](https://proceedings.mlr.press/v270/) · [CoRL 2025](https://proceedings.mlr.press/v305/) · [CoRL 2026 공식 채택 목록](https://www.corl.org/program/accepted-papers) · [기존 registry](../PAPER.md)

CoRL 2026은 공식 목록에서 제목과 OpenReview ID를 확인했다. 초록이 표시된 공개 목록을 두 값으로 대조하고, 연결된 arXiv에서 동일 제목의 저자 초록을 확보한 경우 원출처를 사용했다. 초록 사본은 독립적인 공식 초록으로 세지 않고 별도 출처 표기를 붙였다. IEEE 회의의 전체 논문 일괄 수집은 차단·제한 응답으로 이어져 개별 IEEE Xplore 초록을 사용했다. RA-L·T-RO의 대량 집계는 주로 제목이며 논문 내용 분석은 개별 확인 자료에 한정한다. 2026년은 11월 18일까지이며 학회별 공개 시점과 초록 확보율이 다르다. 아래의 흐름은 서로 다른 출처의 연구에서 반복된 방향을 설명한다. 연도별 성장률이나 분야별 중요도 순서로 읽을 수 있는 표본은 아니다.

## 2026-12-05 추가 조사

### 범위와 검색

- 기간은 2026-10-01~12-05다(직전 수집은 11-18까지). 이 기간에 열렸거나 채택이 공개된 CoRL 2026(11-09~12, Austin), IROS 2026(09-27~10-01, Pittsburgh), NeurIPS 2026, Humanoids 2026(12-06~09, Santa Clara)의 로보틱스 논문을 봤다. 검색일은 모두 2026-12-05다.
- 공식 채택: OpenReview API로 CoRL 2026(`humanoid loco-manipulation`·`whole-body controller VLA`·`mobile manipulation`)과 NeurIPS 2026(`humanoid whole-body control`·`humanoid vision-language-action`·`mobile manipulation`·`legged locomotion`)의 venue 표기를 확인했다. IROS 2026은 공식 목록을 얻지 못했고, Humanoids 2026 [공식 사이트](https://2026.ieee-humanoids.org/)는 투고 382편과 잠정 프로그램만 공개해 두 행사는 저자 arXiv comment로만 적는다.
- arXiv cs.RO: 짝 분야 문서 [이동과 전신 제어](./06_mobility.md#2026-12-05-추가-조사)의 휴머노이드·이동 조작 검색식 6개, `(co:"IROS 2026" OR co:"Humanoids 2026" OR co:"IEEE-RAS Humanoids") AND (abs:humanoid OR abs:"loco-manipulation" OR abs:"mobile manipulation" OR abs:"whole-body")`(03-01~, 37건), 고장 내성 검색 1개(0건). CoRL 2026 규모(투고 2,094편 중 687편 채택, oral 21편)는 [UT Austin CS 소식](https://www.cs.utexas.edu/news/2026/ut-computer-science-puts-austin-center-global-robotics-corl-2026)에서 확인했다 [외부].
- 아래 논문은 모두 레지스트리 밖이라 `[외부]`·초록 수준이다. 휴머노이드·이동 조작·VLA 후학습 쪽에 치우친 표본이며 분야 전체의 비중을 뜻하지 않는다.

### 새로 확인한 흐름

- **CoRL 2026의 oral·spotlight에 휴머노이드 이동 조작이 많고, 질문이 "되는가"에서 "어떤 인터페이스와 자료로"로 옮겨 갔다.** oral GRAIL·SuperMimic, spotlight OpenHLM·TANGO·CMP·LadderMan·PHUMA·TactileStep·SMPC 시연 기반 offline-to-online RL이 휴머노이드 논문이다(OpenReview 표기) [외부]. OpenHLM은 관절 기반 전신 VLA가 상·하체 분리보다 낫다는 한 변수 비교를 냈다(초록) [arXiv:2606.22174](https://arxiv.org/abs/2606.22174). 상세는 [06_mobility.md](./06_mobility.md#2026-12-05-추가-조사)에 있다.
- **원격조작 없이 만든 자료가 실물 시연과 경쟁한다는 보고가 여러 학회에서 함께 나왔다.** LEGS·SIMPLE(CoRL 2026)과 Zero-HLM(arXiv)은 재구성 장면·자동 궤적으로 G1 정책을 학습했다 [외부] [arXiv:2606.01458](https://arxiv.org/abs/2606.01458) · [arXiv:2606.08278](https://arxiv.org/abs/2606.08278) · [arXiv:2610.35075](https://arxiv.org/abs/2610.35075). NeurIPS 2026의 ManipSynth는 사람 시연 없이 합성한 자료로 학습한 HOI 추종 정책이 mocap 학습보다 일반화가 낫다고 하고(초록) [외부] [OpenReview](https://openreview.net/forum?id=mQGMIJEWTN), SUGAR는 RGB-D 사람 영상을 배포 가능한 휴머노이드 skill로 바꾼다 [외부] [OpenReview](https://openreview.net/forum?id=pgPiH1SLrT).
- **배포 후 개선이 실물 가중치 RL을 우회한다.** video world model 안 RL(WEVO: 실물 RL 48.3% 대 75.0%, 초록), 가중치 없는 SFT API 반복(CLIFT, CoRL 2026), 가중치 갱신 없는 기억·skill 축적(WB-RSI, CoRL 2026 MobiAgent), 동결 정책 위 잔차 RL(HiRe-MoMa, CoRL 2026), 증류 뒤 사람 교정 IQL(RAPID)이 같은 시기에 나왔다 [외부] [arXiv:2611.25251](https://arxiv.org/abs/2611.25251) · [arXiv:2607.29172](https://arxiv.org/abs/2607.29172) · [arXiv:2611.41697](https://arxiv.org/abs/2611.41697) · [OpenReview](https://openreview.net/forum?id=w3g5PWur7i) · [arXiv:2610.20607](https://arxiv.org/abs/2610.20607) · [arXiv:2611.41658](https://arxiv.org/abs/2611.41658). 위 UT Austin 소식도 CoRL 2026 주제로 지속 자기 개선·기억·교정 학습을 든다.
- **힘이 전신 제어의 명령 채널로 올라왔다.** Ctrl-F(접촉 부위별 3D 힘 명령), Thor2(동기화 동작–힘 시연), NeurIPS 2026 spotlight Whole-Body Compliant Control(PD 목표만으로 임피던스형 순응), VOFA(저자 표기 IROS 2026, 질량·마찰을 모르는 물체 밀기), TMA(G1 손가락 촉각으로 둥근 손잡이 zero-shot)가 있다 [외부] [arXiv:2611.05507](https://arxiv.org/abs/2611.05507) · [arXiv:2612.05666](https://arxiv.org/abs/2612.05666) · [OpenReview](https://openreview.net/forum?id=GlpxwFNGx2) · [arXiv:2605.01518](https://arxiv.org/abs/2605.01518) · [arXiv:2611.18976](https://arxiv.org/abs/2611.18976). 4절의 FALCON·FT-WBC 흐름이 상위 정책과의 인터페이스로 넓어진 것이다.
- **기억이 이동 조작 벤치마크의 독립 축이 됐다.** MIKASA-Robo-MMM(최고 VLA 10.7%, 기억 없는 대조 1.8%, 초록), RoboCasa-Mem(기억 의존 9과제, 행동 조건 평가), CoRL 2026의 MessyMem·SERF(spotlight, 제목만) [외부] [arXiv:2611.41642](https://arxiv.org/abs/2611.41642) · [arXiv:2611.06475](https://arxiv.org/abs/2611.06475) · [OpenReview](https://openreview.net/forum?id=GqqwqejrTq) · [OpenReview](https://openreview.net/forum?id=nIbnBCtz79).
- **데이터 출처와 관행이 연구 대상이 됐다.** NeurIPS 2026의 "Who Moved the Robot?"은 재표적화한 G1 궤적에서 조작자 재식별 Top-1 97.2%를 보고해 재표적화가 조작자 특성을 지우지 못함을 보였다(초록) [외부] [OpenReview](https://openreview.net/forum?id=BL9nPUqhvi). AIRoA MoMa는 HSR 56대·80,000시간 수집에서 단계별 순서·결과 기록을 공개해 선별 과정을 재현 대상으로 삼았다(초록) [외부] [arXiv:2611.40310](https://arxiv.org/abs/2611.40310).
- **IROS 2026·Humanoids 2026은 저자 표기만 확인했다.** ULTRA는 저자 표기로 IROS 2026 Best Mobile Manipulation Paper 최종 후보이며 희소 의도에서 전신 이동 조작을 생성한다 [외부] [arXiv:2603.03279](https://arxiv.org/abs/2603.03279). 저자 표기 Humanoids 2026 채택으로 확률적 motion tokenization 전신 제어 [arXiv:2610.36452](https://arxiv.org/abs/2610.36452), 좁은 공간 기어가기 REACH [arXiv:2610.36546](https://arxiv.org/abs/2610.36546), 무거운 상자 pivot 보행 [arXiv:2611.33828](https://arxiv.org/abs/2611.33828)이 있다 [외부].

### 기존 서술의 보완·정정

- `조사 범위와 읽기 수준`의 "ICRA, IROS, IEEE 저널 및 ECCV·ICLR·NeurIPS는 관련 개별 논문을 보완 대조했다"와 "2026년은 11월 18일까지": NeurIPS 2026 채택 표기가 OpenReview에 공개돼 개별 대조가 아니라 채택 표기 검색이 가능해졌다(2026-12-05 확인). CoRL 2026은 11-09~12에 열렸다.
- `4. 휴머노이드와 이동 조작`: 흐름이 전신 제어기(WoCoCo·HugWBC·X-Loco·FALCON·FT-WBC)에 머물러 있고, 같은 시기 CoRL 2026 채택작의 주된 축인 휴머노이드 VLA·합성 자료·제어기 경계가 빠져 있다. 위 흐름과 06_mobility.md의 2026-12-05 절로 보완한다.
- `본문에서 확인한 비교 경계`의 HumanoidMimicGen 행(수동 skill 분절이 파생 시연을 제한): 그 제약을 줄이려는 후속(LEGS의 절차적 primitive, HuScale arXiv:2611.36260의 원자 skill, ManipSynth의 합성)이 초록 수준으로 나왔다. 본문 대조 전이라 제약이 풀렸다고 보지 않는다.
- `2. 시연 수집과 실세계 학습`의 "자율 수집을 더 많이 돌리는 접근이 … 항상 유리하지 않다": 휴머노이드에서는 같은 초기 정책의 실물 RL(48.3%)이 world model 안 RL(75.0%)보다 낮았다는 비교가 더해졌다(WEVO 초록). 두 환경의 상호작용 예산이 같은지는 미확인이다.

### 추가 비교표

| 논문 | 공개·게재 | 바꾼 것 | 평가 조건 | 근거 |
|---|---|---|---|---|
| OpenHLM | arXiv v2 · CoRL 2026 spotlight | 관절 기반 전신 원격조작·전신 VLA·HuMI 공동학습을 한 변수씩 | 넓은 수직 범위 장기 과제, GR00T N1.6·Ψ₀ 대비(초록) | [외부] [arXiv:2606.22174](https://arxiv.org/abs/2606.22174) |
| ManipSynth | NeurIPS 2026 poster | 희소 전신 동작·물체 중심 grasp anchor·접촉 전이를 조합한 합성 | OMOMO 대비 접촉 범위 약 5배, 같은 궤적 수에서 mocap 학습보다 일반화(초록) | [외부] [OpenReview](https://openreview.net/forum?id=mQGMIJEWTN) |
| SUGAR | NeurIPS 2026 poster | RGB-D 사람 영상→운동학 상호작용 prior→물리 정제→배포 정책 증류 | 추론 때 참조 동작 없음(초록, 수치 미확인) | [외부] [OpenReview](https://openreview.net/forum?id=pgPiH1SLrT) |
| Whole-Body Compliant Control | NeurIPS 2026 spotlight | PD 위치 목표만으로 임피던스형 순응을 근사하는 잔차 actor–critic 모듈 | 27자유도 이족 Sprout, 서기·웅크리기·걷기 중 순응 상호작용(초록) | [외부] [OpenReview](https://openreview.net/forum?id=GlpxwFNGx2) |
| Who Moved the Robot? | NeurIPS 2026 poster | 재표적화 궤적에서 조작자 신원·신체 정보 복원 측정 | BONES-SEED 조작자 522명, G1 재식별 97.2%, 미지 조작자 성별 83.4%(초록) | [외부] [OpenReview](https://openreview.net/forum?id=BL9nPUqhvi) |
| CLIFT | arXiv · CoRL 2026 poster | 배포 보상을 SFT API용 지도 자료로 바꾸는 반복 미세조정 | 실물 휴머노이드, 같은 시연의 공개 VLA보다 높고 2회 반복 뒤 거의 완벽(초록) | [외부] [arXiv:2607.29172](https://arxiv.org/abs/2607.29172) |
| MobiAgent | CoRL 2026 poster | VLM 계획·반성 내부 고리+롤아웃 분할·검증으로 skill 라이브러리를 계속 미세조정하는 외부 고리 | 장기 이동 조작(초록, 수치 미확인) | [외부] [OpenReview](https://openreview.net/forum?id=w3g5PWur7i) |
| X-WBC | arXiv v2 · CoRL 2026 poster | 기체 무관 동작 표현과 기체별 실행 모듈로 나눈 교차 기체 WBC | 시뮬레이션 휴머노이드 9종, 실물 여러 기체(초록) | [외부] [arXiv:2609.15213](https://arxiv.org/abs/2609.15213) |
| TRACE | arXiv(2026-10-13) | 사전학습 SONIC을 저랭크 RL·인코더 증류로 다른 기체에 이식 | G1→H2, RTX PRO 6000 1장 약 8시간, 평가 동작 96.08%(초록) | [외부] [arXiv:2610.17999](https://arxiv.org/abs/2610.17999) |
| Ctrl-F | arXiv(2026-11-03) | 동작 추종에 접촉 부위별 3D 힘 명령 추가, 상위 힘 계획기 | 실물 20 kg 상자 밀기·차기, 작업 중 추가 하중 적응(초록) | [외부] [arXiv:2611.05507](https://arxiv.org/abs/2611.05507) |
| VOFA | arXiv v4 · IROS 2026(저자 표기) | 시각 목표 조건 상위 정책+힘 적응 WBC | 질량·마찰 모르는 물체 밀기, 시뮬레이션·실물 Booster 휴머노이드(초록) | [외부] [arXiv:2605.01518](https://arxiv.org/abs/2605.01518) |
| ULTRA | arXiv v3 · IROS 2026 최종 후보(저자 표기) | 물리 기반 신경 재표적화와 조밀·희소 명령을 함께 받는 통합 제어기 | 테스트 때 참조 동작 없이 희소 의도로 전신 이동 조작(초록) | [외부] [arXiv:2603.03279](https://arxiv.org/abs/2603.03279) |
| AIRoA MoMa | arXiv(2026-11-30) | HSR 56대·8개 장소 수집의 단계 기록과 변환 도구 공개 | π0.5 계속 사전학습 15,952시간, 실물 60/70(초록) | [외부] [arXiv:2611.40310](https://arxiv.org/abs/2611.40310) |
| HumiAct | arXiv(2026-11-27) | 상위 계획기+공유 VLA+WBC로 내비게이션과 조작을 한 정책에 묶고 짝 경로 평가 | 이미지 외관만 바꿔도 성능 저하, latent action guidance로 완화(초록, 수치 미확인) | [외부] [arXiv:2611.37799](https://arxiv.org/abs/2611.37799) |

## 열린 질문

한계·후속 과제·공백 서술은 [로보틱스 분야 전반(2024~2026 동향 조사) gap 신호](../research/gaps/99_robotics_trends_gaps.md)로 옮겼다.

- [검증 원장에서 찾은 연구 공백](../research/gaps/99_robotics_trends_gaps.md#검증-원장에서-찾은-연구-공백)
- [실물 장비를 기준으로 다시 찾은 연구 공백](../research/gaps/99_robotics_trends_gaps.md#실물-장비를-기준으로-다시-찾은-연구-공백)
- [재표적화한 원격조작 자료에 남는 조작자 특성이 학습한 전신 정책의 조작자 불변성을 깨는가](../research/gaps/99_robotics_trends_gaps.md#신호) (2026-12-05)
- [가중치를 열지 않는 적응(SFT API 반복·기억 축적)이 접촉 많은 휴머노이드 과제에서 가중치 RL과 같은 숙련에 이르는가](../research/gaps/99_robotics_trends_gaps.md#신호) (2026-12-05)
- [이미지 외관만 바뀌어도 휴머노이드 전신 내비게이션이 흔들리는 장면 단서 의존을 어떻게 측정하는가](../research/gaps/99_robotics_trends_gaps.md#신호) (2026-12-05)

## 1. 접촉 조작과 촉각

**흐름.** 손의 자유도가 늘면서 좋은 파지 자세를 생성하는 연구와 파지 이후 접촉을 유지하는 연구가 나뉜다. GraspQP는 힘 폐쇄를 최적화하고, Dexonomy와 DexEvolve는 서로 다른 파지 유형과 초기 자세를 확보하려 한다. CGP는 미래 촉각·로봇 상태를 순응 제어 목표에 연결한다. FARM은 자세·폭·힘을 함께 출력한다. Minimalist Compliance Control은 전류·전압으로 외력을 추정하는 비교 기준을 제시한다. [GraspQP, CoRL 2025](https://proceedings.mlr.press/v305/zurbrugg25a.html) · [Dexonomy, RSS 2025](https://roboticsproceedings.org/rss21/p105.html) · [DexEvolve, RSS 2026](https://roboticsproceedings.org/rss22/p059.html) · [CGP, RSS 2026](https://roboticsproceedings.org/rss22/p005.html) · [FARM, ICRA 2026](https://ieeexplore.ieee.org/abstract/document/11695850) · [Minimalist Compliance Control, RSS 2026](https://roboticsproceedings.org/rss22/p123.html)

**공백과 후속 연구.** [gap 신호](../research/gaps/99_robotics_trends_gaps.md#1-접촉-조작과-촉각)

## 2. 시연 수집과 실세계 학습

**흐름.** UMI와 DexUMI는 사람의 움직임을 로봇이 학습할 수 있는 형식으로 기록하며, EgoVerse와 BiDemoSyn은 각각 여러 기관의 수집과 적은 초기 시연에서 파생 시연을 만드는 비용을 다룬다. HIL-SERL과 Sirius는 배포·훈련 중 사람의 개입을 학습 자료로 활용한다. 자율 수집을 더 많이 돌리는 접근이 같은 노력의 추가 사람 시연보다 항상 유리하지 않다는 CoRL 초기 비교도 있다. [UMI, RSS 2024](https://roboticsproceedings.org/rss20/p045.html) · [DexUMI, CoRL 2025](https://proceedings.mlr.press/v305/xu25b.html) · [EgoVerse, RSS 2026](https://roboticsproceedings.org/rss22/p092.html) · [BiDemoSyn, RSS 2026](https://roboticsproceedings.org/rss22/p001.html) · [HIL-SERL, Science Robotics 2025](https://doi.org/10.1126/scirobotics.ads5033) · [Sirius, IJRR](https://doi.org/10.1177/02783649241273901) · [Autonomous Robot Data Collection, CoRL 2024](https://proceedings.mlr.press/v270/mirchandani25a.html)

**공백과 후속 연구.** [gap 신호](../research/gaps/99_robotics_trends_gaps.md#2-시연-수집과-실세계-학습)

## 3. 시뮬레이션, 시스템 식별과 실기 전이

**흐름.** 시뮬레이션의 사실성에는 외관, 접촉, 구동계, 제어 지연이 포함된다. RE3SIM은 장면 재구성과 물리 시뮬레이션을 결합한다. ASAP은 구동 동역학 차이를 보완하고, SPI-Active는 어떤 실기 동작을 수행해야 파라미터가 잘 식별되는지 다룬다. Tune to Learn은 위치 제어 gain의 선호 조건이 학습 및 전이 방식에 따라 달라짐을 보여준다. SPiDR는 시뮬레이션 파라미터 불확실성을 안전 제약에 반영한다. [RE3SIM, ICRA 2026](https://ieeexplore.ieee.org/abstract/document/11695858) · [ASAP, RSS 2025](https://roboticsproceedings.org/rss21/p066.html) · [SPI-Active, CoRL 2025](https://proceedings.mlr.press/v305/sobanbabu25a.html) · [Tune to Learn, RSS 2026](https://roboticsproceedings.org/rss22/p139.html) · [SPiDR, NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/82eb7f4f7377fc5dc81ca85fc90fa735-Abstract-Conference.html)

**공백과 후속 연구.** [gap 신호](../research/gaps/99_robotics_trends_gaps.md#3-시뮬레이션-시스템-식별과-실기-전이)

## 4. 휴머노이드와 이동 조작

**흐름.** WoCoCo의 순차 접촉, HugWBC의 전신 명령, X-Loco의 이동·넘어짐 회복 통합이 이어진다. FALCON은 외력과 토크 제한을 고려하고, FT-WBC는 특정 구동기 고장을 포함한 전신 제어를 비교했다. PADP와 같이 학습된 이동 행동을 접촉 제약을 만족하는 전신 동역학 변수로 바꿔 기존 제어와 연결하는 흐름도 있다. [WoCoCo, CoRL 2024 행사](https://proceedings.mlr.press/v270/zhang25a.html) · [HugWBC, RSS 2025](https://roboticsproceedings.org/rss21/p067.html) · [X-Loco, RSS 2026](https://roboticsproceedings.org/rss22/p022.html) · [FALCON, L4DC 2026](https://proceedings.mlr.press/v331/zhang26a.html) · [FT-WBC, CoRL 2026](https://openreview.net/forum?id=mjvsJNQuFV) · [PADP, RA-L 2026](https://ieeexplore.ieee.org/abstract/document/11692614/) · [HWC-Loco, ICLR 2026](https://iclr.cc/virtual/2026/poster/10011640)

**공백과 후속 연구.** [gap 신호](../research/gaps/99_robotics_trends_gaps.md#4-휴머노이드와-이동-조작)

## 5. 상태 추정, 지도와 관측 선택

**흐름.** MASt3R-SLAM이 3D prior를 dense SLAM에 사용했고 DROID-SLAM in the Wild는 불확실성으로 동적 장면을 다룬다. Dr-BA는 레이더 측정에서 직접 최적화하고, 2Fast-2Lamaa는 연속 거리장으로 대규모 LiDAR 기록을 평가한다. Boreas-RT는 더 어려운 실제 경로에서 기존 위치 추정 성능이 저하되는 사례를 제공한다. 위치 추정 정확도와 안전 행동을 직접 연결하는 지도 연구도 이미 있다. [MASt3R-SLAM, CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Murai_MASt3R-SLAM_Real-Time_Dense_SLAM_with_3D_Reconstruction_Priors_CVPR_2025_paper.html) · [DROID-SLAM in the Wild, CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_DROID-SLAM_in_the_Wild_CVPR_2026_paper.html) · [Dr-BA, RSS 2026](https://roboticsproceedings.org/rss22/p046.html) · [2Fast-2Lamaa, IJRR](https://doi.org/10.1177/02783649261451003) · [Certifiably-Correct Mapping, RSS 2025](https://roboticsproceedings.org/rss21/p007.html)

**공백과 후속 연구.** [gap 신호](../research/gaps/99_robotics_trends_gaps.md#5-상태-추정-지도와-관측-선택)

## 6. 계획, 제어와 안전

**흐름.** Neural CBF와 MPC를 연결해 짧은 예측 지평 너머의 안전을 다루는 연구, 분포 변화와 반응형 환경을 포함하는 conformal 계획, 사건 기반 재계획이 있다. CERT-Replan은 위험을 신호로 재계획 시점을 정하고 실기에서 계산 가능성을 확인했다. 원문의 보장 범위는 평가한 유한 지평이며, 시뮬레이션의 장애물은 서로를 피하지만 로봇 행동에는 반응하지 않는다. 다른 L4DC 연구는 이미 반응형 환경을 직접 대상으로 삼는다. [Safe Beyond the Horizon, RSS 2025](https://roboticsproceedings.org/rss21/p112.html) · [Crowd Navigation, CoRL 2025](https://proceedings.mlr.press/v305/yao25a.html) · [Interactive Safe Planning, L4DC 2026](https://proceedings.mlr.press/v331/mirzaeedodangeh26a.html) · [CERT-Replan, §6·부록 G](https://arxiv.org/html/2610.09302)

**공백과 후속 연구.** [gap 신호](../research/gaps/99_robotics_trends_gaps.md#6-계획-제어와-안전)

## 7. 지상 현장 로봇

**흐름.** 지형의 표면 모양을 추정하는 것에서 마찰·통과 비용·차량 동역학을 계획 입력으로 쓰는 방향이 보인다. TravSUITE와 AnyNav는 이 연결을 각각 지도와 마찰 학습으로 다뤘다. 현장 응용에서는 건설 현장 지게차 ADAPT, 서로 다른 유압 장비에서 비교한 굴착기 제어처럼 실제 작업 조건을 포함하는 경우가 있다. 오프로드 동역학 연구는 어려운 장면을 따로 발굴했으며 지도를 조회하는 계산 비용도 보고했다. [TravSUITE, RSS 2026](https://roboticsproceedings.org/rss22/p070.html) · [AnyNav, IJRR](https://doi.org/10.1177/02783649261496456) · [ADAPT, Journal of Field Robotics](https://doi.org/10.1002/rob.70321) · [Off-road Dynamics, CoRL 2026 §5–6](https://arxiv.org/html/2610.22900) · [T-CBF, IROS 2025](https://ieeexplore.ieee.org/abstract/document/11247669)

**공백과 후속 연구.** [gap 신호](../research/gaps/99_robotics_trends_gaps.md#7-지상-현장-로봇)

## 8. 다중 로봇과 통신 제약

**흐름.** 비동기 조립 APEX-MR, 달 표면·용암 동굴을 모사한 이종 로봇 협업, 제한된 네트워크에서의 Commerge가 각각 작업 순서, 플랫폼 역할, 지도 전송을 다룬다. Science Robotics의 swarm 연구에는 작은 구조화 정책이 연속 행동 기준보다 실기 전이에서 유리한 비교도 있다. 복잡한 다중 로봇 정책이 필요하다는 가설을 세울 때 간단한 분산 규칙이 중요한 대안이다. [APEX-MR, RSS 2025](https://roboticsproceedings.org/rss21/p098.html) · [Planetary Skylight and Lava Cave, Science Robotics 2025](https://doi.org/10.1126/scirobotics.adj9699) · [Commerge, IJRR](https://doi.org/10.1177/02783649261464202) · [Structural Bias for Robot Swarms, Science Robotics 2026](https://doi.org/10.1126/scirobotics.adw4624) · [Fault-Tolerant Multimodal Localization, T-RO 2026](https://ieeexplore.ieee.org/abstract/document/11551518)

**공백과 후속 연구.** [gap 신호](../research/gaps/99_robotics_trends_gaps.md#8-다중-로봇과-통신-제약)

## 9. 변형체 조작

**흐름.** AdaptiGraph는 몇 번의 상호작용으로 물성을 적응시키고 JIGGLE은 고정 경계의 능동 추정을 다룬다. PGND와 생성 동역학 기반 MPC는 부분 관측을 다룬다. 단순 줄 모형 기반 작업 오차 보정도 실기에서 성립한다. CORD-SLS는 줄과 천에서 강건 MPC와 불확실성 보정을 결합한다. 모델이 정교해질수록 적은 시도나 낮은 손상으로 이어지는지 같은 작업에서 비교할 필요가 있다. [AdaptiGraph, RSS 2024](https://arxiv.org/html/2407.07889) · [JIGGLE, RSS 2024](https://roboticsproceedings.org/rss20/p007.html) · [PGND, RSS 2025](https://roboticsproceedings.org/rss21/p036.html) · [Task-Level ILC, RSS 2026](https://roboticsproceedings.org/rss22/p126.html) · [CORD-SLS, CoRL 2026](https://arxiv.org/html/2606.14188)

**공백과 후속 연구.** [gap 신호](../research/gaps/99_robotics_trends_gaps.md#9-변형체-조작)

## 10. 하드웨어, 소프트 로봇과 공동 설계

**흐름.** 파라미터화한 손 설계, 능동 손바닥, 기저부 힘을 이용한 연속체 상태 추정은 센싱·구동을 기구 구조에서 바꾸는 예다. 부서지기 쉬운 식품에서는 말단 장치와 제어를 함께 최적화했고, motion-conditioned co-design은 제한된 시제품 실험까지 했다. 부품을 추가해 얻는 안정성·정확도와 제어 복잡도·제작 비용을 함께 측정해야 비교가 가능하다. [Open Parametric Hand Design, Science Robotics 2025](https://doi.org/10.1126/scirobotics.ads6437) · [Active Palm, Science Robotics 2026](https://doi.org/10.1126/scirobotics.aei2046) · [Continuum State Estimation, IJRR](https://doi.org/10.1177/02783649261483674) · [Latent Diffeomorphic Co-Design, RSS 2026](https://roboticsproceedings.org/rss22/p195.html) · [Transformer Transformer, CoRL 2026](https://arxiv.org/html/2607.25798)

**공백과 후속 연구.** [gap 신호](../research/gaps/99_robotics_trends_gaps.md#10-하드웨어-소프트-로봇과-공동-설계)

## 11. 사람과 로봇의 협업, 보조와 의료

**흐름.** Just-Right Assistance는 사용자의 도달 가능 범위를 추정하고, 휠체어 shared control 연구는 단순한 결정 규칙과 사용자별·과제별 효과를 비교했다. IMPLIED는 사람 피드백을 고정 규칙으로 해석할 때 생기는 차이를 봤다. 보행 보조에서는 시뮬레이션에서 학습한 외골격 제어, 재활 현장에서는 치료사와 사용자의 운동을 연결하는 제어를 각각 평가했다. 실험 참가자·환자 특성과 의료 평가의 범위가 달라 직접 비교에 주의한다. [Just-Right Assistance, RSS 2026](https://roboticsproceedings.org/rss22/p119.html) · [Wheelchair Shared Control, RSS 2026](https://roboticsproceedings.org/rss22/p120.html) · [IMPLIED, CoRL 2026 §5·7](https://arxiv.org/html/2609.13982) · [Exoskeleton Assistance, Nature 2024](https://www.nature.com/articles/s41586-024-07382-4) · [Therapist–Exoskeleton–Patient, Science Robotics 2026](https://doi.org/10.1126/scirobotics.adz9628)

ACM THRI에서도 보조 급식 연구의 신뢰도·수용성 증가와 행성 탐사 협업 연구의 신뢰도 조건 차이 미검출이 함께 나타난다. 과제별 사용성과 실제 작업 안전, 자기보고 신뢰도를 분리할 이유다. [Assistive Feeding, ACM THRI 2025](https://doi.org/10.1145/3758103) · [Planetary Exploration Teaming, ACM THRI 2026](https://doi.org/10.1145/3822499)

**공백과 후속 연구.** [gap 신호](../research/gaps/99_robotics_trends_gaps.md#11-사람과-로봇의-협업-보조와-의료)

## 12. 공중·수중 및 특수 플랫폼

**흐름.** 작은 비행체의 실시간 LiDAR 계획, 공중 플랫폼과 로봇 팔의 결합을 조사하는 AM-Bench, 수상 환경의 예측 계획, 수중 다중 SLAM이 대표적이다. 특수 플랫폼에서는 같은 팔이라도 기체와 하중 사이의 동역학, 센서의 거리·시야, 통신이 바뀐다. AM-Bench는 단일 멀티로터의 강체 팔이 중심이며 협업 운반이나 연성 기구는 별도 문제로 남긴다. [Safety-Assured MAV Navigation, Science Robotics 2025](https://doi.org/10.1126/scirobotics.ado6187) · [AM-Bench, CoRL 2026 §4.4·6](https://arxiv.org/html/2609.00641) · [Predictive USV Navigation, Journal of Field Robotics](https://doi.org/10.1002/rob.22612) · [Cooperative UAV Field Evaluation, Journal of Field Robotics 2026](https://onlinelibrary.wiley.com/doi/10.1002/rob.70248) · [Electro-SLAM, IJRR](https://doi.org/10.1177/02783649251414426)

**공백과 후속 연구.** [gap 신호](../research/gaps/99_robotics_trends_gaps.md#12-공중수중-및-특수-플랫폼)

## 본문에서 확인한 비교 경계

| 비교 논문 | 대조 구간 | 후속 질문에 중요한 확인 내용 |
|---|---|---|
| [CERT-Replan](https://arxiv.org/html/2610.09302) | §6·부록 G | 유한 지평에서의 위험 경계다. 실기 주행의 장애물은 가상이며 시뮬레이션 상대는 로봇에 반응하지 않는다. |
| [CORD-SLS](https://arxiv.org/html/2606.14188) | §6 | 변형체 MPC에 부드러운 접촉 모델과 인식 오차 보정을 결합한다. 안전 확률의 범위는 고려한 모델·오차 집합에 의존한다. |
| [HumanoidMimicGen](https://arxiv.org/html/2605.27724) | §6.1·7 | 수동 skill 분절, 작업 순서와 성공 조건의 설계가 파생 시연을 제한한다. |
| [FT-WBC](https://arxiv.org/html/2606.24466) | §4.3·6 | 실기 pick-and-place 보정에서 단일 구동기 고장을 다뤘으며 걸으며 조작하는 조건은 후속이다. |
| [Robots as Tokens](https://arxiv.org/html/2606.15550) | §5.3·7 | 일부 지도에서 교착에 빠졌을 때 탈출 시연 부족과 시야 범위의 한계가 남는다. |
| [ExpertGen](https://arxiv.org/html/2603.15956) | §7·부록 C.3 | 시뮬레이션에서 행동 prior를 보정한 뒤 Franka·평행 그리퍼·세 카메라 구성으로 실기 전이를 평가했다. |
| [Transformer Transformer](https://arxiv.org/html/2607.25798) | §5 | 시뮬레이션의 서로 다른 기구 설계 비교와 실기 제작을 통한 검증의 범위를 구별한다. |
| [WARP-RM](https://arxiv.org/html/2606.28320) | §5·부록 D | 실제 역행 감독을 대신한 역재생, 단일 양팔 플랫폼, 수집 행동 범위가 한계다. |
| [SEED-UMI](https://arxiv.org/html/2609.11753) | 평가 프로토콜·§7 | 같은 외골격을 활용해도 다른 손의 링크 구조와 관절 범위에 맞춘 기구·보정 작업이 남는다. |
| [DexCraft 연구](https://arxiv.org/html/2606.30749) | §8 | 수동 하위 목표 라벨, 각 과제의 단일 물체 instance, 시뮬레이션 시연 방식 때문에 실기 일반화의 범위가 제한된다. |
| [Blind Dexterous Grasping](https://arxiv.org/html/2606.11767) | §5 | 접촉 이후 파지점을 안정화하지 못해 빈 파지나 들어올릴 때 미끄러지는 실패가 남는다. |
| [IMPLIED](https://arxiv.org/html/2609.13982) | §5.2·7 | 실제 협업 실험과 선호 특징의 종류를 미리 알고 가중치를 추정하는 가정을 확인했다. |
| [Off-road Dynamics](https://arxiv.org/html/2610.22900) | §6 | 실기 자료 수집 비용과 지도 조회·보간 시간의 증가가 강한 이동 성능과 함께 보고된다. |
| [AM-Bench](https://arxiv.org/html/2609.00641) | §4.4·6 | 실기는 시뮬레이션 거동과 한 학습 경로의 확인이며 범위는 단일 강체 팔을 단 멀티로터다. |
| [Simulator-in-the-Loop Cloth](https://arxiv.org/html/2606.24552) | §6 | 옷의 메시 복원과 real-to-sim 보정이 새 옷마다 필요하며 rollout 예산이 제어율을 제한한다. |
| [TARC](https://arxiv.org/html/2510.23176) | §4·7 | 하나의 공통 유지 시간으로 제어하며 짧은 실험에서 에너지 절약은 직접 측정하지 않았다. 명시적 안전 제약은 별도다. |
| [AdaptiGraph](https://arxiv.org/html/2407.07889) | §IV | 물성 변화에 대한 예측, 실기 몇 회 탐색의 식별, 계획 이득을 구별해 평가한다. |
| [PGND](https://arxiv.org/html/2506.15680) | §V | 일정한 입자 수를 가정하며 짧은 관측 이력으로 물성을 암묵적으로 추정한다. |
| [Exoskeleton Assistance](https://pmc.ncbi.nlm.nih.gov/articles/PMC11344585/) | Discussion | 실측할 수 있는 웨어러블 센서 신호만 제어 입력에 사용하고 근육 상태 등의 모의 변수를 분리한다. |
| [HIL-SERL](https://arxiv.org/html/2410.21845) | §6 | 실세계 RL의 작동 범위를 학습 설계·과제·인간 개입 속에서 해석한다. |
| [RE3SIM](https://arxiv.org/html/2502.08645) | §IV·IV-A | 실기 검증은 Franka 평행 그리퍼와 손목·외부 카메라 구성을 사용한다. |
