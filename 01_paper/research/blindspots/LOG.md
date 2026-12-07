# 블라인드 스팟 선별 기록

`/blindspot`이 찾은 후보와 탈락 이유, 그리고 L2 토픽·L3 연구에서 발견해 올린 새 실패를 날짜순으로 적는다. 진단 파일(`BS-XXX.md`)은 이 폴더에 두고, 형식은 `.claude/skills/blindspot/templates/blindspot.md`를 따른다.

| 날짜 | 노드 | 후보 실패(조건 축·행동·정도) | 출처 | 분류 | 결과 |
|---|---|---|---|---|---|
| 2026-12-05 | T3-D1 | VLM 기반 0.45B flow VLA(SmolVLA)·LIBERO-10 7과제·사람 개입 없는 Flow-SDE PPO·환경 14개·200 iteration: 어느 노이즈 설정도 BC(0.648)를 넘지 못하고, 고정 노이즈 3시드 중 2개·학습 노이즈 3시드 모두에서 과제 붕괴 | `/blindspot`, [pr-1261](../../2026/arXiv/2026_arXiv_Uncertainty-Gated-Exploration-Noise-Suppresses-Task-Collap/04_evaluation.md) 표 1 | known-limitation | BS-001 작성 |
| 2026-12-05 | T3-D1 | 같은 RL 전문가 자료로 SFT해도 VLM 사전학습이 없는 소형 Octo가 7B OpenVLA보다 낮음(50/80 대 73/80) | `/blindspot`, [pr-0886](../../2025/RSS/2025_RSS_RLDG-Robotic-Generalist-Policy-Distillation-via-Reinforcem/04_evaluation.md) p.6–8 | candidate | 탈락(RL 갱신이 아니라 증류 흡수의 차이. BS-001의 H1 근거로만 씀) |
| 2026-12-05 | T3-D1 | 소형 비-VLM 정책(Octo-small)의 온라인 RL 성공이 사람 개입·BC 손실 조건에서만 보고됨 | `/blindspot`, [pr-0885](../../2025/RSS/2025_RSS_ConRFT-A-Reinforced-Fine-tuning-Method-for-VLA-Models-via/03_method.md) p.5, 원문 §V | known-limitation | 탈락(독립 실패가 아니라 BS-001의 대조 조건. 신호 공급원 혼입으로 §4에 기록) |
| 2026-12-05 | T3-D1 | 잔차 RL 계열이 기반 VLA를 동결해 기반 정책 자체는 개선하지 않음 | `/blindspot`, pr-1095·pr-1091·pr-1092·pr-1012 노트 | candidate | 탈락(실패가 아니라 설계 선택. 1B 이하 직접 갱신에 대한 정보 없음으로 BS-001 §4에 기록) |
| 2026-12-05 | T3-D1 | 7B OpenVLA의 시뮬레이션 RL 이득이 실물 1과제에서 SFT와 같음(8/10 대 8/10) | `/blindspot`, [pr-0958](../../2026/RSS/2026_RSS_RLux-VLA-A-Unified-and-Efficient-Framework-for-Reinforceme/04_evaluation.md) p.9 | candidate | 보류(D1이 아니라 시뮬레이션→실물 범위. 실물 1과제·10회라 판단 불가, P3·T3-D5에서 다시 봄) |

- 출처: `/blindspot`, 또는 올린 곳(`02_research/00_topics/tNN`, `02_research/NN_rN`)과 근거 위치
- 분류: `candidate`, `known-limitation`, `addressed`
- 결과: `BS-XXX 작성`, `탈락(이유)`, `보류(필요한 근거)`

L3 결과로 진단이 바뀌었을 때를 포함한 층 사이의 되먹임 규칙은 [공통 규칙](../../../CLAUDE.md#연구-3층-지도)에 있다.
