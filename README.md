# 로봇 학습 연구 작업 공간

VLA·RL·로봇 비전을 실제 로봇 행동과 연결하는 석사 연구의 작업 공간이다. 논문 근거로 기존 방법이 어디서·왜 실패하는지 진단하고, 그 진단에서 토픽을 세워 가볍게 시험한 뒤, 신호가 있는 토픽만 본격 연구로 키운다. 목표 학회와 논문 단위는 [작업 규칙](./CLAUDE.md#research-context)에 있다.

**상태:** 진행 중. 지금 하는 일은 [다음 작업](./02_research/TODO.md)에, 토픽과 연구의 단계는 [토픽·연구 목록](./02_research/README.md)에 있다. 규칙 이전 연구는 토픽 t01·t02로 옮겼고, 재설정 전 README·TODO는 [고정 커밋 `1c58a04`](https://github.com/Kim-Yoo-Hyun/PaperReview/tree/1c58a041a604e035beaa8e2175caa43efc008385)에 있다.

## 연구 흐름

연구는 세 층을 차례로 지난다. 검증은 시뮬레이션·벤치마크 → 테스트베드 → 실물 로봇 순서로 하고, 실물 실험은 이미 확보한 주장이 실제 환경에서도 유지되는지 확인하는 단계로 둔다. 층을 넘어가는 기준은 [공통 규칙의 3층 지도](./CLAUDE.md#연구-3층-지도)에 있다.

```text
L1 연구 공백   01_paper/research/       목표 트리 → 블라인드 스팟 진단 (어디서·왜 못하는가)
     │ status: diagnosed
L2 토픽       02_research/00_topics/   토픽 카드 + smoke test 하나 (아이디어 신호가 있는가)
     │ 판정 go
L3 본격 연구   02_research/NN_rN/       P0 셋업 → P1 본 실험 → P2 rigor → P3 실물 확인 → P4 논문화
```

블라인드 스팟, 토픽, 연구 폴더는 README에서 서로 링크하고, 감사 스크립트가 그 연결과 상태를 확인한다. L2·L3에서 새로 발견한 실패는 L1의 [블라인드 스팟 기록](./01_paper/research/blindspots/LOG.md)으로 올린다.

## 디렉토리

```text
01_self/
├── README.md                  이 문서
├── CLAUDE.md                  공통 규칙: 역할, 3층 지도, 연구 판단, 근거 표기, Host 설치 금지
├── .mcp.json                  문헌 MCP (arxiv, semantic-scholar)
├── .claude/                   스킬(/goal-tree, /blindspot), Host 설치 차단 hook, 설정
├── 01_paper/                  [L1] 논문 근거와 연구 공백
│   ├── CLAUDE.md              레지스트리·문헌 규칙
│   ├── PAPER.md               분야별 전체 논문 목록
│   ├── READING_TIERS.csv      전체 읽기 등급(생성물)
│   ├── 1960-2010/ … 2026/     논문 폴더: 연도/행사/논문/ 아래 표준 노트 다섯 개
│   ├── synthesis/             분야가 어디까지 왔는가: 7개 분야 비교(01–07), VLA 하위 조사(04-1–04-3), 동향(99)
│   ├── research/              아직 안 된 것과 그 원인: gap 신호(gaps/), 목표 트리, 블라인드 스팟
│   └── work/                  원장(sources/), 생성·감사 도구(scripts/), 변경 기록(REGISTRY.md)
└── 02_research/               [L2·L3] 토픽과 본격 연구
    ├── CLAUDE.md              토픽·연구 규칙과 실험 실행 환경(Docker, run_meta.json)
    ├── README.md              토픽·연구 목록 (ID·상태·링크)
    ├── TODO.md                다음 작업
    ├── RESEARCH_GUIDE.md      연구 설계 단계와 투자 판단 기준
    ├── 00_topics/             [L2] tNN/ 토픽 카드와 smoke/, 규칙 이전 판정(RESULTS.md)
    └── NN_rN/                 [L3] README(주장–근거 표), 01_contents/, 02_reproducibility/
```

폴더 안의 파일은 각 README가 안내한다: [01_paper](./01_paper/README.md) · [research](./01_paper/research/README.md) · [synthesis](./01_paper/synthesis/README.md) · [work](./01_paper/work/README.md) · [02_research](./02_research/README.md)

## 어디서 시작할까

| 하려는 일 | 시작점 |
|---|---|
| 연구를 이어서 하기 | [다음 작업](./02_research/TODO.md) → [토픽·연구 목록](./02_research/README.md) |
| 분야가 어디까지 왔는지 보기 | [분야별 비교와 주제별 조사](./01_paper/synthesis/README.md) |
| 논문 찾기·읽기 우선순위 | [분야별 목록](./01_paper/PAPER.md) · [읽기 등급](./01_paper/READING_TIERS.csv) · [검색 지도](./01_paper/research/search_map.md) |
| 연구 공백 찾기 | [L1 안내](./01_paper/research/README.md) → `/goal-tree init` → `/blindspot <노드ID>` |
| 토픽 세우기·본격 연구 | [토픽·연구 규칙](./02_research/CLAUDE.md) · [연구 설계](./02_research/RESEARCH_GUIDE.md) |
| 결과의 근거 확인 | 연구 README의 주장–근거 표 → 그 연구의 `02_reproducibility/README.md` |
| 원문 확인 범위·등록 기준 | 논문별 근거 `python3 01_paper/work/scripts/render_source_audit.py --paper pr-XXXX` · [01_paper 변경 기록](./01_paper/work/REGISTRY.md) |

## 재현

시뮬레이션, 정책 학습·추론, 성능 측정은 로컬 Docker 안에서만 실행한다. 환경·명령·검산은 각 연구의 `02_reproducibility/README.md`(새 토픽은 `smoke/`)에, 실행 기록은 결과 옆 `run_meta.json`에 둔다. 조건은 [토픽·연구 규칙의 실행 환경](./02_research/CLAUDE.md#실행-환경)에, Host 설치 금지는 [공통 규칙](./CLAUDE.md#실행-환경)에 있다.

## 표기

- 논문은 `pr-XXXX` 안정 ID로 가리킨다. 원장은 [`papers.json`](./01_paper/work/sources/papers.json)이다.
- 근거는 `[관측]`(노트·원문 위치로 확인), `[추론]`(여러 근거의 해석), `[외부]`(원장 밖 자료)로 나눈다. 기준은 [근거 표기](./CLAUDE.md#근거-표기와-응답-원칙)에 있다.

## 도구

- **규칙:** [공통](./CLAUDE.md) · [레지스트리](./01_paper/CLAUDE.md) · [토픽·연구](./02_research/CLAUDE.md). Claude Code는 시작한 폴더와 그 위의 `CLAUDE.md`를 함께 읽는다.
- **스킬과 MCP:** `/goal-tree`, `/blindspot`과 문헌 MCP(`arxiv`, `semantic-scholar`)는 작업 공간 어디서 Claude Code를 시작해도 쓸 수 있다. 설정 파일의 위치는 [작업 공간 관리](./CLAUDE.md#작업-공간-관리)에 있다.
- **검사:** 링크·연구 연결·상태 일치는 `python3 01_paper/work/scripts/audit_repository.py`로, 문서 규칙은 `python3 01_paper/work/scripts/test_document_maintenance.py`로 확인한다. 그 밖의 등록·생성 도구는 [원장과 관리 도구](./01_paper/work/README.md)에 있다.
