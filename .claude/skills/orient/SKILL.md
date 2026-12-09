---
name: orient
description: 새 세션 시작 시 저장소 현황을 파악한다. 작업 지시 전에 사용자가 실행한다.
disable-model-invocation: true
argument-hint: "[fresh]"
---

# Orient

저장소 현황을 파악하고 요약해. 파일 수정, 커밋, GPU·Docker 사용은 하지 마. 논문 노트는 열지 마.

경로는 작업 공간 루트 `01_self/` 기준이다.

읽는 순서:
1. 규칙: `01_paper/CLAUDE.md`, `02_research/CLAUDE.md`
2. 진행 상황: `02_research/TODO.md`, `git log -20 --oneline`, `git status`, `02_research/README.md`, `02_research/00_topics/README.md`, 진행 중인 토픽 카드, `02_research/00_topics/RESULTS.md`
3. 현재 방향: `01_paper/research/goal_tree.md`, `01_paper/research/blindspots/`의 BS 파일과 `LOG.md`
4. 분야 지형: `01_paper/synthesis/`와 `01_paper/research/gaps/` 문서의 목차·요약, `01_paper/work/sources/papers.json` 집계(편수, `primary_track` 분포, `provenance.content_evidence`가 `FULL_TEXT_CHECKED`인 비율)

인자가 fresh면 3을 맨 마지막에 읽어. 현재 방향에 끌려가지 않고 분야를 먼저 보기 위해서다.

요약할 것:
- 진행 중인 실험과 상태
- Tier 1, 노드 상태, 블라인드 스팟별 status
- 결정을 기다리는 항목
- 커밋되지 않은 변경 파일 (다른 세션이 작업 중일 수 있으니 건드리지 않는다)
요약 후 지시를 기다려.
