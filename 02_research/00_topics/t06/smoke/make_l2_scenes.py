"""CPU only: can the L2 scene list of this task be extended?

The authors' generator (simple.cli.dr_decoupled_wbc) samples a new L2 scene by resetting the task with a demo's
state and dr_level=2. It cannot start in the official image (its teleop viewer needs meshcat_shapes), so this
calls the same task reset directly, with an explicit seed, and reloads each scene the way the evaluation does.

make_l2_scenes.py <demo dir> <out.json> <number>      (simple:20261027 image)
"""
import json, random, sys
from pathlib import Path
import numpy as np
from simple.tasks.g1_wholebody_locomotion_pick_between_tables_teleop import G1WholebodyLocomotionPickBetweenTablesTaskTeleop as Task
from simple.cli.dr_decoupled_wbc import _make_sonic_config
from simple.utils import NumpyArrayEncoder

eps = [json.loads(l) for l in (Path(sys.argv[1]) / "meta/episodes.jsonl").read_text().splitlines() if l.strip()]
eps.sort(key=lambda e: e["episode_index"])
task = Task(split="train", render_hz=50, dr_level=0, sonic_config=_make_sonic_config())
out, reload_ok = [], 0
xy = lambda c: np.r_[c["dr_state_dict"]["spatial"]["0"]["position"][:2], c["dr_state_dict"]["spatial"]["container_0"]["position"][:2]]
for i in range(int(sys.argv[3])):
    conf = json.loads(eps[i % len(eps)]["environment_config"]) if isinstance(eps[0]["environment_config"], str) else eps[i % len(eps)]["environment_config"]
    random.seed(1000 + i); np.random.seed(1000 + i)
    task.reset(options={"state_dict": conf, "dr_level": 2})
    new = json.loads(json.dumps(task.state_dict(), cls=NumpyArrayEncoder))
    out.append(dict(seed=1000 + i, source_demo=i % len(eps), target_container_xy=[round(float(v), 5) for v in xy(new)], moved_cm=round(100 * float(np.linalg.norm(xy(new)[:2] - xy(conf)[:2])), 2)))
    task.reset(options={"state_dict": new})
    reload_ok += np.allclose(xy(new), [*task.target.pose.position[:2], *task.container.pose.position[:2]], atol=1e-6)
a = np.array([o["target_container_xy"] for o in out])
summary = dict(made=len(out), distinct=len({tuple(o["target_container_xy"]) for o in out}), reloaded_identically=int(reload_ok),
               target_x=[float(a[:, 0].min()), float(a[:, 0].max())], target_y=[float(a[:, 1].min()), float(a[:, 1].max())],
               container_x=[float(a[:, 2].min()), float(a[:, 2].max())], container_y=[float(a[:, 3].min()), float(a[:, 3].max())])
Path(sys.argv[2]).write_text(json.dumps(dict(summary=summary, scenes=out), indent=1))
print(json.dumps(summary, indent=1))
