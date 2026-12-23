"""SmolVLA on LIBERO-Plus: LeRobot's LIBERO evaluation loop on the same simulator install as the Evo-1 client.

From LeRobot 0.4.4 envs/libero.py: env.seed(1000), reset, set_init_state(first saved state), 10 steps of
[0,0,0,0,0,0,-1], then at most 280 steps (libero_spatial), 256x256 images, success = check_success().
LeRobot's own LIBERO-Plus support (main, sim/integrations/libero.py 370-395) restores the state the same way.
The instruction is the original task sentence: LIBERO-Plus appends its variant parameters to task.language
("... view 0 0 100 0 0 initstate 37", its issues #64 and #65), which would mix a second change into the test.
Log lines have the same form as the official Evo-1 client's, so parse.py reads both.
Usage: /opt/venv/lpo/bin/python smolvla_client.py <category> <k> <shards> <limit> <port> <log file> [max steps]
"""
import io
import json
import sys
from multiprocessing.connection import Client
from pathlib import Path

import numpy as np
from libero.libero import benchmark, get_libero_path
from libero.libero.envs import OffScreenRenderEnv

category, k, shards, limit, port, log = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6]
MAX_STEPS = int(sys.argv[7]) if len(sys.argv) > 7 else 280
SEED, WAIT, RES = 1000, 10, 256
KEYS = ("agentview_image", "robot0_eye_in_hand_image", "robot0_eef_pos", "robot0_eef_quat", "robot0_gripper_qpos")


def say(text):
    with open(log, "a") as f:
        f.write(text + "\n")


def main():
    suite = benchmark.get_benchmark_dict()["libero_spatial"]()
    classes = json.load(open(Path(get_libero_path("benchmark_root")) / "benchmark" / "task_classification.json"))
    ids = [t["id"] - 1 for t in classes["libero_spatial"] if category in t["category"].lower()]
    ids = (ids[:limit] if limit else ids)[k::shards]
    with Client(("127.0.0.1", port)) as ws:
        for index, i in enumerate(ids):
            task = suite.get_task(i)
            language = task.name.split("_on_the_plate")[0].replace("_", " ") + " on the plate"
            env = OffScreenRenderEnv(bddl_file_name=Path(get_libero_path("bddl_files")) / task.problem_folder / task.bddl_file,
                                     camera_heights=RES, camera_widths=RES)
            env.seed(SEED)
            env.reset()
            obs = env.set_init_state(suite.get_task_init_states(i)[0])
            for _ in range(WAIT):
                obs, _, _, _ = env.step([0.0] * 6 + [-1.0])
            ok, steps = False, 0
            for steps in range(1, MAX_STEPS + 1):
                buf = io.BytesIO()
                np.savez(buf, first=steps == 1, language=language, **{x: obs[x] for x in KEYS})
                ws.send_bytes(buf.getvalue())
                obs, _, done, _ = env.step(json.loads(ws.recv_bytes()))
                if done or env.check_success():
                    ok = True
                    break
            env.close()
            say(f"Task {i} | {index} task | Episode 1: {'Success' if ok else 'Fail'} | steps {steps} | {language}")


main()
