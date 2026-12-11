# t05 smoke — BS-003 §7 단계 A: δ 주입, 상태 설정 렌더링, SmolVLA 미세조정, k̂ 평가

[t05 카드](../README.md)의 단계 1–5 코드다. 2026-12-11까지 한 일은 자료 받기, 단위 테스트, 자료 구조 확인이다(아래 [실행 기록](#실행-기록)). 렌더링·학습·평가는 아직 돌리지 않았고 t05 이미지도 아직 빌드하지 않았다. GPU 단계는 t04와 t03 재시험 뒤에 돌린다.

## 파일

| 파일 | 하는 일 |
|---|---|
| `data_manifest.json`, `fetch_data.py`, `fetch_model.py`, `fetch_data.sh` | LIBERO-Object 원본 시연(HF 판본 고정, SHA256 검사)과 SmolVLM2 가중치(커밋 고정)를 volume에 받는다. |
| `Dockerfile`, `build.sh` | t05 이미지. rlinf 바탕에 LeRobot 0.4.4와, 바탕의 evo1 venv와 같은 LIBERO·robosuite·MuJoCo 판본을 넣는다. |
| `offset.py` | numpy만 쓴다. t_g(그리퍼를 처음 닫는 step), δ(t) 궤적, 과제별 방향 u, no-op 제거, 행동 보정 a'[:3] = a[:3] + Δδ / s를 계산한다. |
| `render.py` | 시연의 MuJoCo 상태를 step마다 설정한다. 조건에 따라 IK로 팔을 옮기고, (iv)에서는 물체도 옮긴 뒤 관측을 다시 만든다. 결과는 과제별 HDF5와 `summary.json`이다. |
| `convert.py` | 렌더링 결과를 LeRobot 데이터셋(LIBERO 규약의 키, PNG 프레임)으로 바꾼다. |
| `eval.py` | 미세조정한 SmolVLA를 수정하지 않은 LIBERO-Object에서 500회 돌린다. 성공과, 처음 그리퍼를 닫는 순간의 손끝–물체 변위를 남긴다. |
| `analyze.py` | 평가 결과로 성공률 하락, k̂, `SYSTEMATIC_GRASP_OFFSET`, §7 판정을 계산한다. |
| `test_offset.py`, `test_analyze.py` | 단위 테스트(numpy만 씀). |
| `run.sh`, `inside.sh` | 호스트 실행기와 컨테이너 안 실행기. 단계마다 `results/<날짜>-<단계>-<이름>/`에 `run_meta.json`을 쓴다. |

## 설계에서 정한 것

BS-003 §7의 정의를 코드로 옮기며 정한 세부다. 바꾸면 이 표를 고친다.

| 항목 | 정한 것 | 이유 |
|---|---|---|
| (i)의 이미지 | 원본 HDF5의 이미지를 쓰지 않고, 같은 코드로 다시 렌더링한다. | 렌더러 판본 차이가 조건 차이에 섞이지 않게 한다. |
| 렌더링 | 물리 step 없이 상태를 설정한 뒤 `forward`만 한다. 손가락 관절은 원래 값을 둔다. | §7 정의. (iii)에서 손가락이 물체와 겹쳐 보일 수 있으며, 그 정도는 `rendered_min_contact_dist_mm`로 남긴다. |
| IK | 팔 7관절에 대한 감쇠 최소제곱. 목표는 grip site 위치 p + δ(t)·u와 원래 자세다. 매 step 원래 관절값에서 시작한다. | 위치 0.1 mm, 자세 0.001 rad에서 멈춘다. 1 mm나 0.01 rad를 넘는 step은 `ik_flagged_steps`로 센다. |
| u | 과제마다 하나. t_g의 손가락 패드 사이 축(수평 성분)의 주축에 수직인 수평 단위벡터이고, u_x ≥ 0이다. | §7의 "과제마다 방향 고정". 시연별 축과의 각도 최댓값을 `u_angle_deg_max`로 남긴다. |
| 잡는 물체 | t_g에서 grip site에 가장 가까운 물체(LIBERO `objects_dict`). 평가에서는 과제별 최빈값을 쓴다. | 시연마다 `grasp_object`로 남긴다. |
| (iv)의 물체 | 에피소드 내내 δ·u만큼 옮긴다(로봇은 t_g까지 늘어나는 δ(t)). | §7 정의. |
| (ii) | 이미지는 기록 상태, 고유감각과 `states`는 이동한 상태에서 만든다. | §7 정의. |
| no-op | 기본으로 뺀다. 팔 명령 크기가 1e-4 미만이고 그리퍼가 그대로인 step이다(OpenVLA LIBERO 재생성 규칙). 원래 행동으로 판단해 모든 조건이 같은 step을 남기고, 뺀 step의 Δδ는 다음 남긴 step이 맡는다. | LeRobot의 LIBERO 자료와 같은 규칙을 쓴다. `--keep-noops`로 끌 수 있다. |
| 행동 범위 | 보정 뒤 ±1을 넘는 값은 자르고, 그 수와 최대 초과량을 남긴다. | OSC 제어기가 입력을 같은 범위로 자른다. |
| 해상도 | 렌더링·평가 모두 256 × 256. 렌더링 HDF5에는 robosuite가 돌려준 그대로 두고(`image_convention` 기록), 변환할 때 180° 돌린다. | LeRobot LIBERO 규약(`HuggingFaceVLA/libero`): 평가할 때 원래 프레임을 180° 돌려 넣는다. `eval.py`도 같은 회전을 한다. |
| 상태 | eef 위치 3 + eef 축-각 3(robosuite `quat2axisangle`) + 손가락 qpos 2 = 8차원. | LeRobot `LiberoProcessorStep`과 같은 정의. |
| 정책·학습 | SmolVLA를 VLM 가중치에서 시작한다(`--policy.type=smolvla --policy.load_vlm_weights=true`). 30,000 step, batch 32, 학습 시드 0·1, 학습 중 평가 없음, 마지막 체크포인트를 평가한다. 설정은 `inside.sh`에 있고 모든 조건에 같다. | LeRobot 0.4.4 LIBERO 문서의 학습 경로. 30,000은 SmolVLA 기본 학습률 감쇠 길이와 같다. step 수와 batch는 처리 속도를 잰 뒤 첫 학습 전에만 바꾼다. |
| 평가 | 과제마다 LIBERO 고정 초기 상태 50개, 리셋 뒤 빈 행동 10 step, 최대 280 step, 성공은 `check_success()`. | LeRobot `LiberoEnv`의 값. |
| 닫는 순간 | 그리퍼 명령이 3 step 연속 > 0인 첫 구간의 첫 step. 그 step의 행동을 실행하기 전 상태를 잰다. | `render.py`의 t_g와 같은 규칙. |

## 판정 계산 (`analyze.py`, 2026-12-11 확정)

§7은 k̂를 "닫는 step의 말단 위치와 물체 기준점의 변위를 물체 좌표계로 재고, u 방향 평균 변위 / δ"로만 적었다. §7 문장에서 한 가지로 정해지지 않는 세부(기준, 아래 1·2)를 사용자가 2026-12-11에 결과 확인 전에 확정했다. 바꾸려면 결과를 보기 전에 날짜와 이유를 덧붙인다.

- 변위: d = grip site − 잡는 물체의 body 원점, d·u(mm). u를 같은 회전으로 옮기면 물체 좌표계의 값과 같다.
- 기준: 과제마다 조건 (i) 평가 전체(두 시드)에서 닫은 에피소드의 d·u 평균. 실패 코드 `SYSTEMATIC_GRASP_OFFSET`의 "정렬 기준 조건과 다르면"을 따랐다.
- k̂(실행 하나) = 과제별 (그 실행의 d·u 평균 − 기준)의 과제 평균 / δ.
  1. 닫은 에피소드가 실행과 기준 양쪽에 5개 이상인 과제만 넣는다. 빠진 과제의 수와 과제별 이유(양쪽의 닫은 에피소드 수)를 출력과 `verdict.json`에 남긴다.
  2. "두 시드 모두"를 하락과 k̂ 양쪽에 건다. 통과는 시드마다 하락 ≥ 10%p이고 k̂ ≥ 0.5여야 한다. 전제 없음은 시드마다 하락 < 5%p이고 k̂ < 0.2여야 한다. 하락은 같은 시드 번호끼리 짝지어 (i) − (iii)로 계산한다.
- `SYSTEMATIC_GRASP_OFFSET`: 평균 이동의 크기가 표준오차의 3배를 넘을 때 붙인다. 에피소드 행의 `failure_code`는 비워 두고, 조건 단위로 `verdict.json`에 적는다.

## 환경

- **이미지:** `t05:0.1`. `Dockerfile`로 만들며 아직 빌드하지 않았다.
  - 바탕은 `rlinf/rlinf@sha256:b5563d95…`(t03과 같음, CPython 3.11.14, uv)이고, 새 venv `/opt/venv/t05`를 둔다.
  - venv 내용: LeRobot 0.4.4[smolvla], torch 2.10.0+cu128, rlinf-libero 0.1.3, robosuite 1.4.1, MuJoCo 3.3.7, numpy 1.26.4.
  - LIBERO 쪽 판본은 바탕 이미지의 evo1 venv와 같다. 2026-12-11에 시작하지 않은 컨테이너에서 패키지 목록을 읽어 확인했다.
  - LeRobot 0.4.4를 고른 이유는 Python 3.11을 지원하는 마지막 계열이기 때문이다(0.5부터 3.12 이상, 2026-12-11 PyPI).
- **Volume:**
  - `t05-libero`: 원본 시연. `/data/libero`에 read-only로 붙인다. 받아 두었다.
  - `t05-hf`: SmolVLM2 가중치(커밋 `4cde9d20`, ONNX 제외). `/hf`에 read-only로 붙이며, 학습·평가는 `HF_HUB_OFFLINE=1`로 돈다. 받아 두었다.
  - `t05-derived`: 렌더링 HDF5, LeRobot 데이터셋, 체크포인트를 `/derived`에 둔다. git 밖이다.
- **컨테이너:** `--network none`, `--shm-size 16g`(DataLoader worker 8개). GPU는 render·train·eval 단계만 쓴다.

## 실행 순서와 명령 (이 폴더에서)

```sh
./fetch_data.sh data                  # 끝남(2026-12-11)
./fetch_data.sh model                 # SmolVLM2 → t05-hf (rlinf 이미지로 받음), 끝남(2026-12-11)
./build.sh                            # t05 이미지, t03 연쇄 실행이 끝난 뒤
./run.sh test unit
./run.sh render qa-iii --condition iii --delta-mm 30 --no-images --tasks 0 --max-demos 2   # QA, 확인 2
./run.sh render i --condition i
./run.sh render iii-d30 --condition iii --delta-mm 30
./run.sh convert i --src /derived/render/i_d0 --out /derived/lerobot/i_d0
./run.sh convert iii-d30 --src /derived/render/iii_d30 --out /derived/lerobot/iii_d30
./run.sh train i-s0 i_d0 0            # 같은 방식으로 i-s1, iii-d30-s0, iii-d30-s1
./run.sh eval i-s0 --checkpoint /derived/train/i-s0/checkpoints/last/pretrained_model \
    --render-summary /smoke/results/<날짜>-render-i/summary.json --seed 0
./run.sh analyze stage-a --delta-mm 30 --run i:0:/smoke/results/<날짜>-eval-i-s0 --run i:1:… --run iii:0:… --run iii:1:…
```

## 실행 전에 확인할 것

1. **이미지:** 빌드는 RAM을 쓰므로 지금 도는 t03 연쇄 실행이 끝난 뒤에 한다(2026-12-11 사용자 결정). `build.sh`의 `imports.txt`에서 판본을 확인한다. 첫 GPU 단계에서 torch가 sm_120을 쓰는지, EGL 렌더링이 되는지 본다.
2. **렌더링 QA:** QA 실행에서 다음을 확인하고, 어긋나면 본 렌더링 전에 고친다.
   - `ik_flagged_steps` = 0
   - `proprio_offset_along_u_mm` ≈ δ (ii·iii·iv)
   - `rendered_grip_object_shift_mm` ≈ δ (iii), ≈ 0 (iv)
   - `n_clipped` = 0
3. **변환 확인:** 렌더링한 (i) 프레임 몇 장을 180° 돌린 것과 LIBERO 평가 프레임을 나란히 보고, 회전이 맞는지 확인한다.
4. **처리 속도:** 학습 몇백 step으로 step당 시간과 GPU 메모리를 잰다. 30,000 step이 조건당 4 GPU-시간을 크게 넘으면, 첫 학습 전에 step·batch를 정하고 이 README에 이유를 적는다.
5. **평가 설정:** `n_action_steps`(기본은 학습 config의 50)는 조건 (i) 첫 평가 전에 정하고, (iii) 평가 전에 고정한다.
6. **RAM:** 실행 시점의 호스트 RAM을 확인한다. t03 실행 중에는 RAM이 병목이었다.

<a id="실행-기록"></a>

## 실행 기록

| 날짜 | 무엇 | 결과 |
|---|---|---|
| 2026-12-11 | `fetch_data.sh data` | 10개 파일, 7.44 GB, 모두 `data_manifest.json`의 크기·SHA256과 일치([기록](./results/20261211-fetch/fetch.txt)). 출처는 HF `yifengzhu-hf/LIBERO-datasets` 판본 `f13aa24a`, Apache-2.0이다. |
| 2026-12-11 | 자료 구조 확인(rlinf 이미지, CPU, 결과는 여기에만 적음) | 과제 10개 × 시연 50개, 길이 114–254 step(평균 약 149), MuJoCo 상태 110차원, 행동 7차원, 그리퍼 ±1, 제어기 OSC_POSE. |
| 2026-12-11 | t_g·no-op 규칙을 시연 행동에 적용(같은 방식) | 500개 모두 t_g가 있다(35–90 step, 중앙값 50, 길이의 약 34%). no-op을 빼면 74,279 step이 남는다. δ = 30 mm 보정 뒤 ±1을 넘는 행동은 0개다(u = x로 계산; Δδ가 step당 최대 0.86 mm라 방향과 거의 무관하다). |
| 2026-12-11 | `test_offset`, `test_analyze`(rlinf 이미지의 numpy, CPU) | 9개 통과. 빠진 과제 보고를 더한 뒤 다시 9개 통과. |
| 2026-12-11 | `fetch_data.sh model` 첫 시도 | exit 137로 종료됐다. 메모리 제한 1 GB에서 38개 파일(ONNX 변환본 5.9 GB 포함) 중 7개째에 멈췄다([기록](./results/20261211-fetch-model-try1/fetch.txt)). ONNX를 빼고, 일반 HTTP와 worker 2개, 제한 2 GB로 바꿨다. |
| 2026-12-11 | `fetch_data.sh model` 재시도 | exit 0. 14개 파일을 받았고 `model.safetensors`(2.03 GB)의 SHA256 `b9bfd456…`이 LFS blob 이름과 일치한다([기록](./results/20261211-fetch-model/fetch.txt)). 첫 시도에서 받은 ONNX 일부가 캐시의 `onnx/`에 남아 있으나 쓰지 않는다. |
