# 토픽·연구 규칙

`02_research/`(L2 토픽, L3 본격 연구)에서 작업할 때 적용한다. 3층 지도와 층 사이의 연결(BS ↔ 토픽 ↔ rN 링크, park·kill 보존)은 [공통 규칙](../CLAUDE.md#연구-3층-지도)에 있다. 이 폴더의 실험은 아래 [실행 환경](#실행-환경)을 따른다.

## 폴더 이름

- 토픽은 `00_topics/tNN/`(`t01`, `t02` …), 본격 연구는 `NN_rN/`(`01_r1`, `02_r2` …)로 만든다. 번호는 생성 순서대로 하나씩 늘리고, 지우거나 보류해도 다시 쓰지 않는다. 보류한 토픽을 다시 시작할 때는 같은 번호에서 상태와 판정 줄을 이어 적는다.
- 무엇을 다루는지는 이름 대신 README 첫 줄 제목에 적는다. 목록의 링크 글자는 그 제목을 쓴다.
- `t01`·`t02`는 규칙 이전 연구(서랍 설계, 양팔 압축)를 옮긴 토픽이다. 실험 자료가 smoke 규모를 넘어 `smoke/` 대신 `01_contents/`·`02_reproducibility/`를 그대로 두고, `연결 BS`는 "없음(규칙 이전)"이다.

## 목록과 폴더 README

- 상태의 원천은 각 폴더의 README다. 판정 이유와 다시 시작할 조건도 그 README에만 적는다.
- [README.md](./README.md)는 ID·상태·링크만 있는 목록이다. L2 토픽과 L3 연구를 각각 표 하나로 둔다. 상태가 바뀌면 폴더 README를 먼저 고치고 목록을 맞춘다.
- 폴더 README 머리의 `| 항목 | 내용 |` 표에 아래 필드를 둔다. 감사 스크립트가 읽으므로 항목 이름을 바꾸지 않는다. 링크는 상대 경로로 쓴다.

| 폴더 | 필드 |
|---|---|
| 토픽 `00_topics/tNN/README.md` | `상태`(`exploring` / `smoke` / `go` / `park` / `kill`), `연결 BS`, `승격된 rN`, 진단 토픽만 `종류`(`진단 토픽`) |
| 연구 `NN_rN/README.md` | `상태`(`P0`–`P4` / `kill` / `done`, 승격 전 미리 만든 `01_r1`만 `예약`), `원본 토픽`, `연결 BS` |

- 규칙 이전에 판정한 후보의 상세는 `00_topics/RESULTS.md`에 있다. 다음 작업은 `TODO.md`, 단계별 증거와 투자 판단의 참고는 `RESEARCH_GUIDE.md`에 둔다.

<a id="l2-토픽"></a>

## L2 토픽

여러 토픽을 빠르게 시도하고 버리는 곳이며 무거운 셋업은 하지 않는다.

- `README.md`(토픽 카드, 1페이지 이내): 위 필드, 근본 원인 한 문장, hypothesis, 아이디어 방향, 가장 가까운 선행 연구 1~2편 `[pr-XXXX]`과의 차이, smoke test 계획.
- smoke test 계획: BS 템플릿 §7(존재 확인 실험)의 naive baseline 조건 링크, 더할 아이디어 조건 하나, 예측 결과, `go` / `park` / `kill`의 수치 기준. 실행 전에 커밋해 커밋 시각을 사전 기록으로 쓴다. 수치 기준은 시행 수로 구별할 수 있는 차이로 잡는다. Fisher 정확 검정(양측 5%)으로 우연과 구별하려면 조건당 20회일 때 성공률 차이가 25–40%p, 10회일 때 50–60%p 필요하다. 두 성공률이 0%나 100%에 가까우면 작은 쪽, 50% 근처면 큰 쪽이다.
- `smoke/`: smoke test 1개. 며칠 안에 끝나는 규모로 기존 코드·pretrained model·공개 데이터를 그대로 쓰고 Docker 안에서 실행한다. 묻는 것은 "아이디어 신호가 있는가"이고, "실패가 실제로 있는가"는 BS 템플릿 §7이 묻는다. baseline 조건에서 실패가 재현되지 않으면 해당 BS의 갱신 기록에 남긴다. smoke 결과는 exploratory 근거로만 쓰고 성과로 주장하지 않는다.
- 판정은 카드 맨 아래에 `**판정 (YYYY-MM-DD): go|park|kill** — 이유. 다시 볼 조건: …` 한 줄로 쌓고, 머리의 `상태`를 같은 값으로 고친다.
- motivation BS도 해결 방법 없이 존재 확인만 하는 경우 진단 토픽으로 만들 수 있다. 카드에 '진단 토픽'(머리 표 `종류`)과 연결 BS를 적고, 결과는 BS에 반영하며, 진단 토픽에서 L3로 바로 승격하지 않는다. 여러 모델에서 어디서 실패하는지 찾는 [0~3단계](../CLAUDE.md#진행-순서)도 진단 토픽에서 한다. 원인 실험은 실패 하나로 BS를 좁힌 뒤 시작한다.
- `go`로 승격하면 다음 번호의 `NN_rN/`을 만들고(첫 승격은 예약해 둔 `01_r1`을 쓴다) 목록에 행을 추가한다.

<a id="l3-본격-연구"></a>

## L3 본격 연구

- `README.md` 첫 부분: 위 필드, contribution 한 문장, claim boundary. 단계마다 그 단계에서 주장할 수 있는 범위를 갱신한다.
- `README.md`의 주장–근거 표 한 장: 주장 | 검증 단계(시뮬레이션·벤치마크 / 테스트베드 / 실물) | 결과 파일과 SHA256 | 재현 명령 | exploratory / confirmatory. 논문에는 이 표에 있는 주장만 쓴다.
- `01_contents/README.md`: 질문·비교·해석. P1 전에 "사전 계획" 절(1쪽 이내)을 커밋한다: 가설, 주 지표, 시행·시드 수, 분석 방법, held-out 조건, 추가 시행을 할 조건. confirmatory 결과는 이 계획대로 새로 실행한 것만이다. 계획을 고칠 때는 날짜와 이유를 덧붙이고, 이전 결과를 소급해 통과로 바꾸지 않는다.
- `02_reproducibility/README.md`: 환경·명령·검사 범위. 실제 실행 근거와 함께 갱신한다.

| 단계 | 할 일 |
|---|---|
| P0 셋업 | baseline Docker 재현, 주 벤치마크 확정(`01_paper/synthesis/BENCHMARKS.md`의 행 링크), 선행 연구 비교 전체, [다른 분야 차용](../CLAUDE.md#아이디어-차용) 분석, contribution과 claim boundary 초안, RTX 5090 기준 비용, 목표 학회 마감 일정(공식 사이트 확인). 끝에 `continue` / `kill`을 판정한다. |
| P1 본 실험 | 사전 계획대로 시뮬레이션·벤치마크에서 핵심 주장 검증 |
| P2 rigor | contribution 문장의 구성요소마다 ablation 하나를 대응시킨다. 시뮬레이션은 시드 5개를 넘기고 구간 추정(bootstrap CI, 여러 과제를 묶을 때는 IQM)으로, 테스트베드·실물 성공률은 Wilson 구간이나 순차 검정으로 보고한다. 강하고 최신인 baseline, 실패 코드별 실패 사례 분석 |
| P3 배포 | 테스트베드 → G1·Manipulator 실물 확인. 새로 발견하는 단계가 아니라 확보한 주장이 유지되는지 확인한다. |
| P4 논문화 | 주장 범위와 한계를 최종 결과(주장–근거 표)에 맞춘다. |

<a id="실행-환경"></a>

## 실행 환경

Docker 안에서만 실행한다는 원칙, Host 설치 금지와 hook은 [공통 규칙](../CLAUDE.md#실행-환경)에 있다. 여기에는 실행할 때의 세부만 둔다.

- 재개할 때 endpoint·daemon·아키텍처·메모리, 필요한 GPU·CUDA·EGL, 모델과 자산 버전을 실제로 확인한다.
- 긴 실행 전에는 같은 구성으로 학습, 저장, 평가, 종료 판정까지 짧게 한 번 끝까지 돌린다.
- 실험 근거에는 배치·자세·시드·시간·비교 단위와 저장 명령의 재생 조건을 적는다. 환경·명령·검산은 해당 연구의 `02_reproducibility/README.md`(토픽은 `smoke/`)에 둔다.
- 실행 기록은 실행마다 결과 옆의 `run_meta.json` 파일 하나에 둔다: 커밋과 dirty 여부, 이미지 digest, config, 시드, 시작·종료 시각, exit code, GPU 시간. 에피소드별 결과에는 시드·초기 조건·성공 기준 판본·실패 코드(`01_paper/research/failure_codes.md`, 첫 블라인드 스팟 진단에서 만든다)를 남긴다.
- `run_meta.json`은 도구 없이 만든다: L2 smoke는 실행 스크립트 끝에서 `git rev-parse HEAD`·`git status --porcelain`·`docker image inspect`·시각·exit code를 직접 적는다. 반복 실행이 생기는 L3 P1에서 공용 실행 래퍼와 실험 추적 도구를 함께 도입하고, 필드는 바꾸지 않는다.
- Dataset·source mount는 가능한 한 read-only로 둔다. Derived cache, prediction, checkpoint, evaluation output은 명시된 workspace artifact 경로에만 쓴다.
- Docker: 결과·log·exit status·`docker inspect` 정보를 먼저 보존하고 검증한다. 실행 중이거나 재개·진단에 필요한 container는 유지하고, 다른 연구의 container와 소유권이 불명확한 container는 절대 건드리지 않는다. 테스트가 끝났거나 container 생성이 실패한 뒤에는 이 저장소에서 만든 것으로 확인된 불필요한 container만 삭제한다.
