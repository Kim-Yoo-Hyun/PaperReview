"""lerobot/smolvla_libero (1611e7bf) through LeRobot 0.4.4, one model for several clients.

The policy, its processors and its inputs are t04's common.SmolVLA (../../../../t04/smoke/common.py), which
follows `lerobot-eval --env.type=libero`. LeRobot keeps the action queue inside the policy, so each
connection gets its own queue, swapped in before every select_action call. The connection resets it at the
start of an episode, as lerobot-eval calls policy.reset().
Message: npz with the observation fields and the instruction. Answer: 7 floats. Standard-library connections
(multiprocessing.connection), since this environment has no websockets package.
Usage: /opt/venv/t05/bin/python smolvla_server.py <port> [--cpu]
"""
import io
import json
import sys
import threading
import time
from multiprocessing.connection import Listener, wait

import numpy as np
import torch

sys.path.insert(0, "/t04")
import common  # noqa: E402

port, device = int(sys.argv[1]), "cpu" if "--cpu" in sys.argv else "cuda"
torch.manual_seed(common.OFFICIAL_SEED["smolvla"])
pol = common.SmolVLA(device=device)
print(json.dumps(pol.describe()), flush=True)


listener, clients, queues = Listener(("127.0.0.1", port)), [], {}


def accept():
    while True:
        clients.append(listener.accept())


threading.Thread(target=accept, daemon=True).start()
print(f"[t03 official] server ready on {port}", flush=True)
while True:
    for c in wait(list(clients), timeout=0.02) if clients else (time.sleep(0.02) or []):
        try:
            d = np.load(io.BytesIO(c.recv_bytes()), allow_pickle=False)
        except EOFError:
            clients.remove(c)
            continue
        if d["first"]:
            pol.reset()
        else:
            pol.policy._queues = queues[id(c)]
        action = pol.act(d, str(d["language"]))
        queues[id(c)] = pol.policy._queues
        c.send_bytes(json.dumps([float(x) for x in action]).encode())
