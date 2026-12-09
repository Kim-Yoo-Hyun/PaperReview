# 블라인드 스팟 선별 기록

`/blindspot`이 찾은 후보와 탈락 이유, 그리고 L2 토픽·L3 연구에서 발견해 올린 새 실패를 날짜순으로 적는다. 진단 파일(`BS-XXX.md`)은 이 폴더에 두고, 형식은 `.claude/skills/blindspot/templates/blindspot.md`를 따른다.

| 날짜 | 노드 | 후보 실패(조건 축·행동·정도) | 출처 | 분류 | 결과 |
|---|---|---|---|---|---|
| 2026-12-05 | T3-D1 | VLM 기반 0.45B flow VLA(SmolVLA)·LIBERO-10 7과제·사람 개입 없는 Flow-SDE PPO·환경 14개·200 iteration: 어느 노이즈 설정도 BC(0.648)를 넘지 못하고, 고정 노이즈 3시드 중 2개·학습 노이즈 3시드 모두에서 과제 붕괴 | `/blindspot`, [pr-1261](../../2026/arXiv/2026_arXiv_Uncertainty-Gated-Exploration-Noise-Suppresses-Task-Collap/04_evaluation.md) 표 1 | known-limitation | BS-001 작성 |
| 2026-12-05 | T3-D1 | 같은 RL 전문가 자료로 SFT해도 VLM 사전학습이 없는 소형 Octo가 7B OpenVLA보다 낮음(50/80 대 73/80) | `/blindspot`, [pr-0886](../../2025/RSS/2025_RSS_RLDG-Robotic-Generalist-Policy-Distillation-via-Reinforcem/04_evaluation.md) p.6–8 | candidate | 탈락(RL 갱신이 아니라 증류 흡수의 차이. BS-001의 H1 근거로만 씀) |
| 2026-12-05 | T3-D1 | 소형 비-VLM 정책(Octo-small)의 온라인 RL 성공이 사람 개입·BC 손실 조건에서만 보고됨 | `/blindspot`, [pr-0885](../../2025/RSS/2025_RSS_ConRFT-A-Reinforced-Fine-tuning-Method-for-VLA-Models-via/03_method.md) p.5, 원문 §V | known-limitation | 탈락(독립 실패가 아니라 BS-001의 대조 조건. 신호 공급원 혼입으로 §4에 기록) |
| 2026-12-05 | T3-D1 | 잔차 RL 계열이 기반 VLA를 동결해 기반 정책 자체는 개선하지 않음 | `/blindspot`, pr-1095·pr-1091·pr-1092·pr-1012 노트 | candidate | 탈락(실패가 아니라 설계 선택. 1B 이하 직접 갱신에 대한 정보 없음으로 BS-001 §4에 기록) |
| 2026-12-05 | T3-D1 | 7B OpenVLA의 시뮬레이션 RL 이득이 실물 1과제에서 SFT와 같음(8/10 대 8/10) | `/blindspot`, [pr-0958](../../2026/RSS/2026_RSS_RLux-VLA-A-Unified-and-Efficient-Framework-for-Reinforceme/04_evaluation.md) p.9 | candidate | 보류(D1이 아니라 시뮬레이션→실물 범위. 실물 1과제·10회라 판단 불가, P3·T3-D5에서 다시 봄) |
| 2026-12-07 | T3-A5(이날 추가) | 같은 추론 지연 예산(π0.5 1회 호출)에서 1B 이하 flow VLA의 다중 표본·선택이 대형 단발 성공률에 못 미칠 것(LIBERO-10, 미관측) | `/blindspot` 두 번째 후보 비교(BS-001 외 후보 3개 중 사용자가 B 선택), 12-05 조사의 빈 곳 · [arXiv:2611.29553](https://arxiv.org/abs/2611.29553) 정독 · pr-1232·pr-0694·pr-0704·pr-0900·pr-1238 원문 | candidate | BS-002 작성(motivation: 실패 `[관측]` 0. 선택기·표본 수축 원인이 2B 이상에서 이미 진단되어 새로움을 중하로 내림. "오라클 상한이 대형 N=1보다 낮으면 kill"을 실험 전에 고정) |
| 2026-12-07 | T3-A1 | 1B 이하 VLA가 같은 장면의 반사실 지시를 무시하고, 지시 문자열의 표면 변화에는 과민함(LIBERO-Goal·LIBERO-Plus 언어 축. 크기 의존은 미측정) | 두 번째 후보 비교 1순위 · pr-0268·pr-0117·pr-0746·pr-0814·pr-1054 노트 | candidate | 보류(BS-003 후보). 공개 체크포인트(SmolVLA 0.45B·Evo-1 0.77B·π0.5 3B)는 크기와 함께 VLM·사전학습 자료·action head 구조가 달라 크기 효과를 가를 수 없다(T3-A2를 뺀 이유와 같음). 확인 항목: 같은 계열 안에서 크기만 다른 체크포인트가 있는가 — pr-0268 TinyVLA(422M·740M·1.3B, 가중치 공개 여부 미확인)부터 본다. 경쟁 논문 pr-1175·pr-1117·pr-1033·pr-1155는 초록만 확인 |
| 2026-12-07 | T3-E1 | 2D 대비 3D 입력의 이득이 모델 크기(1B 이하 대 3B)에 따라 달라지는지 미측정 | 두 번째 후보 비교 3순위 · pr-0168·pr-0272·pr-0097 노트 | candidate | 보류(존재 확인에 학습 8–12회, 100–200+ GPU-시간이 필요해 비용 최대. pr-1226·Evo-Depth(arXiv:2605.14950)를 확인한 뒤 다시 봄) |
| 2026-12-07 | T3-B1 | 접촉·외란 뒤 첫 수정 명령까지의 반응 지연 지표가 논문 간 비교 불가 | 두 번째 후보 비교, 12-05 조사의 빈 곳 | candidate | 탈락(실현 가능성·흥미 모두 B에 밀림. 기여가 지표 정의라 원인 진단이 약하고, 카메라·구동 지연과 접촉 사건은 시뮬레이션으로 재현되지 않음. 과거 "실행 지연·적응형 chunk"가 차별성 부족으로 종료됨) |
| 2026-12-07 | T3-D2 | 배포용 보상·성공 판정기의 과제별 오탐·미탐 | 두 번째 후보 비교 | candidate | 탈락(두 축 모두 B에 밀리고, 가치가 T2-D에 묶여 t03 결과와 함께 움직임) |
| 2026-12-07 | T3-C2 | G1 WBC 경계에서 정책 기여와 제어기 기여가 갈리지 않음 | 두 번째 후보 비교 | candidate | 탈락(G1 시뮬레이션·WBC 인프라가 없고 HUMANO·LocoManiLab이 미등록. 실현 가능성 최저) |
| 2026-12-07 | T3-B3 | 같은 GPU에서 학습하는 동안 추론 지연이 늘어남 | 두 번째 후보 비교, TODO의 다음 후보 | candidate | 탈락(GPU 스케줄링 문제라 흥미가 낮고, T2-D가 성립해야 의미가 있음) |
| 2026-12-07 | T3-A2 | 교란·Hard 설정에서 소형의 하락폭이 대형보다 큼 | 두 번째 후보 비교 | candidate | 탈락(공개 체크포인트로는 크기 효과와 자료·증강 효과를 가를 수 없음(T3-A3과 교락). 언어 축은 T3-A1 후보에 흡수) |
| 2026-12-08 | T3-A5 | (결정 기록) motivation인 BS-002의 존재 확인 측정을 어디서 돌릴지 | 사용자 결정 | — | 이번에 한해 t04로 진행한다(규칙은 추가하지 않음). [BS-002](./BS-002.md) §7의 단계 0만, 13 GPU-시간 상한(같은 날 10에서 올림). N* < 2나 G < 10%p면 그 자리에서 멈춘다. kill 기준은 §7 그대로. t03 판정과 BS-001 O6 측정 다음에 실행 |

- 출처: `/blindspot`, 또는 올린 곳(`02_research/00_topics/tNN`, `02_research/NN_rN`)과 근거 위치
- 분류: `candidate`, `known-limitation`, `addressed`
- 결과: `BS-XXX 작성`, `탈락(이유)`, `보류(필요한 근거)`

L3 결과로 진단이 바뀌었을 때를 포함한 층 사이의 되먹임 규칙은 [공통 규칙](../../../CLAUDE.md#연구-3층-지도)에 있다.
