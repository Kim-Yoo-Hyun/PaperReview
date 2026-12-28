"""Save the MuJoCo model of every scene, so that hands, contacts and stages can be computed from recorded states (qpos) alone.

export_models.py <out dir> <task> <data dir, or scenes.json of make_new_scenes.py> <n>     in simple:20261027, through "uv run"; the authors' environment without Isaac Sim
Writes <out dir>/epNNN.mjb and epNNN.json (names of the task's objects, instruction, scene poses).
"""
import json, pathlib, sys
import gymnasium as gym
import mujoco
import simple.envs as _                                            # noqa: F401
from simple.cli.eval_decoupled_wbc import _make_sonic_config
from simple.datasets.lerobot import LeRobotParquetDataset, get_episode_lerobot

out, task, data, n = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4])
sys.argv = sys.argv[:1]
out.mkdir(parents=True, exist_ok=True)
new = json.loads(pathlib.Path(data).read_text()) if data.endswith(".json") else None
ds = None if new else LeRobotParquetDataset(data)
env = gym.make(f"simple/{task}", sim_mode="mujoco", render_hz=50 if new else ds.meta.fps, headless=True, sonic_config=_make_sonic_config())
u = env.unwrapped
for i in range(min(n, len(new) if new else ds.num_episodes)):
    conf = new[i]["config"] if new else get_episode_lerobot(ds, i)[0]
    env.reset(options={"state_dict": conf})
    m, t = u.mjModel, u.task
    mujoco.mj_saveModel(m, str(out / f"ep{i:03d}.mjb"), None)
    info = dict(task=task, episode=i, nq=int(m.nq), success_criteria=float(t.success_criteria), instruction=t.instruction,
                target=str(t.target.asset.label), container=str(t.container.asset.label) if getattr(t, "_container", None) else None,
                physics_dt=float(m.opt.timestep), max_episode_steps=t.metadata.get("max_episode_steps"),
                bodies=[m.body(b).name for b in range(m.nbody)], qpos0=u.mjData.qpos.tolist())
    (out / f"ep{i:03d}.json").write_text(json.dumps(info))
    print(i, info["target"], info["container"], info["nq"], info["success_criteria"], flush=True)
print("exported", flush=True)
import os; os._exit(0)
