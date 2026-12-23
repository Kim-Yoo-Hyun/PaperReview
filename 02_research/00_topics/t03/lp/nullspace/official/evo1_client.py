"""Runs Evo-1's official LIBERO-Plus client (libero-plus-eval/evo_libero_plus_clients, unmodified) on one shard.

Two things differ from calling `python -m evo_libero_plus_clients.robot` directly:
- the official task list is split over --shards processes (every k-th task), to finish in a reasonable time;
- videos are not written (save_video only writes a file).
The remaining arguments go to the official client unchanged (defaults: horizon 15, 1 episode, seed 0, 660 steps).
Usage: /opt/venv/lpo/bin/python evo1_client.py <category> <k> <shards> <limit, 0 = all> [official arguments]
"""
import os
import sys

category, k, shards, limit = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
os.environ.setdefault("MUJOCO_GL", "egl")  # before mujoco is imported, as client.main does
sys.path.insert(0, "/opt/lpo/Evo-1/libero-plus-eval")
from evo_libero_plus_clients import client, runtime  # noqa: E402

official_filter = runtime.EvaluationClient.filter_task_ids


def filter_task_ids(self, suite, json_path=None):
    ids = official_filter(self, suite, json_path)
    return (ids[:limit] if limit else ids)[k::shards]


runtime.EvaluationClient.filter_task_ids = filter_task_ids
runtime.EvaluationClient.save_video = lambda self, frames, filename, save_dir: None
client.main(category, sys.argv[5:])
