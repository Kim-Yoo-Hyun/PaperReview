# t05 smoke — BS-003 §7 단계 A 자료: δ 주입과 상태 설정 렌더링

[t05 카드](../README.md)의 단계 2 코드다. 정책을 학습하거나 평가하지 않는다. 아직 한 번도 실행하지 않았다(2026-12-11).

## 파일

| 파일 | 하는 일 |
|---|---|
| `offset.py` | numpy만 쓴다. t_g(그리퍼를 처음 닫는 step), δ(t) 궤적, 과제별 방향 u, no-op 제거, 행동 보정 a'[:3] = a[:3] + Δδ / s를 계산한다. |
| `render.py` | LIBERO 시연의 MuJoCo 상태를 step마다 설정한다. 조건에 따라 IK로 팔을 옮기고, (iv)에서는 잡는 물체를 옮긴 뒤 관측을 다시 만든다. 결과는 과제마다 HDF5 하나와 `summary.json`이다. |
| `test_offset.py` | `offset.py` 단위 테스트. 이미지 안에서 돌린다(호스트에는 numpy가 없다). |
| `run.sh` | 호스트 쪽 실행기. 조건 하나를 렌더링하고 `results/<날짜>-<조건>-d<mm>/`에 `run_meta.json`을 쓴다. |

## 설계에서 정한 것

BS-003 §7의 정의를 코드로 옮기며 정한 세부다. 바꾸면 이 표를 고친다.

| 항목 | 정한 것 | 이유 |
|---|---|---|
| (i)의 이미지 | 원본 HDF5의 이미지를 쓰지 않고, 같은 코드로 다시 렌더링한다. | 렌더러 판본 차이가 조건 차이에 섞이지 않게 한다. |
| 렌더링 | 물리 step 없이 상태를 설정한 뒤 `forward`만 한다. 손가락 관절은 원래 값을 둔다. | §7 정의. (iii)에서 손가락이 물체와 겹쳐 보일 수 있으며, 그 정도는 `rendered_min_contact_dist_mm`로 남긴다. |
| IK | 팔 7관절에 대한 감쇠 최소제곱. 목표는 grip site 위치 p + δ(t)·u와 원래 자세다. 매 step 원래 관절값에서 시작한다. | 위치 0.1 mm, 자세 0.001 rad에서 멈춘다. 1 mm나 0.01 rad를 넘는 step은 `ik_flagged_steps`로 센다. |
| u | 과제마다 하나. t_g의 손가락 패드 사이 축(수평 성분)의 주축에 수직인 수평 단위벡터이고, u_x ≥ 0이다. | §7의 "과제마다 방향 고정". 시연별 축과의 각도 최댓값을 `u_angle_deg_max`로 남긴다. |
| 잡는 물체 | t_g에서 grip site에 가장 가까운 물체(LIBERO `objects_dict`). | 시연마다 `grasp_object`로 남긴다. |
| (iv)의 물체 | 에피소드 내내 δ·u만큼 옮긴다(로봇은 t_g까지 늘어나는 δ(t)). | §7 정의. |
| (ii) | 이미지는 기록 상태, 고유감각과 `states`는 이동한 상태에서 만든다. | §7 정의. |
| no-op | 기본으로 뺀다. 팔 명령 크기가 1e-4 미만이고 그리퍼가 그대로인 step이다(OpenVLA LIBERO 재생성 규칙). 원래 행동으로 판단해 모든 조건이 같은 step을 남기고, 뺀 step의 Δδ는 다음 남긴 step이 맡는다. | LeRobot의 LIBERO 자료와 같은 규칙을 쓴다. `--keep-noops`로 끌 수 있다. |
| 행동 범위 | 보정 뒤 ±1을 넘는 값은 자르고, 그 수와 최대 초과량을 남긴다. | OSC 제어기가 입력을 같은 범위로 자른다. |
| 해상도 | 기본 256 × 256. 이미지는 robosuite가 돌려준 그대로 둔다(`image_convention`을 기록). | 변환 단계에서 학습 경로의 규약에 맞춘다. |

## 환경

- **이미지:** `rlinf/rlinf@sha256:b5563d95…`(t03과 같은 바탕). 그 안의 `/opt/venv/evo1`에 LIBERO, robosuite 1.4.1, MuJoCo 3.3.7, h5py 3.16.0이 있다. 2026-12-11에 실행하지 않은 컨테이너에서 패키지 목록과 소스를 읽어 확인했다.
- **Volume:**
  - `t05-libero`: LIBERO 원본 자료를 `/data/libero`에 read-only로 붙인다. `libero_object/<과제>_demo.hdf5`가 있어야 한다.
  - `t05-derived`: 렌더링 결과를 `/derived`에 붙인다. 조건 하나가 수십 GB까지 될 수 있어 git 밖에 둔다.
- **LIBERO 설정:** `LIBERO_CONFIG_PATH=/tmp/libero_cfg`. 패키지 기본 경로로 설정 파일을 새로 만든다.

## 실행 전에 확인할 것 (순서대로)

1. LIBERO-Object 원본 HDF5를 받는 곳과 판본을 정하고, 받은 파일의 SHA256을 이 절에 적는다. `render.py`도 과제별 원본 해시를 `summary.json`에 남긴다.
2. 이미지 안에서 `python -m unittest test_offset -v`를 돌린다(`run.sh`가 먼저 돌린다).
3. 조건마다 QA만 짧게 돌린다: `--no-images --tasks 0 --max-demos 2`. 다음을 보고, 어긋나면 본 렌더링 전에 고친다.
   - `ik_flagged_steps` = 0
   - `proprio_offset_along_u_mm` ≈ δ (ii·iii·iv)
   - `rendered_grip_object_shift_mm` ≈ δ (iii), ≈ 0 (iv)
   - `n_clipped` = 0
4. 변환·미세조정 경로(LeRobot)가 기대하는 해상도와 이미지 방향을 확인하고, 필요하면 `--size`를 바꾼다.
5. 실행 시점의 호스트 RAM을 확인한다. 렌더링은 env 하나지만, t03 실행 중 RAM이 병목이었다.

## 명령

```sh
./run.sh i 0                                       # 조건 (i)
./run.sh iii 30                                    # 조건 (iii), δ = 30 mm
SUFFIX=qa ./run.sh iii 30 --no-images --tasks 0 --max-demos 2   # 확인 3의 QA
```
