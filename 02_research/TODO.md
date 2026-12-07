# 다음 연구 작업

구체적인 다음 행동만 날짜와 함께 둔다. 층별 절차는 [공통 규칙](../CLAUDE.md#연구-3층-지도), 토픽·연구 목록은 [연구 작업 공간](./README.md)에 있다. 재설정 전 TODO는 [고정 커밋](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/TODO.md)에 있다.

## 지금 (2026-12-05)

- [ ] Semantic Scholar API 무료 키를 받아 셸 환경변수 `SEMANTIC_SCHOLAR_API_KEY`로 둔다(사용자, `~/.bashrc`). 키는 저장소 파일에 적지 않는다.
- [x] [t03](./00_topics/t03/README.md) 단계 0: pr-1261 공개 체크포인트 저장소가 논문에 없다(2026-12-05 확인). 단계 1′부터 한다.
- [ ] t03 단계 1′: 재부팅 뒤 GPU·EGL 확인, 단일 GPU 구성과 시간 측정, 실행 일정·판정 수 고정까지 끝났다(2026-12-07, [smoke 계획](./00_topics/t03/smoke/README.md)). 남은 일: 계획 커밋(사용자 승인) → SFT 출발점 평가 2회 → 시드 3개 학습(각 60회 갱신)·체크포인트 평가 → P1–P3 판정과 BS-001 갱신 기록.
- [ ] t03 아이디어 조건을 정하기 전: 과제별 advantage 가중 flow VLA PPO(arXiv:2611.22878)와 미세조정 범위별 조향성(arXiv:2611.23676)을 정독해 가장 가까운 선행인지 판단한다([BS-001 갱신 기록](../01_paper/research/blindspots/BS-001.md#갱신-기록)).
- [ ] 남은 병목 노드(T3-B3, T3-A1, T3-C2, T3-D2) 가운데 다음 `/blindspot` 대상을 고른다.

## 조건이 되면

| 조건 | 할 일 |
|---|---|
| 첫 diagnosed BS로 토픽을 세울 때 | 토픽 카드를 [L2 필드](./CLAUDE.md#l2-토픽)대로 쓴다. 별도 카드 양식 파일은 두 번째 토픽에서 반복이 보이면 만든다. |
| 첫 smoke test | 실행 스크립트가 `run_meta.json`을 직접 쓰게 한다(별도 도구 없음, [실행 환경](./CLAUDE.md#실행-환경)). |
| 첫 rN의 P1 직전 | 반복 실행용 실행 래퍼와 실험 추적 도구를 도입한다. `run_meta.json` 필드는 그대로 둔다. |
| P3 진입 전 | 시뮬레이션 → 테스트베드 → 실물의 진입 조건을 정한다. 근거 후보: SIMPLER(`pr-0941`) MMRV·상관, AutoEval(`pr-1025`) 하드웨어 표류, RTC(`pr-1002`) 실제 지연, STEP(`pr-1027`) 순차 검정. `ABSTRACT_CHECKED` 논문은 본문을 확인한 뒤 쓴다. |

## 아카이브 유지

- RA-L 촉각 삽입(`pr-1254`)은 공개 본문이 없어 다축 분류가 남았다. PDF를 확보하면 분류한다. [01_paper 변경 기록](../01_paper/work/REGISTRY.md#taxonomy-batches)
- `pr-1045`(LIBERO-Plus): 원장 제목과 현재 arXiv 제목("In-depth Robustness Analysis of Vision-Language-Action Models")이 다르다. 판본을 확인하고 원장·노트를 함께 고친다.
- `pr-1199`(AC2-VLA): 코드 저장소가 404인데 원장은 공개로 기록한다. `pr-1197`도 코드 공개 여부가 출처마다 다르다. 원문 감사 원장으로 다시 확인한다.
- 원장과 노트 머리말의 근거 수준이 다르다(2026-12-05 발견): `pr-1005`·`pr-1169`·`pr-1170`·`pr-1177`은 원장 `FULL_TEXT_CHECKED`, 노트 `ABSTRACT_CHECKED`. `pr-1006`도 원장은 `FULL_TEXT_CHECKED`인데 노트 본문은 초록 수준이다. 원문 감사 원장으로 맞는 쪽을 확인해 함께 고친다.
- `pr-0958`: 원장 제목은 RLinf-VLA인데 폴더 이름은 "RLux-VLA"다. 폴더를 옮기면 원장 `folder`와 링크를 함께 고친다(옮기기 전 계획을 보인다).
- `pr-1212`(Pose-VLA): 원장 식별자에 arXiv:2602.19710이 빠져 있다. 판본을 확인하고 원장·노트를 함께 고친다.
- `pr-0885`(ConRFT) 노트에 기반 모델이 빠져 있다: 원문 §V 실험 개요는 Octo-small이다(arXiv:2502.05450v2 HTML, 2026-12-05 확인). 방법 노트에 원문 위치와 함께 적는다.
