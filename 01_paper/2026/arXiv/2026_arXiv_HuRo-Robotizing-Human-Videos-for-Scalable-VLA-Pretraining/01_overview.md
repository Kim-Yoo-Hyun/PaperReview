# HuRo: Robotizing Human Videos for Scalable VLA Pretraining

> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-11, arXiv v5 §3.1–§3.2, §4.1–§4.5, §6 한계, 부록 A.1·B·F.2·F.3·G.2·G.3. [서지와 저자](https://arxiv.org/abs/2609.10706) · [본문](https://arxiv.org/html/2609.10706v5)

- Year/Venue: 2026 / arXiv
- Authors: Jinho Jeong, Se June Joo, Jaehyun Kang, Dongyun Kim, Yena Kim, Hanjung Kim, Seon Joo Kim
- Primary track: RL, IL, offline learning, and robot data
- Tier: REFERENCE
- Tags: human-video, robotization, retargeting, VLA-pretraining, dexterous-manipulation
- Official paper: https://arxiv.org/abs/2609.10706
- Code/Project: https://3587jjh.github.io/HuRo/

## 연구 질문과 기여

사람 영상을 로봇 정책 학습에 쓰려면 관측(사람 손 대 로봇)과 행동(사람 손 움직임 대 로봇 관절) 양쪽의 embodiment 차이를 메워야 한다. 기존의 관측·행동 공동 robotization은 과제를 맞춘 소규모 설정에서만 보였고, 대규모 연구는 관측을 사람 영상 그대로 두거나 robotization을 시각 사전학습에만 썼다. 저자들은 이질적인 사람 영상 자료를 관측과 행동이 함께 로봇에 맞춰진 사전학습 자료로 쓸 수 있는지 묻는다(§1).

파이프라인은 세 단계다. (1) 주석: 카메라 궤적과 손 자세를 추정하고 조작 구간을 고른다. (2) 행동 변환: PyRoKi IK로 손끝 위치·손 구조 방향·자기중심 시점 일관성 항을 맞춘다. 먼저 희소 시점에서 chunk 단위 세계→로봇 기저 정렬(3D 이동과 yaw)을 함께 풀고, 정렬을 고정한 뒤 전체 관절 궤적을 시간 평활 항과 함께 다시 푼다. 행동 라벨은 a_t = s_{t+1}이고, 접촉·자기충돌 항은 없다(부록 G.2, §6). (3) 시각 변환: SAM2·Detectron2로 사람 팔을 지우고 ProPainter로 메운 뒤, 같은 정렬 변환을 적용한 카메라와 재표적화한 관절값으로 Isaac Sim에서 로봇을 렌더링해 덧씌운다(§3.1.3, 부록 G.3). 다섯 자료원(EgoDex 56%, EgoVerse 27%, Ego4D 10%, Ego10K 6%, EPIC-Kitchens 2%)에서 약 63만 에피소드, 1.42억 프레임(약 1,317시간)을 만들었다. 정책은 GR00T-N1.6-3B 구조이고 VLM은 공식 체크포인트, 행동 head는 새로 초기화한다. 행동 chunk는 40 step이며, 손목은 현재 손목 자세 기준 상대 목표(이동과 6D 회전), 손은 절대 관절 목표다. 사전학습 8만 step(batch 2048), 하류 미세조정 3만 step(batch 128)이다(§3.2).

## 평가 범위

ALLEX 실물 4과제(사과 집어 놓기 시연 43개, 컵 쌓기 40개, 컵라면 건네기 16개, 전자레인지 넣기 20개)를 ID·OOD로 평가한다. rollout 수는 ID/OOD 12/12, 12/24, 12/12, –/10이고, 사과 과제만 이진 성공, 나머지는 단계별 부분 점수다(부록 A.1). HuRo 0%·10%·50%·100% 사전학습에서 평균 완료 점수는 51.5%에서 80.3%로, ID는 68.1%에서 88.4%로, OOD는 34.9%에서 72.2%로 올랐다(§4.2). 오버레이를 빼고 같은 행동 라벨에 사람 영상 관측을 쓰면 ID 89.4%로 비슷하지만 OOD 55.7%로 낮다(§4.3). 별도 Diverse Pick-and-Place 과제(ID 36회, OOD 18회, 물체당 1점)에서 시각+행동 사전학습은 ID 61.1%·OOD 50.0%로 시각만 쓴 경우보다 높았다(§4.4). Masquerade식 고정 외부 파라미터 변환과 비교한 통제 실험(같은 EPIC-Kitchens 2.4M 프레임)에서 ID 75.0/80.6/86.1, OOD 50.0/61.1/63.9(Fixed-EEF / +Hand / HuRo-EEF+Hand)였다(부록 B 표 3). 파이프라인 진단: IK 뒤 손끝 잔차 중앙값 21.2 mm(2,183 표본), 관절 한계 1° 넘는 위반 없는 궤적 62.5%, 비파지 자기접촉 없는 궤적 55.2%(288 궤적), 손 자세 오차 중앙값 20.4 mm(부록 F.3). [원문 및 평가 절](https://arxiv.org/html/2609.10706v5)

## 선정 근거

목표 트리 T3-C4(사전학습 원천 구성이 대상 기체로의 전이에 주는 영향)의 하위 노드 T4-C4a(재표적화한 사람 영상의 관측–행동–물체 정합)의 대표 논문이다. 사람 영상을 관측·행동 공동 robotization으로 VLA 사전학습 자료로 만든 가장 큰 규모의 측정이며, 손끝 잔차(21.2 mm)와 '품질 수준의 영향은 미탐구'라는 한계가 블라인드 스팟 BS-003의 핵심 근거라 등록한다.
