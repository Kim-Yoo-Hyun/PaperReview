# VLA 경량화와 실행 비용 gap 신호

짝 문서(분야 정리): [04-2_vla_efficiency.md](../../synthesis/04-2_vla_efficiency.md)

맨 위 신호 표가 이 문서의 기준이다. 형식과 채우는 시점은 [research/와 synthesis/의 역할](../README.md#research-vs-synthesis) 4번에 있다.

## 신호

| 신호 | 출처 | 후속 연구 확인 | 상태 |
|---|---|---|---|

## 옮긴 절 목록

2026-12-05에 짝 문서의 열린 질문·한계·공백 절을 원문 그대로 옮겼다. 연구자 해석(`CURATION-HYPOTHESIS`)이며 재개 승인이 아니다. 그 안의 과거 후보 판정·아이디어는 [종료·보류 결과](../../../02_research/00_topics/RESULTS.md#moved-verdicts-2026-12-05)로 다시 옮기고 절 머리에 링크를 남겼다. 서술 안의 TODO·주제 index·후보 번호 참조는 고정 커밋 `1c58a04`의 [TODO](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/TODO.md)와 [연구 주제 목록](https://github.com/Kim-Yoo-Hyun/PaperReview/blob/1c58a041a604e035beaa8e2175caa43efc008385/work/research_topics/README.md) 기준이다.

| 절 | 옮겨 온 곳 |
|---|---|
| [한계와 후속 방향의 종합](#한계와-후속-방향의-종합) | 04-2_vla_efficiency.md |

## VLA 경량화와 실행 비용(04-2_vla_efficiency.md)에서 옮긴 서술

### 한계와 후속 방향의 종합

아래 왼쪽은 원문에서 확인한 한계·후속 방향을 묶은 것이고, 오른쪽은 논문들을 함께 비교할 때 남는 확인 항목이다. 특정 연구 질문이나 새 알고리즘을 확정하는 단계는 아니다.

| 반복되는 한계·저자 후속 방향 | 관련 문헌 | 비교 문헌에 남길 확인 항목 |
|---|---|---|
| 작은 모델의 언어·위치 이해와 제한된 기체·데이터 일반화 | [SmolVLA §5.1][E01], [TinyVLA §V-A][E02], [Adapter §6][E03] | 같은 성공률 평균 안에서도 언어 혼동, 정밀 정렬, 긴 태스크 중 어느 기능이 먼저 줄어드는가. |
| 연속 행동 학습이 사전학습 지식·수렴에 주는 영향, 개선 뒤에도 남는 언어 무시 | [Knowledge Insulation §5·7][E28] | 같은 백본 크기에서 gradient 경로·이산/연속 학습 구성·수렴까지의 GPU 시간을 비교한다. |
| 정적 중복·고정 캐시 간격의 한계, 더 적응적인 연산 배정 | [VLA-Cache 부록 A][E06], [EfficientVLA 부록 C][E07], [APS-VLA §5][E09] | 급격한 장면·접촉 변화 이후 최초 수정 행동까지의 지연. 모든 캐시·pruning 논문이 이를 이미 검증한 것은 아니다. |
| 저비트 전용 학습·커널·하드웨어 의존 | [BitVLA §VI][E12], [LoopQ §8–9][E25] | 실제 정수 실행, 같은 엔진의 FP 기준선, 변환·복원 overhead, batch 1의 지연·J/성공. |
| 적은 생성 step의 분포·정밀도·탐색 절충 | [Consistency Policy §5][E16], [One Step §4–5][E17], [VLA-SSD §6][E18] | 무재학습 1-step 기준선과 증류의 추가 비용을 함께 비교하고, 성공률과 행동 다양성을 각각 기록한다. |
| 실행 가속만으로 해결되지 않는 가림·정렬·동적 환경 | [RTC §6][E19], [PaceVLA 부록 D.3][E20] | 청크 크기와 실행 길이, 센서 갱신, 제어 gain, 위치·힘 오차의 관계. ALLEX 상체 평가를 전신 보행·균형으로 확대하지 않는다. |
| 고속 로봇–물체 상호작용, 액추에이터 가정과 동적 과제의 속도 선택 | [SAIL §7][E29], [PTS §6][E31] | 추론 가속·제어기 설정·시간 재배분의 이득을 나누고, 경로 명령 보존과 실제 접촉 결과를 구별한다. |
| 빠른 보정의 언어·분포 밖 일반화와 추가 정책의 부담 | [A²C² §7][E30], [Real-Time EXPO-FT §IV-B·VI][E32] | 보정 주기·관측 시각·보정 및 후보 선택 비용을 맞춘다. 별도 actor의 효과를 단일 VLA의 능력으로 옮기지 않는다. |
| 사람 리셋·학습 연산·접촉 정보 확보 비용 | [EXPO-FT §6][E23], [FD-VLA §III·V][E24], [Real-Time EXPO-FT §VI][E32] | 온라인 데이터 시간 외에 리셋·성공 검출기 구축을 포함하고, 학습 때 필요한 센서와 배포 때 필요한 센서를 나눈다. |

통합 VLA의 물리 행동 공간과 연결할 때에는 **무엇을 압축했는가**와 **무엇을 보존했는가**를 함께 적는 편이 유용하다. 예를 들어 QVLA의 행동 민감도는 힘·강성 출력을 포함하는 정책에도 검토할 수 있는 개념이지만, 이 논문이 그 출력을 실제 평가했다는 뜻은 아니다. FD-VLA의 배포 센서 절감도 실측 힘 피드백을 쓰는 정책과 관측 조건이 다르다. 이러한 적용 가능성과 이미 입증된 결과를 구분해 [행동 공간 비교](./04-1_vla_action_space_gaps.md#shared-limitations)에 연결한다.

[E01]: https://arxiv.org/html/2506.01844v1
[E02]: https://arxiv.org/html/2409.12514v5
[E03]: https://arxiv.org/html/2509.09372v2
[E06]: https://arxiv.org/html/2502.02175v2
[E07]: https://arxiv.org/html/2506.10100v1
[E09]: https://arxiv.org/html/2611.13030v2
[E12]: https://arxiv.org/html/2506.07530v2
[E16]: https://arxiv.org/html/2405.07503v2
[E17]: https://arxiv.org/html/2610.30735v1
[E18]: https://arxiv.org/html/2611.20460v1
[E19]: https://arxiv.org/html/2506.07339v2
[E20]: https://arxiv.org/html/2610.25961v2
[E23]: https://arxiv.org/html/2605.25477v2
[E24]: https://arxiv.org/html/2602.02142v2
[E25]: https://arxiv.org/html/2611.05093v1
[E28]: https://arxiv.org/html/2505.23705v1
[E29]: https://arxiv.org/html/2506.11948v2
[E30]: https://arxiv.org/html/2509.23224v1
[E31]: https://arxiv.org/html/2611.01390v1
[E32]: https://arxiv.org/html/2609.18207v1
