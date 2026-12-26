"""Which stage did an episode reach? Definitions fixed before the stage 2 runs (../README.md); standard numpy only.

stages.py <features dir> <out.json> <run> ...
A stage is finished at the first step at which its condition has held for the given number of consecutive 0.02 s steps,
counted from the step at which the stage before it was finished. A failed episode belongs to the first unfinished stage.
The last stage is the authors' own success flag, so "all stages finished" and "success" are the same thing.
"""
import json, pathlib, sys
import numpy as np

STAGES = dict(between_tables=("reach", "grasp", "carry", "place"), trash_can=("approach", "touch", "lift", "open"))


def first(ok, need, start):
    run = 0
    for i in range(start, len(ok)):
        run = run + 1 if ok[i] else 0
        if run >= need: return i
    return None


def conditions(z):
    if "lid" in z:
        hand = z["c_lid_left"] | z["c_lid_right"]
        near = np.linalg.norm(z["pelvis"][:, :2] - z["can"][:, :2], axis=1) <= 0.60
        return "trash_can", [(near, 5), (hand, 5), (hand & (z["lid"] >= 0.1), 5)]
    hand = z["c_obj_left"] | z["c_obj_right"]
    free = ~z["c_obj_table"] & ~z["c_obj_world"]
    near = np.linalg.norm(z["obj"][:, :2] - z["con"][:, :2], axis=1) <= 0.20
    return "between_tables", [(hand, 5), (hand & free & (z["obj"][:, 2] >= z["obj"][0, 2] + 0.05), 25), (hand & free & near, 5)]


def judge(z):
    task, cond = conditions(z); done = int(z["done_step"]); end = done + 1 if done >= 0 else len(z["yaw"])
    t, at = 0, {}
    for name, (ok, need) in zip(STAGES[task], cond):
        s = None if t is None else first(ok[:end], need, t)
        at[name] = s; t = s
    at[STAGES[task][3]] = done if done >= 0 and t is not None else None
    failed = next((n for n in STAGES[task] if at[n] is None), None)
    low = first((z["pelvis"][:end, 2] < 0.5) | (z["up"][:end] < 0.7), 5, 0)
    shut = {s: first(z["flex"][:end, k] >= 0.25, 5, 0) for k, s in enumerate(("left", "right"))}
    return dict(task=task, success=done >= 0, steps=end, finished_at=at, first_unfinished=None if done >= 0 else failed,
                success_without_stage=failed if done >= 0 else None, robot_down_at=low, hand_closed_at=shut)


if __name__ == "__main__":
    F, out = pathlib.Path(sys.argv[1]), {}
    for r in sys.argv[3:]:
        for f in sorted((F / r).glob("ep*.npz")):
            out[f"{r}/{int(f.stem[2:])}"] = judge(np.load(f))
    pathlib.Path(sys.argv[2]).write_text(json.dumps(out, indent=1))
    print("episodes", len(out), "successes", sum(v["success"] for v in out.values()),
          "successes with a stage missing", [k for k, v in out.items() if v["success_without_stage"]])
