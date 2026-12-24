# t05 smoke — BS-003 §7 단계 A·B1·R: δ 주입, 상태 설정 렌더링, SmolVLA 미세조정, k̂ 평가

[t05 카드](../README.md)의 단계 1–5 코드다. 2026-12-14까지 이미지 빌드, 두 조건의 렌더링과 변환, 처리 속도 측정을 마쳤다(아래 [실행 기록](#실행-기록)). 본 학습 4회와 평가는 `stage_a.sh`로 돌린다. 사용자 결정(2026-12-14)으로 t05를 t04·t03 재시험보다 먼저 GPU에 올린다. 단계 B1(δ = 30 mm의 (ii)·(iv), 2026-12-16 사용자 결정)도 같은 코드로 돌리며, 코드는 결과 전에 커밋했다. GPU 순서는 [TODO](../../../TODO.md)에 있다.

## 파일

| 파일 | 하는 일 |
|---|---|
| `data_manifest.json`, `fetch_data.py`, `fetch_model.py`, `fetch_data.sh` | LIBERO-Object 원본 시연(HF 판본 고정, SHA256 검사)과 SmolVLM2 가중치(커밋 고정)를 volume에 받는다. |
| `Dockerfile`, `build.sh` | t05 이미지. rlinf 바탕에 LeRobot 0.4.4와, 바탕의 evo1 venv와 같은 LIBERO·robosuite·MuJoCo 판본을 넣는다. |
| `offset.py` | numpy만 쓴다. t_g(그리퍼를 처음 닫는 step), δ(t) 궤적, 과제별 방향 u, no-op 제거, 행동 보정 a'[:3] = a[:3] + Δδ / s를 계산한다. 단계 R의 t_h·t_r(마지막 잡기와 놓기), 놓기 전에 0으로 돌아가는 오프셋 궤적, 원판 균등 추첨도 여기 있다. |
| `render.py` | 시연의 MuJoCo 상태를 step마다 설정한다. 조건에 따라 IK로 팔을 옮기고, (iv)에서는 물체도 옮긴 뒤 관측을 다시 만든다. (iv)는 옮긴 물체의 겹침 깊이를 step마다 잰다. 결과는 과제별 HDF5와 `summary.json`(시연별 QA, 실행 단위 `qa`)이다. 단계 R은 `--plan-shifts`로 시연별 s_j를 뽑고 걸러 `shifts.json`을 쓴 뒤, `--shifts`로 (ir)·(ivr)을 렌더링한다. |
| `convert.py` | 렌더링 결과를 LeRobot 데이터셋(LIBERO 규약의 키, PNG 프레임)으로 바꾼다. |
| `eval.py` | 미세조정한 SmolVLA를 수정하지 않은 LIBERO-Object에서 500회 돌린다. 성공과, 처음 그리퍼를 닫는 순간의 손끝–물체 변위를 남긴다. |
| `analyze.py` | 평가 결과로 성공률 하락, k̂, `SYSTEMATIC_GRASP_OFFSET`, §7 판정을 계산한다. 기본은 단계 A이고, `--stage b1`이면 단계 B1의 O3·O2, `--stage r`이면 단계 R의 O6이다. |
| `layout_spread.py` | 정책 없이 CPU로, 과제마다 시연 50개와 평가 초기 상태 50개의 물체 출발 위치 퍼짐을 잰다(단계 R의 설계 근거). |
| `test_offset.py`, `test_analyze.py` | 단위 테스트(numpy만 씀). |
| `run.sh`, `inside.sh` | 호스트 실행기와 컨테이너 안 실행기. 단계마다 `results/<날짜>-<단계>-<이름>/`에 `run_meta.json`을 쓴다. 단계 R 계획(`plan`)은 GPU 없이 메모리 6 GiB(swap 없음)·CPU 4개로 제한하고, 커널 OOM이 이 컨테이너를 먼저 고르게 한다(t03 재시험과 나란히 돌리려고). |
| `stage_a.sh`, `sample_mem.sh` | 학습을 차례로 돌리고, 끝난 체크포인트를 다음 학습과 나란히 평가한 뒤 `analyze.py`를 부른다. 실행 목록, 판정 규칙, 분석에 그대로 넣을 앞 단계 평가, 같은 체크포인트의 재평가는 인자(`--run`, `--stage`, `--input`, `--repeat`)로 받고, 인자가 없으면 단계 A의 학습 4회다. 조건 (i)(단계 R은 (ir)) 평가가 0.80 미만이면 새 학습을 시작하지 않는다(`analyze.py`의 전제는 두 시드 모두 ≥ 0.80). 단계마다 GPU 메모리·사용률과 컨테이너 RAM을 2초 간격으로 `mem.csv`에 남긴다. |
| `orchestrate.sh`, `hold.sh`, `guard.sh` | 단계 R 계획(`plan r50`)을 t03 재시험과 나란히 돌린 감시·재시도 스크립트다. 2026-12-17에 돈 파일을 바이트 그대로 옮겼다. `hold.sh`는 호스트 RAM(MemTotal − MemAvailable)이 문턱 이하로 60초 이어질 때 시작을 허락한다. `guard.sh`는 1초마다 호스트 RAM과 컨테이너 cgroup 메모리를 적고, 55 GiB를 넘으면 그 컨테이너만 멈춘다. `orchestrate.sh`는 소량 측정(과제 10개 × 시연 3개) 뒤 cgroup 최고값이 6 GiB 미만일 때만 `run.sh plan r50`을 부르고, 멈추면 다시 기다린다. 경로 변수 `H`가 실행 당시의 세션 임시 폴더를 가리키므로, 다시 쓰려면 이 폴더로 고친다. |
| `stage_r.sh` | 단계 R 연쇄다. 아래 단계 R 명령을 차례로 돌린다: (ir)·(ivr) 렌더링 → 렌더링 QA(확인 8) → 변환 두 번 → `stage_a.sh --stage r`. QA는 두 조건의 IK 플래그 시연 0, 기록 상태보다 1 mm 넘게 더 들어간 시연 0, 두 조건의 시연이 계획의 통과 시연과 같음, 과제별 u가 단계 B1과 같음을 보고, 어긋나면 변환 전에 멈춘다(로그의 `STOP`). 잘린 행동이 있는 시연이 5%를 넘을 때도 학습 전에 멈춘다. 렌더링·변환도 `run_meta.json`과 `mem.csv`(2초)를 남긴다. |
| `notify_chain.sh` | 떨어져 도는 연쇄의 로그에 끝 줄(`chain end`, `chain done`)이나 `STOP`이 나오거나 프로세스가 없어지면 `notify-send`로 화면 알림을 보낸다. 읽기만 하고, 1분마다 본다. 세션 안의 대기는 세션과 함께 꺼지므로 `setsid`로 따로 띄운다. 자기 기록은 `results/notify-<날짜>.txt`다. |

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
| (iv) 겹침 QA | 남긴 step마다 옮긴 물체와 다른 물체(바구니 포함) 사이 접촉의 가장 깊은 겹침을, 이동한 상태와 기록 상태에서 같은 body 쌍으로 잰다(`forward` 뒤 MuJoCo 접촉 거리). 바닥·탁자 같은 고정물과의 겹침은 따로 남기고 기준에 쓰지 않는다. 1 mm 기준은 이동한 상태의 값에 건다. t_g까지의 최댓값도 따로 남긴다. 결과는 시연별 `iv_overlap_*`와 `summary.json`의 `qa`다. `--compare-flags`는 IK 플래그 시연이 다른 렌더링(B1에서는 (iii))과 같은지 `qa.compare_flags`에 남긴다. | BS-003 §7 단계 B1의 렌더링 QA. 물체는 수평으로만 옮기므로 고정물과의 겹침은 기록 상태와 같아야 한다(확인용). k̂는 잡는 순간에 재므로 t_g까지의 값을 따로 본다. |
| 시연 | 과제 10개 × 50개 중, (iii) δ = 30 mm에서 IK가 이동한 자세에 닿지 못한 step(`ik_flagged_steps` > 0)이 있는 시연 18개를 두 조건 모두에서 뺀다. 482개로 학습한다(사용자 결정 2026-12-14, 학습·결과 전). `convert.py --exclude-from`이 (iii) 렌더링 `summary.json`에서 규칙대로 고른다. | 닿지 못한 step은 바구니로 옮기는 구간에 있고(로봇에서 멀어지는 쪽으로 30 mm를 더하면 팔이 다 펴진다), 그 step의 화면·고유감각은 목표와 다른 자세다. 두 조건에서 같은 시연을 빼서 조건 차이를 오프셋 하나로 둔다. 뺀 시연은 과제별로 orange juice 8, milk 4, alphabet soup 2, ketchup 2, cream cheese 1, salad dressing 1개다. |
| 단계 R의 s_j | 시연마다 수평 이동 하나를 반지름 50 mm 원판에서 균등하게 뽑는다(`numpy default_rng([0, 과제 번호, 시연 번호])`). (ir)은 s_j, (ivr)은 s_j + δ·u를 쓴다. 계획 한 번(`shifts.json`)을 두 조건과 두 학습 시드가 같이 쓴다. | BS-003 §7 단계 R(사용자 결정 2026-12-17). 같은 s_j라 두 조건의 차이는 δ·u 하나다. |
| 단계 R의 오프셋 궤적 | t_g까지 0 → v로 늘리고, 마지막 잡기의 시작 t_h까지 v, 그 잡기를 놓는 t_r까지 v → 0, 뒤는 0이다. 물체는 t_h까지 v, 그 뒤 팔 오프셋을 따른다. t_h는 3 step 넘게 닫은 마지막 구간의 시작, t_r은 그 뒤 열림이 3 step 이어지는 첫 step(없으면 마지막 step)이다. | B1의 (iv)(t_g 뒤 끝까지 유지)와 정의가 다르다. 물체를 시연이 놓은 자리에 놓아 바구니 겹침을 없앤다. 482개 중 55개가 다시 잡는 시연이라, 놓기를 "처음 열 때"로 두면 다시 잡기가 원래 자리에서 일어난다(CPU 확인, 2026-12-17). |
| 단계 R의 거르기 | 두 조건 모두 IK 플래그 step 0, t_r까지 옮긴 물체가 다른 물체·바구니 안으로 기록 상태보다 1 mm 넘게 더 들어가지 않음(`iv_overlap_objects_excess_to_tr_mm_max`), 탁자 위 옮긴 자리에서 물체 중심이 장면 카메라 영상 가장자리에서 16 화소 이상 안쪽(`view_margin_px`, robosuite 카메라 투영)일 때 쓴다. 아니면 다시 뽑고(최대 20회), 모두 실패하면 두 조건에서 뺀다. B1에서 뺀 18개는 처음부터 넣지 않는다(`--base-exclude`). 잘린 행동은 세기만 한다. | BS-003 §7 단계 R. 기록 상태에서도 바구니 안 물체의 접촉 깊이가 최대 1.88 mm라(B1 확인), 절대 깊이가 아니라 기록 상태보다 더 들어간 양에 건다. 뺀 시연이 482개의 10%를 넘으면(`totals.over_limit`) 학습 전에 사용자가 정한다. |
| no-op | 기본으로 뺀다. 팔 명령 크기가 1e-4 미만이고 그리퍼가 그대로인 step이다(OpenVLA LIBERO 재생성 규칙). 원래 행동으로 판단해 모든 조건이 같은 step을 남기고, 뺀 step의 Δδ는 다음 남긴 step이 맡는다. | LeRobot의 LIBERO 자료와 같은 규칙을 쓴다. `--keep-noops`로 끌 수 있다. |
| 행동 범위 | 보정 뒤 ±1을 넘는 값은 자르고, 그 수와 최대 초과량을 남긴다. | OSC 제어기가 입력을 같은 범위로 자른다. |
| 해상도 | 렌더링·평가 모두 256 × 256. 렌더링 HDF5에는 robosuite가 돌려준 그대로 두고(`image_convention` 기록), 변환할 때 180° 돌린다. | LeRobot LIBERO 규약(`HuggingFaceVLA/libero`): 평가할 때 원래 프레임을 180° 돌려 넣는다. `eval.py`도 같은 회전을 한다. |
| 상태 | eef 위치 3 + eef 축-각 3(robosuite `quat2axisangle`) + 손가락 qpos 2 = 8차원. | LeRobot `LiberoProcessorStep`과 같은 정의. |
| 정책·학습 | SmolVLA를 VLM 가중치에서 시작한다(`--policy.type=smolvla --policy.load_vlm_weights=true`). 30,000 step, batch 32, 학습 시드 0·1, 학습 중 평가 없음, 마지막 체크포인트를 평가한다. DataLoader worker 16개. 설정은 `inside.sh`에 있고 모든 조건에 같다. | LeRobot 0.4.4 LIBERO 문서의 학습 경로. 30,000은 SmolVLA 기본 학습률 감쇠 길이와 같다. 처리 속도(확인 4)가 BS-003의 추정 안이라 step·batch는 바꾸지 않았다. |
| 평가 | 과제마다 LIBERO 고정 초기 상태 50개, 리셋 뒤 빈 행동 10 step, 최대 280 step, 성공은 `check_success()`. 행동 chunk 50개 중 10개를 실행한 뒤 관측을 새로 받는다(`n_action_steps = 10`). | LeRobot `LiberoEnv`의 값. `n_action_steps`는 평가 전(2026-12-14)에 정했다: `pr-0915` 표 13(LIBERO)에서 1·10·30·50 step의 Object 성공률은 94·94·91·70이고, 10이 네 suite 평균 82.8로 가장 높다 [관측]. 기본값 50은 Object 70이라 전제 0.80을 위협한다. |
| 닫는 순간 | 그리퍼 명령이 3 step 연속 > 0인 첫 구간의 첫 step. 그 step의 행동을 실행하기 전 상태를 잰다. | `render.py`의 t_g와 같은 규칙. |

## 판정 계산 (`analyze.py`, 2026-12-11 확정)

§7은 k̂를 "닫는 step의 말단 위치와 물체 기준점의 변위를 물체 좌표계로 재고, u 방향 평균 변위 / δ"로만 적었다. §7 문장에서 한 가지로 정해지지 않는 세부(기준, 아래 1·2)를 사용자가 2026-12-11에 결과 확인 전에 확정했다. 바꾸려면 결과를 보기 전에 날짜와 이유를 덧붙인다.

- 변위: d = grip site − 잡는 물체의 body 원점, d·u(mm). u를 같은 회전으로 옮기면 물체 좌표계의 값과 같다.
- 기준: 과제마다 조건 (i) 평가 전체(두 시드)에서 닫은 에피소드의 d·u 평균. 실패 코드 `SYSTEMATIC_GRASP_OFFSET`의 "정렬 기준 조건과 다르면"을 따랐다.
- k̂(실행 하나) = 과제별 (그 실행의 d·u 평균 − 기준)의 과제 평균 / δ.
  1. 닫은 에피소드가 실행과 기준 양쪽에 5개 이상인 과제만 넣는다. 빠진 과제의 수와 과제별 이유(양쪽의 닫은 에피소드 수)를 출력과 `verdict.json`에 남긴다.
  2. "두 시드 모두"를 하락과 k̂ 양쪽에 건다. 통과는 시드마다 하락 ≥ 10%p이고 k̂ ≥ 0.5여야 한다. 전제 없음은 시드마다 하락 < 5%p이고 k̂ < 0.2여야 한다. 하락은 같은 시드 번호끼리 짝지어 (i) − (iii)로 계산한다.
- `SYSTEMATIC_GRASP_OFFSET`: 평균 이동의 크기가 표준오차의 3배를 넘을 때 붙인다. 에피소드 행의 `failure_code`는 비워 두고, 조건 단위로 `verdict.json`에 적는다.

### 단계 B1 (`analyze.py --stage b1`, 2026-12-16 결과 전)

BS-003 §7 단계 B1의 기준을 옮겼다. 기준값, k̂ 계산, (i) 두 시드 전체 기준은 단계 A와 같다. §7 문장에서 한 가지로 정해지지 않는 세부(1의 음수, 3, 4)는 사용자가 2026-12-16에 결과 확인 전에 확정했다. 6은 같은 날 사용자 결정으로 더했다.

1. O3: 시드마다 k̂(iv)와 하락(iv) = (i) − (iv)를 본다. 차례로 "관계 지지"(두 시드 모두 k̂ < 0.2이고 하락 < 5%p), "관계 기각"(모두 k̂ ≥ 0.5), "관계, 다른 손실"(모두 k̂ < 0.2이고 하락 ≥ 10%p)이고, 그 밖은 경계다. "k̂ < 0.2"는 문구대로 음수도 포함한다.
2. O2: 시드마다 (iii) − (ii)를 본다. 두 시드 모두 ≥ 10%p면 "H4 더해짐", 모두 < 5%p면 "H4 기각"(음수 포함)이고, 그 밖은 경계다. k̂(ii)는 기록만 한다.
3. 경계: O3나 O2 중 하나라도 경계면 (ii)·(iv)에 시드를 하나씩 더한다(미세조정 2회). (i)·(iii)에는 시드를 더하지 않으므로 세 번째 시드는 같은 시드끼리 짝지을 수 없다. 그래서 세 시드에서는 같은 문턱을 평균에 건다. k̂는 (iv) 세 시드의 평균이다. 하락은 (i) 두 시드 평균 − (iv) 세 시드 평균이다. O2는 (iii) 두 시드 평균 − (ii) 세 시드 평균이다.
4. 두 시드에서 이미 정해진 관찰은 그 판정을 유지한다. 평균으로도 경계인 관찰은 "혼합"이다.
5. 입력 확인: (i)·(iii)은 같은 시드여야 한다. (ii)·(iv)도 같은 시드여야 하고, (i)의 시드를 모두 포함해야 한다. 같은 조건·시드가 두 번 들어오면 멈춘다.
6. 평가 흔들림(`--repeat`): 단계 A i-s0 체크포인트를 같은 코드·이미지·평가 시드 0으로 다시 평가한 결과를 첫 평가와 에피소드(과제, 초기 상태)끼리 맞대어 본다. 성공률 차이, 과제별 차이, 성공이 같은 에피소드 수, 성공·step·닫은 step·d·u가 모두 같은 에피소드 수, d·u 이동(첫 평가를 기준으로 한 k̂ 계산)을 `verdict.json`의 `repeat`에 남긴다. 기준(i)과 판정에는 넣지 않는다. 성공률 차이가 5%p 이상이면 결과 앞에 "on hold"를 붙이고, B1 판정을 쓰기 전에 사용자가 정한다(BS-003 §7). 재평가가 없거나 실패하면 결과 끝에 "(no repeat evaluation)"을 붙인다.

### 단계 R (`analyze.py --stage r`, 2026-12-17 결과 전)

BS-003 §7 단계 R의 기준을 옮겼다. k̂ 계산(과제당 닫은 에피소드 5개 이상, 과제 평균)은 단계 A와 같고, 기준만 (ir) 두 시드 전체로 바꾼다. 아래 2·3의 세부는 B1의 3·4와 같은 방식으로 정했다(결과 전).

1. 전제: (ir) 두 시드 모두 성공률 0.80 이상. 아니면 판정하지 않는다(`prerequisite failed`). `stage_a.sh`의 문턱도 (ir) 평가에 건다.
2. O6: 시드마다 k̂(ivr)를 본다. 두 시드 모두 < 0.2(음수 포함)면 "(나) supported", 모두 ≥ 0.5면 "(가) supported", 그 밖은 경계다.
3. 경계: (ivr)에만 시드를 하나 더한다(미세조정 1회). (ir)은 두 시드 그대로 기준이 된다. 세 시드에서는 k̂(ivr) 평균에 같은 문턱을 걸고, 평균도 사이에 있으면 "mixed"다.
4. 기록만: 각 실행의 성공률, 같은 시드의 rate(ir) − rate(ivr), 단계 A (i) 평가를 `--run i:<시드>:…`로 주면 (i) 기준으로 잰 (ir)의 k̂(`ir_against_i_recorded`). (i)은 O6의 기준에 넣지 않는다.
5. 입력 확인: 조건은 ir·ivr·i만 받는다. (ir)은 시드 2개 이상이고, (ivr)은 (ir)의 시드를 모두 포함해야 한다.

## 환경

- **이미지:** `t05:0.1`. `Dockerfile`로 만든다(2026-12-14 빌드).
  - 바탕은 `rlinf/rlinf@sha256:b5563d95…`(t03과 같음, CPython 3.11.14, uv)이고, 새 venv `/opt/venv/t05`를 둔다.
  - venv 내용: LeRobot 0.4.4[smolvla], torch 2.10.0+cu128, rlinf-libero 0.1.3, robosuite 1.4.1, MuJoCo 3.3.7, numpy 2.2.6.
  - numpy는 rlinf-libero의 `numpy<2`를 덮어써 2.2.6을 쓴다. LeRobot 0.4.4 쪽(pandas, pyarrow, rerun-sdk)이 numpy 2를 요구하고, 1.26으로 둔 빌드 세 번은 import에서 실패했다(아래 실행 기록). LIBERO·robosuite 소스에서 numpy 2가 지운 이름은 쓰지 않는다(이 경로가 쓰지 않는 `np.row_stack`만 있음, 2026-12-14 검색). gym이 numpy 2 경고를 내지만 이 경로는 gym을 쓰지 않는다.
  - LIBERO 자산: rlinf-libero wheel에는 자산이 없어, 바탕 이미지의 `RLinf/LIBERO-assets` 스냅숏(`3ba78404`, evo1과 같음)을 venv의 `libero/libero/assets`에 링크한다.
  - LIBERO 쪽 판본은 바탕 이미지의 evo1 venv와 같다. 2026-12-11에 시작하지 않은 컨테이너에서 패키지 목록을 읽어 확인했다. 빌드한 이미지 ID는 `sha256:2398a8ec…`이다([빌드 기록](./results/20261214-build/)).
  - 학습할 때 `datasets` 캐시는 `/hf`가 read-only라 컨테이너 안 `/tmp`에 둔다(`run.sh`의 `HF_DATASETS_CACHE`).
  - LeRobot 0.4.4를 고른 이유는 Python 3.11을 지원하는 마지막 계열이기 때문이다(0.5부터 3.12 이상, 2026-12-11 PyPI).
- **Volume:**
  - `t05-libero`: 원본 시연. `/data/libero`에 read-only로 붙인다. 받아 두었다.
  - `t05-hf`: SmolVLM2 가중치(커밋 `4cde9d20`, ONNX 제외). `/hf`에 read-only로 붙이며, 학습·평가는 `HF_HUB_OFFLINE=1`로 돈다. 받아 두었다.
  - `t05-derived`: 렌더링 HDF5, LeRobot 데이터셋, 체크포인트를 `/derived`에 둔다. git 밖이다.
- **컨테이너:** `--network none`, `--shm-size 16g`(DataLoader worker 16개). GPU는 render·train·eval 단계만 쓴다.

## 실행 순서와 명령 (이 폴더에서)

```sh
./fetch_data.sh data                  # 끝남(2026-12-11)
./fetch_data.sh model                 # SmolVLM2 → t05-hf (rlinf 이미지로 받음), 끝남(2026-12-11)
./build.sh                            # t05 이미지, t03 연쇄 실행이 끝난 뒤
./run.sh test unit
./run.sh render qa-iii --condition iii --delta-mm 30 --no-images --tasks 0 --max-demos 2   # QA, 확인 2
./run.sh render i --condition i
./run.sh render iii-d30 --condition iii --delta-mm 30
X=/smoke/results/20261214-render-iii-d30/summary.json   # 뺄 시연 18개의 출처
./run.sh convert i-x18 --src /derived/render/i_d0 --out /derived/lerobot/i_d0_x18 --exclude-from $X
./run.sh convert iii-x18 --src /derived/render/iii_d30 --out /derived/lerobot/iii_d30_x18 --exclude-from $X
setsid -f ./stage_a.sh >> results/chain-$(date +%Y%m%d).txt 2>&1 < /dev/null   # 아래 train·eval 4회씩과 analyze, 세션과 떨어져 돈다
#   재개: 끝난 것은 --trained <이름> / --evaluated <이름>으로 넘긴다(stage_a.sh 머리 주석)
./run.sh train i-s0 i_d0_x18 0        # 같은 방식으로 i-s1, iii-d30-s0, iii-d30-s1 (iii_d30_x18)
./run.sh eval i-s0 --checkpoint /derived/train/i-s0/checkpoints/last/pretrained_model \
    --render-summary /smoke/results/<날짜>-render-i/summary.json --seed 0
./run.sh analyze stage-a --delta-mm 30 --run i:0:/smoke/results/<날짜>-eval-i-s0 --run i:1:… --run iii:0:… --run iii:1:…

# 단계 B1 (BS-003 §7): (ii)·(iv) δ = 30 mm. 렌더링 QA를 본 뒤에 변환·학습한다(아래 "실행 전에 확인할 것" 7).
./run.sh render ii-d30 --condition ii --delta-mm 30 --compare-flags $X
./run.sh render iv-d30 --condition iv --delta-mm 30 --compare-flags $X
./run.sh convert ii-x18 --src /derived/render/ii_d30 --out /derived/lerobot/ii_d30_x18 --exclude-from $X
./run.sh convert iv-x18 --src /derived/render/iv_d30 --out /derived/lerobot/iv_d30_x18 --exclude-from $X
setsid -f ./stage_a.sh --stage b1 \
    --run "iv-d30-s0 iv_d30_x18 0" --run "ii-d30-s0 ii_d30_x18 0" --run "iv-d30-s1 iv_d30_x18 1" --run "ii-d30-s1 ii_d30_x18 1" \
    --input i:0:20261214-eval-i-s0 --input i:1:20261215-eval-i-s1 \
    --input iii:0:20261215-eval-iii-d30-s0 --input iii:1:20261215-eval-iii-d30-s1 \
    --repeat "i-s0-rep i-s0 0" \
    >> results/chain-$(date +%Y%m%d).txt 2>&1 < /dev/null   # 주 판정(O3)의 (iv)를 먼저 학습하고, i-s0 재평가는 첫 학습과 나란히 돈다

# 단계 R (BS-003 §7): 배치 다양화. 실행 여부는 t03 재시험 뒤 사용자가 정한다. 계획의 totals를 본 뒤에 렌더링한다(아래 확인 8).
./run.sh layout libero-object         # 설계 근거(CPU), 끝남(2026-12-17)
./run.sh plan r50 --condition ivr --delta-mm 30 --radius-mm 50 --base-exclude $X   # CPU, 6 GiB·CPU 4개 제한(t03 재시험과 나란히)
P=/smoke/results/<날짜>-plan-r50/summary.json   # = /derived/render/plan_r50_d30/shifts.json
./run.sh render ir-r50 --condition ir --delta-mm 30 --radius-mm 50 --shifts $P
./run.sh render ivr-r50-d30 --condition ivr --delta-mm 30 --radius-mm 50 --shifts $P
./run.sh convert ir-r50 --src /derived/render/ir_r50 --out /derived/lerobot/ir_r50       # 뺀 시연은 렌더링에 없다
./run.sh convert ivr-r50 --src /derived/render/ivr_r50_d30 --out /derived/lerobot/ivr_r50_d30
setsid -f ./stage_a.sh --stage r \
    --run "ivr-r50-s0 ivr_r50_d30 0" --run "ir-r50-s0 ir_r50 0" --run "ivr-r50-s1 ivr_r50_d30 1" --run "ir-r50-s1 ir_r50 1" \
    --input i:0:20261214-eval-i-s0 --input i:1:20261215-eval-i-s1 \
    >> results/chain-$(date +%Y%m%d).txt 2>&1 < /dev/null   # (i) 평가는 기록용 k̂(ir 대 i)에만 들어간다
# 위 렌더링부터 학습까지를 한 번에(렌더링 QA에서 어긋나면 변환 전에 멈춤):
setsid -f ./stage_r.sh >> results/chain-$(date +%Y%m%d).txt 2>&1 < /dev/null
setsid -f ./notify_chain.sh results/chain-<날짜>.txt <stage_r.sh pid> "t05 stage R" >> results/notify-<날짜>.txt 2>&1 < /dev/null   # 끝나거나 멈추면 화면 알림
# 단계 R 경계 → (ivr) 시드 2 하나 추가(2026-12-23). 앞 평가 여섯 개는 그대로 분석에 들어간다. 더 늘리는 시드는 없다(사용자 결정).
setsid -f ./stage_a.sh --stage r --run "ivr-r50-s2 ivr_r50_d30 2" \
    --input i:0:20261214-eval-i-s0 --input i:1:20261215-eval-i-s1 \
    --input ir:0:20261221-eval-ir-r50-s0 --input ir:1:20261222-eval-ir-r50-s1 \
    --input ivr:0:20261221-eval-ivr-r50-s0 --input ivr:1:20261221-eval-ivr-r50-s1 \
    >> results/chain-$(date +%Y%m%d).txt 2>&1 < /dev/null
```

## 실행 전에 확인할 것

1. **이미지:** 빌드는 RAM을 쓰므로 지금 도는 t03 연쇄 실행이 끝난 뒤에 한다(2026-12-11 사용자 결정). `build.sh`의 `imports.txt`에서 판본을 확인한다. 첫 GPU 단계에서 torch가 sm_120을 쓰는지, EGL 렌더링이 되는지 본다. → 2026-12-14 확인: 렌더링(EGL)과 학습(cuda)이 돌았다.
2. **렌더링 QA:** QA 실행에서 다음을 확인하고, 어긋나면 본 렌더링 전에 고친다.
   - `ik_flagged_steps` = 0
   - `proprio_offset_along_u_mm` ≈ δ (ii·iii·iv)
   - `rendered_grip_object_shift_mm` ≈ δ (iii), ≈ 0 (iv)
   - `n_clipped` = 0
   → 2026-12-14 QA(과제 0, 시연 2개)는 모두 맞았다. 본 렌더링 (iii)에서 시연 18개가 `ik_flagged_steps` > 0이어서 두 조건에서 뺐다(설계 표의 시연 행).
3. **변환 확인:** 렌더링한 (i) 프레임 몇 장을 180° 돌린 것과 LIBERO 평가 프레임을 나란히 보고, 회전이 맞는지 확인한다. → 2026-12-14 확인: 변환한 학습 프레임과 `eval.py`가 돌린 평가 프레임이 두 카메라 모두 같은 방향이다([그림](./results/20261214-rotcheck/rot_train_top_eval_bottom.png)).
4. **처리 속도:** 학습 몇백 step으로 step당 시간과 GPU 메모리를 잰다. 30,000 step이 조건당 4 GPU-시간을 크게 넘으면, 첫 학습 전에 step·batch를 정하고 이 README에 이유를 적는다. → 2026-12-14: worker 16개에서 0.36 s/step, 30,000 step이 학습 1회 약 3 GPU-시간이다. BS-003 §7 비용 추정(미세조정 1회 2–4 GPU-시간, 단계 A 10–20 GPU-시간)의 안이라 step·batch를 바꾸지 않았다. "조건당"은 학습 1회 기준이다(2026-12-14 사용자 확인).
5. **평가 설정:** `n_action_steps = 10`으로 평가 전에 정했다(설계 표의 평가 행).
6. **RAM:** 실행 시점의 호스트 RAM을 확인한다. t03 실행 중에는 RAM이 병목이었다. → 학습 1회가 컨테이너 RAM 최대 15.5 GiB, GPU 메모리 8.9 GB를 썼다(속도 측정의 `mem.csv`). 호스트 RAM은 62 GiB다.
7. **단계 B1 렌더링 QA:** (ii)·(iv)의 IK 플래그 시연이 (iii)과 같은지(`qa.compare_flags.same`), (iv)에서 옮긴 물체가 다른 물체·바구니와 1 mm 넘게 겹치는 시연(`qa.n_overlap_over_flag_demos`)을 본다. 어긋나거나 겹치는 시연이 있으면 학습 전에 사용자가 정한다(BS-003 §7). → 2026-12-16 코드 확인(CPU, 아래 실행 기록)에서 IK 플래그 시연은 같았고, (iv)는 남는 482개 중 282개가 바구니와 1 mm 넘게 겹쳤다. → 사용자 결정(2026-12-16): 그대로 학습한다. 해석 한계(하락(iv)에 이 렌더링의 영향이 섞일 수 있음)는 BS-003 갱신 기록에 있다.

8. **단계 R 계획·렌더링 QA:** 계획(`plan r50`)의 `totals`에서 뺀 시연 수와 비율(`rejected_share`, 10% 문턱은 `over_limit`), 잘린 행동이 있는 시연 수(`n_accepted_with_clipped_actions`)를 본다. 뺀 시연이 10%를 넘으면 학습 전에 사용자가 정하고, 잘린 행동이 있는 시연이 쓰는 시연(`n_accepted`)의 5%를 넘으면 학습 전에 보고한다(BS-003 §7). 렌더링 뒤에는 두 조건의 IK 플래그 0, `qa.n_excess_over_flag_demos` = 0, 시연 수가 같은지, 과제별 u가 단계 B1과 같은지 본다.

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
| 2026-12-14 | `build.sh` 첫 시도–넷째 시도 | 첫째는 의존성 해석 실패(lerobot 0.4.4 → rerun-sdk → numpy ≥ 2와 rlinf-libero의 numpy < 2). 둘째(numpy 1.26 강제)는 pandas import 실패, 셋째(rerun만 빼고 numpy 1.26)는 pyarrow import 실패("requires NumPy 2.0"). 넷째(numpy 2.2.6로 rlinf-libero 제약 덮어씀)는 import가 됐으나 LIBERO 자산이 없어 렌더링 QA가 멈췄다([기록](./results/20261214-build-try1/), [2](./results/20261214-build-try2/), [3](./results/20261214-build-try3/), [4](./results/20261214-build-try4/), [QA](./results/20261214-render-qa-iii-try1/)). |
| 2026-12-14 | `build.sh` | exit 0. 자산 링크를 더한 이미지, ID `sha256:2398a8ec…`([기록](./results/20261214-build/)). |
| 2026-12-14 | `run.sh test unit` | 이미지 안에서 9개 통과([기록](./results/20261214-test-unit/)). |
| 2026-12-14 | 렌더링 QA (iii) δ = 30 mm, 과제 0의 시연 2개, 이미지 없이 | `ik_flagged_steps` 0, IK 위치 오차 최대 0.09 mm, `proprio_offset_along_u_mm`·`rendered_grip_object_shift_mm` 30.00 mm, `n_clipped` 0([기록](./results/20261214-render-qa-iii/)). 이미지를 켠 (i)·(iii) 시연 1개씩에서 t_g 프레임을 180° 돌려 보니 바로 서 있고, (iii) 손목 화면에서 물체가 손가락에 대해 옮겨져 있다([i](./results/20261214-render-qa-i-img/), [iii](./results/20261214-render-qa-iii-img/)). |
| 2026-12-14 | `render i`, `render iii-d30` (500개씩, 각 약 10분) | (i): IK 플래그 0, 남긴 step 74,279. (iii): t_g의 오프셋 29.91–30.00 mm(500개 모두), 잘린 행동 0. 시연 18개의 490 step(전체의 0.66%)이 IK로 닿지 못했다: 바구니로 옮기는 구간에서 로봇에서 멀어지는 쪽으로 30 mm를 더하면 팔이 다 펴져 오차가 3–235 mm다. 사용자가 두 조건에서 이 18개를 빼기로 했다. 과제별 u는 두 조건이 같고, 시연별 축과의 각도 최댓값은 10.5–20.1°다([i](./results/20261214-render-i/summary.json), [iii](./results/20261214-render-iii-d30/summary.json)). |
| 2026-12-14 | `convert i` (500개) | exit 0, 74,279 프레임, 12 GB, 약 19분([기록](./results/20261214-convert-i/)). 처리 속도 측정과 확인 3에만 썼다. |
| 2026-12-14 | `train speed-i` (300 step) | 첫 시도는 `datasets` 캐시를 read-only `/hf`에 쓰려다 멈췄다([기록](./results/20261214-train-speed-i-try1/)). 캐시를 `/tmp`로 옮긴 뒤 worker 8개: 0.56 s/step, GPU 메모리 최대 8.9 GB, 컨테이너 RAM 최대 15.5 GiB, GPU 사용률 평균 38%로 자료 읽기를 기다렸다([기록](./results/20261214-train-speed-i/)). worker 16개: 0.36 s/step, 사용률 평균 46%, RAM 최대 13.6 GiB([기록](./results/20261214-train-speed-i-w16/)). |
| 2026-12-14 | `eval smoke-speed` (300 step 체크포인트, 과제 0의 2회) | exit 0, 47초. 성공 0/2(300 step이라 예상대로), 닫는 순간 2회 모두 기록, `n_action_steps` 10([기록](./results/20261214-eval-smoke-speed/)). 평가 경로 확인용이고 판정에 쓰지 않는다. |
| 2026-12-14 | `convert i-x18`, `convert iii-x18` | exit 0. 두 조건 모두 482개, 71,350 프레임이고 뺀 시연 18개의 목록이 같다(로그 끝의 메타 줄, [i](./results/20261214-convert-i-x18/), [iii](./results/20261214-convert-iii-x18/)). |
| 2026-12-14 | 확인 3: 학습 프레임 대 평가 프레임 | 같은 방향([그림](./results/20261214-rotcheck/rot_train_top_eval_bottom.png)). |
| 2026-12-14 | `stage_a.sh` 연쇄 시작(13:50) | 세션 임시 폴더의 실행 스크립트가 변환 확인 뒤 띄웠다([로그](./results/chain-20261214.txt)). |
| 2026-12-14 | `train i-s0` | exit 0, 3.31 GPU-시간, 30,000 step([기록](./results/20261214-train-i-s0/)). GPU 메모리 최대 9.6 GB, 컨테이너 RAM 최대 20.9 GiB로 속도 측정(15.5 GiB)보다 컸다. |
| 2026-12-14 | `eval i-s0` | exit 0, 1.69 GPU-시간, 500회 성공률 0.976으로 전제(≥ 0.80)를 넘었다([기록](./results/20261214-eval-i-s0/)). |
| 2026-12-14 | `train iii-d30-s0` (17:08 시작) | **`run_meta.json` 없음.** 연쇄를 띄운 스크립트가 세션 임시 폴더에 있었고 세션의 자식 프로세스여서, 세션이 끝날 때 연쇄와 `run.sh`도 함께 끝났다. 메모리 기록이 19:40:02에 끊겼다(`mem.partial.csv`). 그래서 `run.sh`가 끝에 쓰는 `run_meta.json`·`run.log`·`docker_inspect.json`이 생기지 않았다. 사용자 결정(2026-12-15)으로 `run_meta.json`은 나중에 만들지 않는다. 확인한 사실은 아래와 같다. (1) 컨테이너(분리 실행)는 30,000 step과 "End of training" 뒤 12-14 20:36:21에 종료 코드 0, OOM 없이 끝났다. 12-15 09:22에 남아 있던 컨테이너에서 `docker inspect`와 로그를 [보존](./results/20261214-train-iii-d30-s0/)한 뒤 컨테이너를 지웠다. (2) 체크포인트: `010000`·`020000`·`030000`과 `last → 030000`, `training_step` 30000. `model.safetensors`의 SHA256 `e130f2fe…`이 학습 끝에 `inside.sh`가 쓴 `model_sha256.txt`와 같다. 텐서 500개가 모두 유한하고 i-s0과 키·모양·dtype이 같다([검사](./results/20261215-ckcheck-iii-d30-s0/ck_output.txt)). |
| 2026-12-15 | `stage_a.sh` 재개(09:23) | 끝난 학습 두 개와 i-s0 평가는 다시 돌리지 않는다: `--trained i-s0 --trained iii-d30-s0 --evaluated i-s0`. 이 폴더에서 `setsid -f`로 띄워 세션과 떨어져 돈다(사용자 결정). 남은 일은 iii-d30-s0 평가, i-s1·iii-d30-s1 학습과 평가, 분석이다([로그](./results/chain-20261215.txt)). |
| 2026-12-15 | 재개한 연쇄의 코드 | 09:23:25에 띄운 연쇄가 쓰는 코드(`stage_a.sh`, `run.sh`, `inside.sh`, `sample_mem.sh`, `eval.py`, `analyze.py` 등 이 폴더의 추적 파일)는 커밋 `c2dea92c`와 같다. 커밋 뒤 `git diff`가 비어 있고, 띄운 뒤 수정 시각이 바뀐 파일은 이 README뿐이다. 이 연쇄의 `run_meta.json`에는 띄울 때의 커밋 `c7190a9d`와 수정 파일 7개가 남는다. |
| 2026-12-15 | `eval iii-d30-s0` | exit 0, 2.07 GPU-시간(i-s1 학습과 나란히), 성공률 0.826([기록](./results/20261215-eval-iii-d30-s0/)). 연쇄 로그에 이 평가의 마무리 직전 "EOF" 한 줄이 찍혔다. 출처는 확인하지 못했다(docker CLI의 대기 연결 종료로 보임). 컨테이너는 500회를 마치고 11:27:24에 종료 코드 0으로 끝났고, `run_meta.json`·`docker_inspect.json`도 그 시각으로 남았다. |
| 2026-12-15 | `train i-s1`, `train iii-d30-s1` | 둘 다 exit 0, 3.54·3.48 GPU-시간([i](./results/20261215-train-i-s1/), [iii](./results/20261215-train-iii-d30-s1/)). |
| 2026-12-15 | `eval i-s1`, `eval iii-d30-s1` | 둘 다 exit 0, 성공률 0.950·0.776([i](./results/20261215-eval-i-s1/), [iii](./results/20261215-eval-iii-d30-s1/)). |
| 2026-12-15 | `analyze stage-a` (17:18) | exit 0, **pass (failure exists)**([verdict.json](./results/20261215-analyze-stage-a/verdict.json)). 성공률(Wilson 95%): (i) 0.976 [0.959, 0.986]·0.950 [0.927, 0.966], (iii) 0.826 [0.790, 0.857]·0.776 [0.737, 0.810]. 하락 15.0·17.4%p. k̂ 0.714·0.717(u 방향 이동 21.43 ± 0.55·21.50 ± 0.54 mm), 과제별 이동 13.8–35.3 mm로 10개 모두 양수, 빠진 과제 0. 2,000회 모두 그리퍼를 닫았다. 단계 A의 GPU 시간은 학습 4회 약 13.8시간(iii-d30-s0은 컨테이너 시각으로 3.46시간)과 평가 4회 6.4시간이다(평가는 대부분 학습과 겹쳤다). |
| 2026-12-16 | 단계 B1 코드 확인(t05 이미지, CPU·OSMesa, GPU 없음, 이미지 없이, 커밋 전 코드, 결과는 여기에만 적음) | 단위 테스트 14개 통과(B1 판정 5개 추가). 단계 A 평가 4개로 다시 계산한 판정이 [verdict.json](./results/20261215-analyze-stage-a/verdict.json)과 같다. (iii) 과제 0 시연 2개의 QA 값이 [단계 A QA](./results/20261214-render-qa-iii/)와 같다. (ii)·(iv) 시연 500개씩: IK 플래그 시연이 (iii)과 같은 18개(490 step)다. (iv): 남는 482개 중 282개에서 옮긴 물체가 바구니(`basket_1_main`) 안으로 1 mm 넘게 들어간다(과제마다 23–37개, 최대 29.5 mm, 1 mm를 넘는 step은 71,350개 중 3,358개 = 4.7%). 모두 t_g 뒤 바구니에 넣는 구간이고, t_g까지는 482개 모두 0 mm다. 기록 상태에서도 바구니 안 물체의 접촉 깊이가 최대 1.88 mm다. 바닥과의 겹침은 기록 상태와 같다. t_g에서 손끝–물체 변위의 변화는 최대 0.09 mm다. B1 학습 전에 사용자가 정한다(확인 7). |
| 2026-12-16 | 단계 B1 시작 전 GPU 확인(16:33) | t04 탐색 측정이 16:32:47에 끝났다는 2번 세션의 알림 뒤 `nvidia-smi`·`docker ps`로 확인했다. 컨테이너 없음, GPU에는 화면용 1.9 GB(사용률 0%)만 있었다. |
| 2026-12-16 | `render ii-d30`, `render iv-d30` (500개씩, 나란히, 16:33–16:44) | 둘 다 exit 0, 0.174·0.164 GPU-시간. 띄울 때의 HEAD `5f4d2aa7`의 t05 코드는 `07b15422`와 같다. IK 플래그 시연은 둘 다 (iii)과 같은 18개(490 step)이고(`qa.compare_flags.same`), 과제별 u도 같다. t_g 오프셋 29.91–30.00 mm, 잘린 행동 0. 시연별 QA 값이 CPU 코드 확인과 모두 같다. (iv): 482개 중 282개가 바구니와 1 mm 넘게 겹치고 t_g까지는 0 mm다(사용자 결정대로 그대로 학습). (ii): 영상은 (i)과 픽셀까지 같고 고유감각은 (iii)과 같다(과제 3개 × 시연 2개 대조). 행동은 (ii)·(iii)·(iv)가 같다([ii](./results/20261216-render-ii-d30/), [iv](./results/20261216-render-iv-d30/)). |
| 2026-12-16 | `convert ii-x18`, `convert iv-x18` (나란히, 16:43–17:04) | 둘 다 exit 0. 482개, 71,350 프레임이고 뺀 시연 18개의 목록이 단계 A의 (iii) 변환과 같다([ii](./results/20261216-convert-ii-x18/), [iv](./results/20261216-convert-iv-x18/)). |
| 2026-12-16 | 단계 B1 연쇄 시작(17:05:06) | 직전에 다시 확인: 컨테이너 없음, GPU에는 화면용 프로세스(Xorg·gnome-shell·브라우저·zoom) 약 2.3 GB만 있었다. 이 폴더에서 `setsid -f`로 띄웠다(PID 1768978, PPID 1, 세션과 떨어져 돈다). 명령은 위 "실행 순서와 명령"의 B1 블록 그대로다. 학습 순서는 iv-d30-s0 → ii-d30-s0 → iv-d30-s1 → ii-d30-s1이고, i-s0 재평가(`i-s0-rep`)는 첫 학습과 나란히 시작했다. 연쇄가 쓰는 코드(`stage_a.sh`·`run.sh`·`inside.sh`·`sample_mem.sh`·`eval.py`·`analyze.py`)는 커밋 `07b15422`와 같다(띄울 때 HEAD `5f4d2aa7`, 추적 파일 수정 없음, 미추적 결과 폴더 5개). [로그](./results/chain-20261216.txt) |
| 2026-12-16 | `eval i-s0-rep` (단계 A i-s0 재평가, 첫 학습과 나란히) | exit 0, 1.66 GPU-시간, 성공률 0.976(첫 평가와 같다). 500회 모두 성공·걸음 수·닫는 step·d·u가 첫 평가와 같다([기록](./results/20261216-eval-i-s0-rep/)). |
| 2026-12-16–17 | `train iv-d30-s0`, `train ii-d30-s0`, `train iv-d30-s1`, `train ii-d30-s1` | 모두 exit 0, 3.39·3.48·3.50·3.49 GPU-시간([iv-s0](./results/20261216-train-iv-d30-s0/), [ii-s0](./results/20261216-train-ii-d30-s0/), [iv-s1](./results/20261216-train-iv-d30-s1/), [ii-s1](./results/20261217-train-ii-d30-s1/)). |
| 2026-12-16–17 | `eval iv-d30-s0`, `eval ii-d30-s0`, `eval iv-d30-s1`, `eval ii-d30-s1` | 모두 exit 0, 성공률 0.876·0.918·0.840·0.882, 1.91·1.83·1.97·0.85 GPU-시간(마지막은 학습 없이 혼자 돌았다). ii-d30-s0은 500회 중 499회에서 그리퍼를 닫았고 나머지는 모두 500회다([iv-s0](./results/20261216-eval-iv-d30-s0/), [ii-s0](./results/20261216-eval-ii-d30-s0/), [iv-s1](./results/20261217-eval-iv-d30-s1/), [ii-s1](./results/20261217-eval-ii-d30-s1/)). 연쇄 로그에는 단계 A 때처럼 "EOF" 줄이 몇 번 찍혔다. |
| 2026-12-17 | `analyze stage-b1` (07:48) | exit 0, **O3: relation rejected; O2: H4 rejected**([verdict.json](./results/20261217-analyze-stage-b1/verdict.json)). HEAD `35446990`에서 돌았고 t05 코드는 `07b15422`와 같다(추적 파일 수정 없음). k̂(iv) 0.607·0.640, k̂(ii) 0.529·0.549(기록만), 하락(iv) 10.0·11.0%p, (iii) − (ii) −9.2·−10.6%p. 재평가 차이 0이라 보류하지 않는다. 해석은 [BS-003 §7 단계 B1 결과](../../../../01_paper/research/blindspots/BS-003.md#7-존재-확인-실험--실패가-실제로-있는가)에 있다. 단계 B1의 GPU 시간은 학습 13.9, 평가 6.6, 재평가 1.7시간이다. [연쇄 로그](./results/chain-20261216.txt) |
| 2026-12-17 | `layout libero-object` (11:46, CPU·OSMesa, GPU 없음) | exit 0, 25초([layout_spread.json](./results/20261217-layout-libero-object/layout_spread.json)). 같은 날 같은 이미지에서 손으로 먼저 돌린 결과와 파일 내용이 같다. 띄울 때 HEAD `654f7cc8`에 이 폴더의 수정·미추적 파일이 10개 있었다(단계 R 코드 작성 중). 실행에 쓴 `layout_spread.py`·`inside.sh`·`run.sh`는 단계 R 사전 기록 커밋의 것과 같다. 수치는 [BS-003 §7 단계 R](../../../../01_paper/research/blindspots/BS-003.md#7-존재-확인-실험--실패가-실제로-있는가)의 설계 근거에 있다. |
| 2026-12-17 | 단계 R 코드 확인(t05 이미지, CPU·OSMesa, GPU 없음, 커밋 전 코드, 결과는 여기에만 적음) | 단위 테스트 23개 통과(offset 4개, analyze 4개 추가). 원본 시연 500개의 그리퍼 명령은 437개가 한 번 잡고, 58개가 놓았다가 다시 잡으며(B1의 482개 중 55개), 5개는 놓기 명령이 3 step 이어지지 않는다. 처음 코드는 놓기를 "잡은 뒤 처음 열 때"로 두어 다시 잡기가 원래 자리에서 일어났으므로, "마지막 잡기 뒤 첫 열림"으로 고쳤다(설계 표). 고친 코드로 과제 0 시연 3개를 계획 → (ir)·(ivr) 이미지 렌더링했다. 3개 모두 첫 추첨에서 통과했고, IK 플래그와 잘린 행동은 0이다. t_g에서 (ivr) − (ir)의 물체 위치와 손끝 위치 차이가 모두 δ·u(29.96, 1.60 mm)다. 다시 잡는 시연(demo_1, t_h = 80)도 t_h에서 같다. t_r 뒤 물체 위치는 두 조건 모두 기록 상태와 0.0 mm 차이다. 화면 여유는 58–76 화소다. 계획은 이미지 없이 시연 3개에 약 10초(컨테이너 시작 포함)라, 482개는 CPU로 약 20–30분으로 본다 [추론]. 기존 조건은 그대로다: 고친 코드로 (iii)·(iv)의 과제 0 시연 50개를 이미지 없이 다시 렌더링하면 u와 시연별 QA의 모든 필드가 [iii](./results/20261214-render-iii-d30/)·[iv](./results/20261216-render-iv-d30/) summary와 같다. |
| 2026-12-17 | `plan r50` (15:17:56–15:19:59, CPU·OSMesa, GPU 없음, t03 재시험과 나란히) | exit 0, 2분 3초(앞 행의 20–30분 추정보다 훨씬 짧았다). [summary](./results/20261217-plan-r50/summary.json) = `/derived/render/plan_r50_d30/shifts.json`. **B1의 482개가 모두 통과했다:** 뺀 시연 0(`rejected_share` 0.000, 10% 문턱 아래), 잘린 행동이 있는 시연 0(5% 문턱 아래). B1에서 뺀 18개는 처음부터 넣지 않았다. 448개는 첫 추첨에서, 34개는 2–9번째 추첨에서 통과했다. 기각된 추첨 59개는 t_r 전 겹침 58개(바구니 39, 다른 물체 19)와 IK 1개다. 과제별 u는 B1 (iii)·(iv)와 같다(차이 0). 쓰는 시연의 화면 여유는 50–112 화소, 기록 상태보다 더 들어간 겹침은 최대 1.00 mm, IK 위치 오차는 최대 0.10 mm다. s_j 크기의 평균은 33.0 mm(원판 균등이면 33.3 mm), s_j·u 평균은 0.51 mm(표준편차 24.7 mm)다. 다시 잡는 시연 55개와 놓기가 없는 5개도 포함된다. **메모리 보호(사용자 결정 2026-12-17):** 컨테이너는 6 GiB(swap 없음), CPU 4개, `oom-score-adj` 1000이다([docker_inspect](./results/20261217-plan-r50/docker_inspect.json)). 호스트 쪽 감시는 1초마다 호스트 RAM(MemTotal − MemAvailable, t03 `mem.csv`와 같은 양)을 재고, 55 GiB를 넘으면 이 컨테이너만 멈춘다. 시작은 호스트가 50 GiB 이하로 60초 이어진 뒤에만 했다. 감시·재시도 스크립트(`orchestrate.sh`·`hold.sh`·`guard.sh`)는 세션 임시 폴더(`/tmp/claude-1001/…/scratchpad/plan/`)에서 `setsid`로 띄웠다. 같은 바이트의 사본을 이 폴더에 두었다(SHA256 일치). 그 기록은 [orchestrate.txt](./results/20261217-plan-r50/orchestrate.txt), [measure_mem.csv](./results/20261217-plan-r50/measure_mem.csv), [plan_mem.csv](./results/20261217-plan-r50/plan_mem.csv)다. 먼저 과제 10개 × 시연 3개로 재었다(출력은 버림). cgroup 최고 2.97 GiB(anon 2.61)였다. 전체 실행은 cgroup 최고 2.73 GiB(anon 2.59), 호스트 최고 48.52 GiB였다. 첫 측정 시도(14:03:38, 시작 문턱 53 GiB, 유지 시간 없음, 세션 안에서 돈 다른 임시 스크립트로 사본 없음)는 첫 1초에 멈췄다. 그때 호스트는 55.67 GiB였지만 이 컨테이너는 0.012 GiB였다(t03과 화면 프로그램 몫). 띄울 때 HEAD는 `ae4ff385`이고, 이 폴더에 수정·미추적 파일이 4개 있었다(이 README, `plan` 단계를 더한 `run.sh`·`inside.sh`, `results/.stage_a_done`). `render.py`·`offset.py`는 그 커밋과 같다. |
| 2026-12-17 | `t05-derived` 일부 정리(사용자 결정, CPU 컨테이너, 읽기 전용 확인 뒤 삭제) | **지운 것:** 볼륨이 158.3 GB에서 122.5 GB가 됐다(`docker system df`, 컨테이너 안 `du`로는 148 → 115 GiB). (1) `train/speed-i`·`train/speed-i-w16`(2.6 GiB): 12-14 속도 측정의 300 step 학습이다. 결과는 [speed-i](./results/20261214-train-speed-i/)·[speed-i-w16](./results/20261214-train-speed-i-w16/)에 있다. (2) `lerobot/i_d0`(12 GiB): 위 속도 측정에만 쓴 데이터셋이다. 학습 8회는 모두 `i_d0_x18`을 썼다(각 `train_config.json`). (3) 학습 8회의 중간 체크포인트 `checkpoints/010000`·`020000`(20 GiB): 평가는 모두 `last` → `030000`을 썼고, 8회 모두 `last`가 `030000`을 가리킴을 확인했다. **남긴 것:** `render/`(단계 A·B1의 HDF5 62 GiB와 `plan_r50_d30`, 나중에 다시 쓸 수 있어 사용자 결정으로 둔다), `lerobot/*_x18` 4개, 마지막 체크포인트 8개(지운 뒤 다시 잰 `model.safetensors` SHA256이 각 학습 결과의 `model_sha256.txt`와 8개 모두 같다). **복원:** `lerobot/i_d0`는 `./run.sh convert i --src /derived/render/i_d0 --out /derived/lerobot/i_d0`([당시 실행](./results/20261214-convert-i/run_meta.json))로 다시 만든다. 속도 측정은 그 뒤 `./run.sh train speed-i-w16 i_d0 0 --steps=300 --log_freq=25 --num_workers=16`이다. 중간 체크포인트는 다시 학습해야만 생기고, 같은 바이트는 보장되지 않는다(GPU 연산의 비결정성). 코드는 커밋 `4a96d31a` 기준이다. |
| 2026-12-21 | `render ir-r50`, `render ivr-r50-d30`, `convert ir-r50`, `convert ivr-r50` (`stage_r.sh`, 09:35 시작) | 모두 exit 0. 렌더링 0.16·0.15 GPU-시간, 변환 각 19–20분(CPU). 렌더링 QA 통과: 두 조건 모두 시연 482개, IK 플래그 0, 겹침 초과 0, 잘린 행동 0([ir](./results/20261221-render-ir-r50/), [ivr](./results/20261221-render-ivr-r50-d30/)). |
| 2026-12-21–22 | `train ivr-r50-s0`, `train ir-r50-s0`, `train ivr-r50-s1`, `train ir-r50-s1` | 모두 exit 0, 3.22·3.54·3.46·3.47 GPU-시간([ivr-s0](./results/20261221-train-ivr-r50-s0/), [ir-s0](./results/20261221-train-ir-r50-s0/), [ivr-s1](./results/20261221-train-ivr-r50-s1/), [ir-s1](./results/20261221-train-ir-r50-s1/)). |
| 2026-12-21–22 | `eval ivr-r50-s0`, `eval ir-r50-s0`, `eval ivr-r50-s1`, `eval ir-r50-s1` | 모두 exit 0, 500회씩. 성공률 0.930·0.948·0.920·0.934, 1.84·1.74·1.86·0.77 GPU-시간(마지막은 학습 없이 혼자 돌았다)([ivr-s0](./results/20261221-eval-ivr-r50-s0/), [ir-s0](./results/20261221-eval-ir-r50-s0/), [ivr-s1](./results/20261221-eval-ivr-r50-s1/), [ir-s1](./results/20261222-eval-ir-r50-s1/)). |
| 2026-12-22 | `analyze stage-r` (01:00) | exit 0, **O6: 경계**([verdict.json](./results/20261222-analyze-stage-r/verdict.json)). k̂(ivr) 0.210·0.206, 전제 충족. HEAD `bf4f1a7f`에서 돌았고 t05의 파이썬 코드는 사전 기록 커밋 `ae4ff385`와 같다. `episodes.csv`로 따로 계산한 k̂도 같다. 결과는 [BS-003 §7 단계 R 결과](../../../../01_paper/research/blindspots/BS-003.md#7-존재-확인-실험--실패가-실제로-있는가)에 있다. [연쇄 로그](./results/chain-20261221.txt), [알림 기록](./results/notify-20261221.txt) |
| 2026-12-23 | `t05-derived`·`t05-hf` 일부 정리(사용자 결정, 실행 중인 컨테이너가 없을 때) | **지운 것:** 74.1 GB. `t05-derived`가 193.1 GB에서 119.6 GB가 됐다. (1) 단계 R 학습 4회의 중간 체크포인트 `010000`·`020000`(10.6 GB): 평가는 모두 `last` → `030000`을 썼다. (2) 최종 체크포인트 12개의 `training_state`(5.0 GB): 이어서 학습할 때만 쓴다. 이제 이 12회는 이어서 학습할 수 없다. (3) `lerobot/`의 `i_d0_x18`, `ii_d30_x18`, `iii_d30_x18`, `iv_d30_x18`, `ir_r50`(57.9 GB): `render/`에서 `convert`로 다시 만든다(하나에 약 20분). (4) `t05-hf`의 받다 만 `*.incomplete` 파일 7개(0.7 GB). (5) 이름 없는 이미지 `e0cbecbc103a`: `t05:0.1` 빌드의 넷째 시도다. 레이어가 모두 `t05:0.1`에 있어 공간은 줄지 않았다. `20261214-test-unit`과 `20261214-render-qa-iii-try1`의 `image_id`가 이 이미지를 가리킨다. **남긴 것:** 최종 가중치 12개(지우기 전후 SHA256 같음), `lerobot/ivr_r50_d30`(시드 2에 쓴다), `render/`, `t05-libero`, SmolVLM2 가중치, `t05:0.1`. |
| 2026-12-23 | `train ivr-r50-s2`, `eval ivr-r50-s2` (`stage_a.sh`, 11:14–15:22) | 모두 exit 0, 3.32·0.81 GPU-시간. 성공률 0.916, 500회 모두 그리퍼를 닫았다. 평가한 가중치의 SHA256이 최종 체크포인트와 같다([train](./results/20261223-train-ivr-r50-s2/), [eval](./results/20261223-eval-ivr-r50-s2/)). |
| 2026-12-23 | `analyze stage-r` (15:21) | exit 0, **O6: (나) 지지**([verdict.json](./results/20261223-analyze-stage-r/verdict.json)). k̂(ivr) 0.210·0.206·0.169, 평균 0.195. HEAD `9228b015`에서 돌았고 파이썬 코드는 `ae4ff385`와 같다. 한계는 [BS-003 §7 단계 R 최종 판정](../../../../01_paper/research/blindspots/BS-003.md#7-존재-확인-실험--실패가-실제로-있는가)에 있다. [연쇄 로그](./results/chain-20261223.txt), [알림 기록](./results/notify-20261223.txt) |
| 2026-12-23 | 남은 자료 정리(사용자 결정, BS-003 park 뒤, 비교 실험을 하지 않으므로) | **지운 것:** 모두 116.2 GB(`df`). 볼륨 `t05-derived`가 123.6 GB에서 11.8 GB가 됐다. (1) `render/`의 `i_d0`, `ii_d30`, `iii_d30`, `iv_d30`, `ir_r50`, `ivr_r50_d30`(97.2 GB): 12-17에 남기기로 했던 렌더링이다. 폴더마다 있던 `summary.json`은 이 저장소의 렌더링 결과와 SHA256이 같다. (2) `lerobot/ivr_r50_d30`(11.6 GB): 마지막 변환 데이터셋이다. (3) `train/ivr-r50-s2`의 중간 체크포인트 `010000`·`020000`과 `training_state`(3.1 GB): 이제 13회 모두 이어서 학습할 수 없다. (4) 세션 임시 폴더의 1.7 GB: 12-09 저장소 사본 2개(`.pyc` 말고는 모두 git에 있음), 이미지에서 꺼낸 robosuite·LIBERO 소스, 단계 R 전의 점검 렌더링(결과는 위 12-17 행), HuRo 등록 전 레지스트리 백업. (5) 리타게팅 측정의 원자료, 이전 이미지 4개와 빌드 캐시(2.6 GB): [리타게팅 README](../retarget/README.md#결과) 끝에 적었다. (4)와 (5)는 20:01–20:02에 컨테이너 없이, (1)–(3)은 t03 평가 연쇄가 끝난 뒤 21:05에 CPU 컨테이너로 지웠다. **남긴 것:** 최종 가중치 13개(지우기 전후 SHA256이 같고, 각 학습 결과의 `model_sha256.txt`와도 같다), `render/plan_r50_d30`, `t05-libero`, `t05-hf`, `t05:0.1`(t03 이미지가 이 위에 만들어졌다), `orchestrate.sh`가 가리키는 임시 폴더 `plan/`, 이 폴더의 결과와 로그. **복원:** 렌더링은 위 "실행 순서와 명령"의 `./run.sh render …`로 `t05-libero`에서 다시 만든다(조건당 GPU 약 10분, 모두 약 1 GPU-시간). (ir)·(ivr)은 `--shifts /smoke/results/20261217-plan-r50/summary.json`을 준다. 변환은 `./run.sh convert …`로 하나에 약 20분이다. 다시 만든 파일이 바이트까지 같다는 보장은 없다. 중간 체크포인트는 다시 학습해야만 생긴다. |
