# Method — HuRo: Robotizing Human Videos for Scalable VLA Pretraining

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-11, arXiv v5 §3.1–§3.2, §4.1–§4.5, §6 한계, 부록 A.1·B·F.2·F.3·G.2·G.3. [서지와 저자](https://arxiv.org/abs/2609.10706) · [본문](https://arxiv.org/html/2609.10706v5)

## 관측과 출력

입력은 robotized 자기중심 RGB 영상, chunk 단위 언어 지시, 로봇 상태다. 출력은 40 step 행동 chunk로, 양손의 손목 상대 목표와 손 관절 절대 목표다. 평가 기체 ALLEX는 7자유도 팔 둘과 15자유도 손 둘을 가진 양팔 dexterous 로봇이며, 목·허리는 고정한다(부록 A.1).

## 학습·실행 방법

파이프라인은 세 단계다. (1) 주석: 카메라 궤적과 손 자세를 추정하고 조작 구간을 고른다. (2) 행동 변환: PyRoKi IK로 손끝 위치·손 구조 방향·자기중심 시점 일관성 항을 맞춘다. 먼저 희소 시점에서 chunk 단위 세계→로봇 기저 정렬(3D 이동과 yaw)을 함께 풀고, 정렬을 고정한 뒤 전체 관절 궤적을 시간 평활 항과 함께 다시 푼다. 행동 라벨은 a_t = s_{t+1}이고, 접촉·자기충돌 항은 없다(부록 G.2, §6). (3) 시각 변환: SAM2·Detectron2로 사람 팔을 지우고 ProPainter로 메운 뒤, 같은 정렬 변환을 적용한 카메라와 재표적화한 관절값으로 Isaac Sim에서 로봇을 렌더링해 덧씌운다(§3.1.3, 부록 G.3). 다섯 자료원(EgoDex 56%, EgoVerse 27%, Ego4D 10%, Ego10K 6%, EPIC-Kitchens 2%)에서 약 63만 에피소드, 1.42억 프레임(약 1,317시간)을 만들었다. 정책은 GR00T-N1.6-3B 구조이고 VLM은 공식 체크포인트, 행동 head는 새로 초기화한다. 행동 chunk는 40 step이며, 손목은 현재 손목 자세 기준 상대 목표(이동과 6D 회전), 손은 절대 관절 목표다. 사전학습 8만 step(batch 2048), 하류 미세조정 3만 step(batch 128)이다(§3.2).

- 정책 구조와 VLM 초기화: GR00T-N1.6-3B(행동 head는 새로 초기화). 직접 미세조정한 GR00T N1.6을 참고 모델로도 보고한다(§3.2, §4.1). [pr-0918 · 원문](https://arxiv.org/html/2609.10706v5)
- 공개 체크포인트에서 직접 미세조정한 참고 모델 π0.5(§4.1, 그림 3(c)). [pr-0061 · 원문](https://arxiv.org/html/2609.10706v5)
- 비교 자료원 I2V + IDM을 DreamGen 방식으로 만들었다(§4.5). [pr-0870 · 원문](https://arxiv.org/html/2609.10706v5)
- 다섯 자료원 중 하나이며 프레임 기준 약 56%를 차지한다. 카메라·손 자세 진단의 기준 주석으로도 쓴다(§3.1.4, 부록 F.3). [pr-1205 · 원문](https://arxiv.org/html/2609.10706v5)
