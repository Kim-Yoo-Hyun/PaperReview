# 공개 자료 확인과 실행 준비

**2026-12-02: 공식 문서·소스·모델 파일 목록과 설정만 확인했다. 시뮬레이션, 정책 추론·학습, 성능 측정은 미실행이다.** 모델·자산·새 의존성을 설치하지 않았다. [질문·대조·중단 기준](../내용/README.md)

## 확인한 고정 자료

| 대상 | 판본과 확인 범위 |
|---|---|
| [RLinf](https://github.com/RLinf/RLinf/tree/28dea4ba95a40111eb9e2c227d86fb63d329d083) | `28dea4ba95a40111eb9e2c227d86fb63d329d083`; RoboTwin 설정과 OpenVLA-OFT 소스. 설치·실행은 안 함. |
| [RoboTwin RLinf_support](https://github.com/RoboTwin-Platform/RoboTwin/tree/dca9ec682688821c42944eacd7f5dd9bfb15396f) | `dca9ec682688821c42944eacd7f5dd9bfb15396f`; 세 과제의 배치·성공 판정 소스. main branch의 다른 평가 설정과 섞지 않음. |
| [QVLA](https://github.com/AutoLab-SAI-SJTU/QVLA/tree/6d0a074459aa7efa09ef0cc86cfc339ce40d8b06) | `6d0a074459aa7efa09ef0cc86cfc339ce40d8b06`; weight-only 안내. fake quantization을 packed 정수 실행으로 취급하지 않음. |
| [lift_pot SFT](https://huggingface.co/RLinf/RLinf-OpenVLAOFT-RoboTwin-SFT-lift_pot/tree/505aa33aab2c1d1b581116730b5dae50038b25cc) | `505aa33aab2c1d1b581116730b5dae50038b25cc`; 정규화 키 `lift_pot_1k` |
| [handover_block SFT](https://huggingface.co/RLinf/RLinf-OpenVLAOFT-RoboTwin-SFT-handover_block/tree/372ab6b4f812ebf9d82ccec696fe8631f591141a) | `372ab6b4f812ebf9d82ccec696fe8631f591141a`; 정규화 키 `handover_block_1k` |
| [pick_dual_bottles SFT](https://huggingface.co/RLinf/RLinf-OpenVLAOFT-RoboTwin-SFT-pick_dual_bottles/tree/6561d2bc4a17d93f6c6f6884787278eb829b981e) | `6561d2bc4a17d93f6c6f6884787278eb829b981e`; 정규화 키 `pick_dual_bottles_1k` |

세 checkpoint는 공개·비 gated이며 BF16 shard 4개, proprio projector, 설정·정규화 파일이 있다. 모델 index의 `total_size`는 각 **15,082,474,368바이트**, action 통계는 14차원이다. 파일 목록에는 독립 `action_head` 파일이 없으며 설정은 `OpenVLAForActionPrediction`, `n_action_bins=256`이다. **이름이 OFT라는 이유로 QVLA의 연속 action-head loader와 바로 호환된다고 판단하지 않는다.** 공식/RLinf 구현 선택, 출력 해석과 정상 strict load가 첫 중단 가능 지점이다. 실측 VRAM·메모리 적합성·기본 성공률은 미확인이다.

[`lift_pot` 실행 설정](https://github.com/RLinf/RLinf/blob/28dea4ba95a40111eb9e2c227d86fb63d329d083/examples/embodiment/config/robotwin_lift_pot_grpo_openvlaoft.yaml)은 `implement_version=official`, `action_dim=14`, `num_action_chunks=25`, `unnorm_key=lift_pot_1k`다. [해당 추론 코드](https://github.com/RLinf/RLinf/blob/28dea4ba95a40111eb9e2c227d86fb63d329d083/rlinf/models/embodiment/openvla_oft/official/openvla_oft_action_model.py)는 256개 행동 bin의 logits를 선택하고 bin 중심으로 역정규화한다. 따라서 **이 배포본의 행동은 연속 L1 head와 다르다.** QVLA 보정 코드를 그대로 붙일 수 없으며, 실행 행동 기준의 민감도를 연결하는 수정 비용을 준비 상한에 포함한다.

## 재개 시 순서

1. 사용자 컴퓨터의 로컬 Docker에서 endpoint·daemon·아키텍처·메모리·GPU/CUDA/EGL을 다시 확인한다. 이번 관리 작업에서 확인한 daemon은 `hlab`, endpoint는 `unix:///var/run/docker.sock`, linux/x86_64, 24 CPU, 메모리 67,038,052,352바이트다. 새 GPU 실행 가능성을 인증한 값은 아니다.
2. 고정 소스의 실제 의존성과 실행 경로로 별도 Dockerfile을 만든다. 모델·자산의 라이선스와 파일 해시, 정규화 키, 좌우 팔 순서·관절/그리퍼 단위·좌표계·실행 주기를 기록한다. 첫 모델은 `lift_pot` 하나만 받는다. 다른 프로젝트의 이미지·가상환경을 재활용하거나 변경하지 않는다.
3. 모델 strict load, 실제 관측의 입력, 14차원 출력의 의미, 한 제어 스텝, 원래 reset·성공 판정을 순서대로 검증한다. 제공 명령이 학습을 시작하는 경우 평가 전용 경로를 분리한다. 아직 검사하지 않은 실행 명령을 완성된 재현 명령으로 남기지 않는다.
4. 배치·자세·시드·시각·checkpoint·FK 자산·H/E·제어기·압축 설정을 저장하고 [최소 비교](../내용/README.md)의 능력 관문부터 실행한다. 같은 seed의 reset 상태와 접촉 상태가 맞는지 검증한 뒤 paired 비교를 사용한다.

현재 종료한 feedback/revision Docker 이미지와 모델 캐시는 이 후보의 의존성이 아니다. 공개 목록의 존재는 정상 실행이나 논문 성능 재현의 근거가 아니다.
