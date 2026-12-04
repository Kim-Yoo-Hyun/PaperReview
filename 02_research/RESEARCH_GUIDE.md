# 연구 설계

로보틱스 석사 주제를 고를 때는 **답을 알면 달라질 로봇 행동이나 연구자의 결정**부터 쓴다. 조작·이동·제어에서 중요한 실패를 출발점으로 삼고 VLA, RL, 3D 인식은 질문에 따라 선택한다. reviewer 기준·검증 단계·아이디어 차용은 [공통 규칙](../CLAUDE.md#연구-판단)에, 층별 산출물은 [토픽·연구 규칙](./CLAUDE.md)과 스킬(`/goal-tree`, `/blindspot`)에 있다. 이 문서는 그 절차에서 빠지기 쉬운 판단과 원자료만 둔다.

<a id="nonexperimental-workflow"></a>
<a id="5-문헌에서-아이디어로-넘어가는-8단계"></a>

## 문헌에서 연구 질문으로

여덟 단계를 따른다. 선행이 같은 질문에 답했거나 강한 단순 대안이 드러나면 앞 단계로 돌아간다. 실험 전 검토할 일곱 항목은 문제와 독자, 가까운 선행, 질문과 대안, 짧은 논문 이야기, 최소 비교 설계, 실행 부담, 외부 비판이다.

| 단계 | 하는 곳 | 더 확인할 것 |
|---|---|---|
| 0. 공백 탐색 | `/goal-tree map`, BS 템플릿 §6 | 검색 종료일, 가장 가까운 논문이 이미 답한 조건, 후속 연구의 반례 |
| 1. 문제 선택 | 목표 트리 Tier 1–2 | 누가 어떤 상황에서 무엇을 결정하는지 한 문장. 답에 따라 바뀌는 센서·제어·학습·평가 결정 |
| 2. 핵심 문헌 | 노트·synthesis | 직접 경쟁 연구의 부록과 공개 구현, 실제 평가한 태스크와 정책 입력, 판본 |
| 3. 조건 비교 | BS 템플릿 §2–3 | 관측, 상태, 행동 단위, 제어 주기, 피드백, 자료 분할, 자원 예산, 결과 지표를 맞추면 엇갈린 결과의 차이가 남는가 |
| 4. 가설과 대안 | BS 템플릿 §3 | 더 단순한 설명이 다른 행동을 예측하는 조건 |
| 5. 선행과 차이 | 토픽 카드 | 후속 인용과 최근 유사 논문, 남는 차이와 기여의 유형 |
| 6. 최소 검사 | smoke test | 공개 기록·반례·정적 인터페이스처럼 가장 싼 판별부터 |
| 7. 독립 비판과 결정 | 토픽 판정(go/park/kill) | 연구실 동료에게 한 쪽을 보여 주고 가장 약한 주장과 강한 대안을 묻는다. 받지 못했으면 그 사실을 적는다. |
| 8. 주장과 증거 | rN 주장–근거 표·사전 계획, P0 판정 | 결과 칸은 미측정으로 두고 기각 기준과 필요한 산출물부터 쓴다 |

문제 선택은 Karpathy의 회고, 선택적 정독은 Keshav의 세 번 읽기, 작은 반례로 원인을 분리하는 방법은 Torralba·Isola·Freeman의 교재에서 가져왔다. Peyton Jones는 글을 먼저 써서 주장의 빈칸을 드러내는 방법을, Steinhardt는 연구자의 실제 선택을 복기하는 연습을 제안한다. [원자료](#원자료)

<a id="stage-appropriate-gates"></a>

## 단계별 증거와 투자 판단

| 시점 | 필요한 근거 | 다음 결정 |
|---|---|---|
| 진단 (L1, BS 템플릿 §7) | 중요한 로봇 상황, 실패가 실제로 있는가, 가까운 선행이 이미 답한 조건, 경쟁 가설을 가르는 관찰 | quality gate를 통과하면 `diagnosed`로 두고 토픽을 세운다. 실패가 재현되지 않으면 BS 갱신 기록에 남긴다. |
| 탐색 (L2 smoke) | 실행 전에 커밋한 `go`/`park`/`kill` 수치 기준, BS 템플릿 §7의 naive baseline 조건과 아이디어 조건 하나, 시행 수로 구별할 수 있는 차이([L2 규칙](./CLAUDE.md#l2-토픽)) | 기준대로 판정한다. 결과는 exploratory 근거로만 쓴다. |
| 셋업 (L3 P0) | baseline 재현, 같은 초기 상태·관측·실행 예산, 독립 결과의 식별 가능성, 단순 대안 | `continue`/`kill`. 대안이 같은 결과를 내면 질문을 원인 분석이나 평가 문제로 좁힌다. 입력·측정이 일치하지 않으면 비교를 다시 설계한다. |
| 확증·본격 구현 (L3 P1–P2) | 주 주장, 독립 표본, 분모, 기준선, 시행·시드·일반화 범위, 실패/중단 기준, 구현·장비·데이터 비용 | 관측 범위 안에서 기여를 판단한다. 성능·효율, 분석, 데이터·벤치마크, 시스템 기여는 각각 뒷받침할 증거가 다르다. |

기준 정책의 성공률 하나로 작은 원인 검사를 막지 않는다. 표본이 작거나 관측한 차이가 작으면 정보가 부족하다고 기록하고, 추가로 구별할 조건과 비용을 검토한다. 같은 자료로 결론이 바뀌지 않으면 보류를 풀 수 있는 새 관측을 명시하고 종료한다.

## 적용 예

서랍 수납 설계에서는 팔·물체·제어기를 맞추고 서랍 위치 하나만 다른 시작 상태에서 같은 명령을 재생해, 선택한 행동과 물리적 실행 가능성을 분리했다. 설계와 한계는 [주제 기록](./00_topics/t01/01_contents/README.md#drawer-command-cross)에 있다.

## 원자료

2026년 10월 19일 조사했고, 10월 23일 MIT 교재·DARPA·ICLR·NeurIPS E&D를 재대조하고 ECCV와 NeurIPS 체크리스트를 추가했다. 학회 기준은 표시된 연도와 트랙에 해당한다.

| 자료 | 저자·기관 / 확인 범위 | 이 문서에서 사용한 부분 |
|---|---|---|
| [A Survival Guide to a PhD](https://karpathy.github.io/2016/09/07/phd/) | Andrej Karpathy, 2016, 본인 블로그의 Research topics 및 회고 | 문제 선택과 실제 관심 분야 전환 사례 |
| [How to Read a Paper](https://cs.uwaterloo.ca/~brecht/courses/854-http-video-2012/readings/keshav-paper-reading.pdf) | S. Keshav, ACM SIGCOMM CCR 37(3), 2007, Waterloo의 2쪽 공개 원문 | 단계별 읽기와 가정·논리 재구성 |
| [How to Do Research](https://visionbook.mit.edu/how_to_do_research.html) | Antonio Torralba·Phillip Isola·William T. Freeman, 공개 교재 52장 | 가정 검사, toy model, 연구 디버깅 |
| [How to Write a Great Research Paper](https://simon.peytonjones.org/great-research-paper/) | Simon Peyton Jones, 저자 페이지와 연결된 공개 슬라이드 | 초기 쓰기, 중심 주장, 주장에 대응하는 증거 |
| [Film Study for Research](https://jsteinhardt.stat.berkeley.edu/blog/film-study) | Jacob Steinhardt, 2021, 본인 글 | 사고 과정 학습과 판단 복기 |
| [The Heilmeier Catechism](https://www.darpa.mil/about/heilmeier-catechism) | DARPA 공식 페이지 | 중요성·기존 접근·위험·비용·검증을 연결하는 질문 |
| [ICLR 2026 Reviewer Guide](https://iclr.cc/Conferences/2026/ReviewerGuide) | ICLR 공식 지침, Review Content | 지식·가치·문헌적 동기·주장 검증 |
| [NeurIPS 2026 E&D Reviewing Guidelines](https://neurips.cc/Conferences/2026/EvaluationsDatasetsReviewerGuidelines) | NeurIPS 공식 E&D track 지침 | 기여 유형별 평가와 체계적인 부정 결과 |
| [RSS 2026 Call for Papers](https://roboticsconference.org/2026/information/cfp/) | RSS 공식 연도별 페이지 | scientific / systems contribution 범위 |
| [T-RO Information for Authors](https://www.ieee-ras.org/publications/t-ro/t-ro-information-for-authors/) | IEEE RAS 공식 저널 안내 | 중요성과 기존 연구 확장 시 요구되는 실질적 기여 |
| [ECCV 2026 Contribution Types](https://eccv.ecva.net/Conferences/2026/ReviewerContributionTypes) | 2026-10-23 추가, 공식 reviewer 지침 | 알고리즘·이론·시스템·dataset 등 기여에 맞는 판단, 획일적 checklist 회피 |
| [NeurIPS Paper Checklist](https://neurips.cc/public/guides/PaperChecklist) | 2026-10-23 추가, 공식 checklist | 주장 범위·한계·통계적 변동·계산 자원과 재현 정보 |
