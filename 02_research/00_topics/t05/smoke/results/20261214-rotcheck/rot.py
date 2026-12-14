# Check 3: a converted training frame next to an evaluation frame after eval.py's 180° turn.
import numpy as np, torch
from PIL import Image
from lerobot.datasets.lerobot_dataset import LeRobotDataset
from libero.libero import benchmark
from libero.libero.envs import OffScreenRenderEnv
ds = LeRobotDataset("t05/i_d0", root="/derived/lerobot/i_d0")
item = ds[0]
def to_u8(t): return (t.permute(1, 2, 0).numpy() * 255).round().astype(np.uint8) if t.dtype != torch.uint8 else t.permute(1, 2, 0).numpy()
train = [to_u8(item[k]) for k in ("observation.images.image", "observation.images.image2")]
print("dataset task:", item["task"], "shape", train[0].shape)
bench = benchmark.get_benchmark("libero_object")()
names = [bench.get_task(i).language for i in range(10)]
tid = names.index(item["task"]) if item["task"] in names else 0
env = OffScreenRenderEnv(bddl_file_name=bench.get_task_bddl_file_path(tid), camera_heights=256, camera_widths=256)
env.seed(0); env.reset()
obs = env.set_init_state(bench.get_task_init_states(tid)[0])
for _ in range(10): obs, *_ = env.step([0.0] * 6 + [-1.0])
ev = [np.ascontiguousarray(obs[k][::-1, ::-1]) for k in ("agentview_image", "robot0_eye_in_hand_image")]
row = lambda imgs: np.concatenate(imgs, axis=1)
Image.fromarray(np.concatenate([row(train), row(ev)], axis=0)).save("/out/rot_train_top_eval_bottom.png")
print("saved; task id", tid)
env.close()
