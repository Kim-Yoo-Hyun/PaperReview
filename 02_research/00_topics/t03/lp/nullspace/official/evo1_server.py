"""Evo-1's official server (Evo_1/scripts/Evo1_server.py, unmodified) for the official LIBERO-Plus client.

The official file asks the user to edit three values in its __main__ block (checkpoint folder, arm_key,
dataset_key; Evo-1 README, LIBERO section). This file sets them instead of editing: the public weights
MINT-SJTU/Evo1_LIBERO, arm_key "libero_robot" (the only key in its norm_stats.json), and the local path
of the InternVL3-1B folder in config.json, since the container has no network. Everything else
(preprocessing, 50 flow steps, message format) is the official code.
--stub answers without a model (CPU check of the client side only).
Usage: /opt/venv/evo1/bin/python evo1_server.py <port> [--stub]
"""
import asyncio
import json
import os
import sys
import tempfile

import websockets

CODE, CKPT, VLM = "/opt/venv/evo1/Evo-1/Evo_1", "/data/models/Evo1_LIBERO", "/data/models/InternVL3-1B"
KEY = "libero_robot"
port, stub = int(sys.argv[1]), "--stub" in sys.argv


async def stub_handler(ws):
    async for message in ws:
        d = json.loads(message)
        assert len(d["image"]) == 3 and len(d["image"][0]) == 448 and len(d["state"]) == 8, "unexpected request"
        row = [0.0, 0.0, -0.1, 0.0, 0.0, 0.1, 0.0] + [0.0] * 17
        await ws.send(json.dumps([row] * 50))


if stub:
    handler = stub_handler
else:
    os.chdir(CODE)
    sys.path.insert(0, CODE)
    from scripts import Evo1_server as official

    ckpt = tempfile.mkdtemp()
    for f in ("mp_rank_00_model_states.pt", "norm_stats.json"):
        os.symlink(f"{CKPT}/{f}", f"{ckpt}/{f}")
    cfg = json.load(open(f"{CKPT}/config.json"))
    cfg["vlm_name"] = VLM
    json.dump(cfg, open(f"{ckpt}/config.json", "w"))
    model, normalizer = official.load_model_and_normalizer(ckpt)

    async def handler(ws):
        await official.handle_request(ws, model, normalizer, KEY, KEY)


async def main():
    async with websockets.serve(handler, "127.0.0.1", port, max_size=100_000_000, ping_interval=None,
                                ping_timeout=None):
        print(f"[t03 official] server ready on {port}", flush=True)
        await asyncio.Future()


asyncio.run(main())
