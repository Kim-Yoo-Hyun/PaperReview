# Insights — HuRo: Robotizing Human Videos for Scalable VLA Pretraining

> Canonical metadata: [01_overview.md](./01_overview.md).
> Evidence maturity: `FULL_TEXT_CHECKED`. 2026-12-11, arXiv v5 §3.1–§3.2, §4.1–§4.5, §6 한계, 부록 A.1·B·F.2·F.3·G.2·G.3. [서지와 저자](https://arxiv.org/abs/2609.10706) · [본문](https://arxiv.org/html/2609.10706v5)

## Paper-supported conclusion

파이프라인은 세 단계다. (1) 주석: 카메라 궤적과 손 자세를 추정하고 조작 구간을 고른다. (2) 행동 변환: PyRoKi IK로 손끝 위치·손 구조 방향·자기중심 시점 일관성 항을 맞춘다. 먼저 희소 시점에서 chunk 단위 세계→로봇 기저 정렬(3D 이동과 yaw)을 함께 풀고, 정렬을 고정한 뒤 전체 관절 궤적을 시간 평활 항과 함께 다시 푼다. 행동 라벨은 a_t = s_{t+1}이고, 접촉·자기충돌 항은 없다(부록 G.2, §6). (3) 시각 변환: SAM2·Detectron2로 사람 팔을 지우고 ProPainter로 메운 뒤, 같은 정렬 변환을 적용한 카메라와 재표적화한 관절값으로 Isaac Sim에서 로봇을 렌더링해 덧씌운다(§3.1.3, 부록 G.3). 다섯 자료원(EgoDex 56%, EgoVerse 27%, Ego4D 10%, Ego10K 6%, EPIC-Kitchens 2%)에서 약 63만 에피소드, 1.42억 프레임(약 1,317시간)을 만들었다. 정책은 GR00T-N1.6-3B 구조이고 VLM은 공식 체크포인트, 행동 head는 새로 초기화한다. 행동 chunk는 40 step이며, 손목은 현재 손목 자세 기준 상대 목표(이동과 6D 회전), 손은 절대 관절 목표다. 사전학습 8만 step(batch 2048), 하류 미세조정 3만 step(batch 128)이다(§3.2). [원문 및 평가 절](https://arxiv.org/html/2609.10706v5)

## Researcher interpretation

목표 트리 T3-C4(사전학습 원천 구성이 대상 기체로의 전이에 주는 영향)의 하위 노드 T4-C4a(재표적화한 사람 영상의 관측–행동–물체 정합)의 대표 논문이다. 사람 영상을 관측·행동 공동 robotization으로 VLA 사전학습 자료로 만든 가장 큰 규모의 측정이며, 손끝 잔차(21.2 mm)와 '품질 수준의 영향은 미탐구'라는 한계가 블라인드 스팟 BS-003의 핵심 근거라 등록한다.

- 정책 구조와 VLM 초기화: GR00T-N1.6-3B(행동 head는 새로 초기화). 직접 미세조정한 GR00T N1.6을 참고 모델로도 보고한다(§3.2, §4.1). [pr-0918 · 원문](https://arxiv.org/html/2609.10706v5)
- 공개 체크포인트에서 직접 미세조정한 참고 모델 π0.5(§4.1, 그림 3(c)). [pr-0061 · 원문](https://arxiv.org/html/2609.10706v5)
- 비교 자료원 I2V + IDM을 DreamGen 방식으로 만들었다(§4.5). [pr-0870 · 원문](https://arxiv.org/html/2609.10706v5)
- 다섯 자료원 중 하나이며 프레임 기준 약 56%를 차지한다. 카메라·손 자세 진단의 기준 주석으로도 쓴다(§3.1.4, 부록 F.3). [pr-1205 · 원문](https://arxiv.org/html/2609.10706v5)

## 최소 비교 실험

정답 행동을 아는 시뮬레이션 시연에서 손끝 오프셋 δ를 넣되, 행동만 옮기는 조건, 행동과 렌더링한 로봇을 함께 옮기고 물체는 그대로 두는 조건(HuRo 오버레이 상황), 물체까지 함께 옮기는 조건을 같은 δ로 비교해, 미세조정한 VLA의 성공률과 파지 오차가 어느 조건에서 δ에 따라 달라지는지 본다.
