# 01_r1 환경·명령·검사 범위

실행 전 [작업 규칙의 실행 환경](../../../CLAUDE.md#실행-환경)을 따른다. 아직 실행한 실험이 없다.

| 기록할 항목 | 내용 |
|---|---|
| 실행 환경 | Docker endpoint·daemon·아키텍처·메모리, GPU·CUDA·EGL, 이미지 ID |
| 고정 입력 | 모델·자산·데이터 버전과 해시, read-only mount 경로 |
| 명령 | 작업 공간 루트에서 실행하는 명령, config, seed |
| 산출물 | 결과·log·exit status·`docker inspect`의 저장 경로, 실행마다 `run_meta.json` |
| 검사한 범위 | 실제로 재생·검산한 조건과 미검사 조건 |
