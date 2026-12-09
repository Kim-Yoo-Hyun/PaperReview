"""CPU-only check of the pyshim memory patches 5-10 (no GPU, no simulator, no model).

Runs inside the pinned image with PYTHONPATH=/smoke/pyshim:/data/RLinf, so the
patches are applied by sitecustomize exactly as in a run:

  See README "메모리 진단(2026-12-08)" for the docker command.

Part 1 (exactness): the replay images the model receives after patch 5 are
bit-identical to RLinf's original float tensor, and patch 6 gives the actor the
same batch as RLinf's original to_batch after process_nested_dict_for_adv. Both
negative cases (non-zero padding slot, mixed masks) must raise. Patch 9 gives the
same trajectory as RLinf's from_steps, and patch 10 the same shuffled training
batch as RLinf's process_nested_dict_for_adv + process_nested_dict_for_train
(every field, same shuffle_id).

Part 2 (memory, one stage per process like the real workers): one update's
trajectory with the real per-step shapes (8 envs, Evo-1 forward_inputs), scaled
by --steps (400 = one full update: 16 rollout epochs x 25 chunks). Peak and held
RSS in units of one trajectory copy:
  --stage channel: per-chunk steps -> Trajectory.from_steps (ChannelWorker)
  --stage actor:   received trajectory -> to_batch -> process_nested_dict_for_adv,
                   then the shuffled training copy (EmbodiedFSDPActor)
Compare --slots 3 --orig-to-batch (before) with --slots 2 (patches 5 and 6), and
--orig-from-steps / --orig-actor (RLinf's functions) with patches 9 and 10.
Patch 8 (mmap threshold) is set by sitecustomize in this process as in a run.
"""
import argparse
import gc
import json
import sys
from types import SimpleNamespace

import numpy as np
import torch

from rlinf.data.schema.embodied_types import Trajectory
from rlinf.models.embodiment.evo1 import evo1_action_model as evo1
from rlinf.models.embodiment.evo1 import evo1_rl_head as rlh
from rlinf.models.embodiment.evo1.utils.data_pipeline import build_evo1_inputs
from rlinf.utils.nested_dict_process import process_nested_dict_for_adv, process_nested_dict_for_train
import sitecustomize as shim

shim_adv, shim_train = shim._make_actor_batch_fns(process_nested_dict_for_adv, process_nested_dict_for_train)

ENVS, SLOTS, HW, HORIZON, PER_DIM, DENOISE = 8, 3, 448, 50, 24, 10
GB = 1024**3


def to_float(u8):  # same as pyshim _to_float
    return u8.cpu().float().div_(255.0)


def env_obs(rng, b=ENVS):
    return {
        "main_images": rng.integers(0, 256, (b, HW, HW, 3), dtype=np.uint8),
        "wrist_images": rng.integers(0, 256, (b, HW, HW, 3), dtype=np.uint8),
        "states": torch.zeros(b, 8),
        "task_descriptions": ["pick up the black bowl and place it on the plate"] * b,
    }


def check_exactness():
    cls = evo1.Evo1ForRLActionPrediction
    compact, expand = cls._t03_compact, cls._t03_expand
    rng = np.random.default_rng(0)
    images, image_mask, prompts, _ = build_evo1_inputs(env_obs(rng), image_size=HW, num_view_slots=SLOTS)
    assert image_mask.tolist() == [[1, 1, 0]] * ENVS, image_mask.tolist()
    dummy = SimpleNamespace(prompt_max_len=512)
    out = cls._pack_forward_inputs(  # patched: uint8 + compact
        dummy, chains=torch.zeros(ENVS, DENOISE + 1, HORIZON, PER_DIM), denoise_inds=torch.zeros(ENVS, 1),
        images=images, image_mask=image_mask, prompts=prompts, norm_state=torch.zeros(ENVS, 8),
        action_mask_3d=torch.ones(ENVS, HORIZON, PER_DIM), embodiment_id=torch.zeros(ENVS),
        x_0=torch.zeros(ENVS, HORIZON, PER_DIM), device="cpu")
    original = torch.stack([torch.stack(v, 0) for v in images], 0).float()  # RLinf's pixel_values
    stored = out["pixel_values"]
    assert stored.dtype == torch.uint8 and stored.shape == (ENVS, 2, 3, HW, HW), stored.shape
    replay = to_float(expand(stored, out["image_mask"]))  # what default_forward_uint8 passes on
    assert torch.equal(replay, original), "replay images differ from RLinf's original tensor"
    # negative cases
    bad = torch.zeros(2, SLOTS, 3, 4, 4, dtype=torch.uint8)
    bad[0, 2, 0, 0, 0] = 1
    for u8, mask, what in ((bad, torch.tensor([[1, 1, 0]] * 2), "non-zero padding"),
                           (torch.zeros(2, SLOTS, 3, 4, 4, dtype=torch.uint8), torch.tensor([[1, 1, 0], [1, 1, 1]]), "mixed masks")):
        try:
            compact(u8, mask)
        except RuntimeError:
            continue
        raise AssertionError(f"{what} did not raise")

    # patch 6: same batch after process_nested_dict_for_adv
    epochs, chunks = 2, 3
    traj = Trajectory.from_steps(fake_steps(epochs * chunks, slots=2, hw=8, seed=1, chunks=chunks), max_episode_length=350)
    a = process_nested_dict_for_adv(Trajectory._t03_orig_to_batch([traj]), epochs)
    b = process_nested_dict_for_adv(Trajectory.to_batch([traj]), epochs)
    assert flat_equal(a, b), "to_batch patch changes the actor batch"

    # patch 9: same trajectory as RLinf's from_steps; the chunks' forward_inputs are consumed
    ref = Trajectory._t03_orig_from_steps(fake_steps(epochs * chunks, slots=2, hw=8, seed=2, chunks=chunks), max_episode_length=350)
    steps = fake_steps(epochs * chunks, slots=2, hw=8, seed=2, chunks=chunks)
    new = Trajectory.from_steps(steps, max_episode_length=350)
    for f in new.__dataclass_fields__:
        x, y = getattr(ref, f), getattr(new, f)
        same = flat_equal(x, y) if isinstance(x, dict) else (
            torch.equal(x, y) and x.dtype == y.dtype if isinstance(x, torch.Tensor) else x == y)
        assert same, f"from_steps patch changes {f}"
    assert all(not s.forward_inputs for s in steps), "from_steps patch left chunk tensors behind"
    assert all(t.is_contiguous() for t in new.forward_inputs.values())

    # patch 10: same shuffled training batch, every field, with RLinf's shuffle
    for seed in (3, 4):
        def batch():
            t = Trajectory.from_steps(fake_steps(epochs * chunks, slots=2, hw=8, seed=seed, chunks=chunks), max_episode_length=350)
            return Trajectory.to_batch([t])
        ref_adv = process_nested_dict_for_adv(batch(), epochs)
        n = ref_adv["prev_logprobs"].shape[0] * ref_adv["prev_logprobs"].shape[1]
        shuffle_id = torch.randperm(n, generator=torch.Generator().manual_seed(seed))
        ref_train = process_nested_dict_for_train(ref_adv, shuffle_id)
        new_adv = shim_adv(batch(), epochs)
        assert isinstance(new_adv["forward_inputs"], shim._RecvLayout)
        assert flat_equal({k: v for k, v in ref_adv.items() if k != "forward_inputs"},
                          {k: v for k, v in new_adv.items() if k != "forward_inputs"}), "adv patch changes other fields"
        new_train = shim_train(new_adv, shuffle_id)
        assert list(ref_train) == list(new_train), (list(ref_train), list(new_train))
        assert flat_equal(ref_train, new_train), "in-place shuffle differs from RLinf's batch"
        assert all(t.is_contiguous() for t in new_train["forward_inputs"].values())
    try:
        shim_train(process_nested_dict_for_adv(batch(), epochs), shuffle_id)
    except RuntimeError:
        pass
    else:
        raise AssertionError("patched train accepted a batch not from the patched adv")
    return {"replay_images_bit_identical": True, "negative_cases_raise": True, "to_batch_same_batch": True,
            "from_steps_same_trajectory": True, "actor_shuffle_same_batch": True, "mallopt_set": shim._MALLOPT_OK}


def flat_equal(a, b):
    if a.keys() != b.keys():
        return False
    for k in a:
        if isinstance(a[k], dict):
            if not flat_equal(a[k], b[k]):
                return False
        elif a[k] is None or b[k] is None:
            if not (a[k] is None and b[k] is None):
                return False
        elif not (a[k].dtype == b[k].dtype and torch.equal(a[k], b[k])):
            return False
    return True


def fake_steps(n, slots, hw=HW, seed=0, chunks=25):
    g = torch.Generator().manual_seed(seed)
    steps = []
    for i in range(n):
        steps.append(SimpleNamespace(
            actions=torch.randn(ENVS, 14 * 7, generator=g), intervene_flags=None,
            rewards=torch.randn(ENVS, 14, generator=g), prev_logprobs=torch.randn(ENVS, 14, 7, generator=g),
            versions=torch.zeros(ENVS), dones=torch.zeros(ENVS, 14, dtype=torch.bool),
            initial_dones=torch.zeros(ENVS, 14, dtype=torch.bool) if i % chunks == 0 else None,
            truncations=None, initial_truncations=None, terminations=None, initial_terminations=None,
            prev_values=None, final_prev_values=None, curr_obs={}, next_obs={},
            forward_inputs={
                "chains": torch.randn(ENVS, DENOISE + 1, HORIZON, PER_DIM, generator=g),
                "denoise_inds": torch.zeros(ENVS, 1, dtype=torch.long),
                "pixel_values": torch.randint(0, 256, (ENVS, slots, 3, hw, hw), dtype=torch.uint8, generator=g),
                "image_mask": torch.tensor([[1, 1, 0]] * ENVS),
                "prompt_bytes": torch.zeros(ENVS, 512, dtype=torch.long),
                "prompt_len": torch.zeros(ENVS, dtype=torch.long),
                "state": torch.zeros(ENVS, 8), "action_mask": torch.ones(ENVS, HORIZON, PER_DIM),
                "embodiment_id": torch.zeros(ENVS, dtype=torch.long), "action": torch.zeros(ENVS, HORIZON * PER_DIM),
            }))
    return steps


def rss():
    with open("/proc/self/status") as f:
        kv = dict(line.split(":", 1) for line in f)
    return int(kv["VmRSS"].split()[0]) * 1024, int(kv["VmHWM"].split()[0]) * 1024


def reset_peak():
    with open("/proc/self/clear_refs", "w") as f:
        f.write("5")


def nbytes(x):
    if isinstance(x, torch.Tensor):
        return x.numel() * x.element_size()
    if isinstance(x, dict):
        return sum(nbytes(v) for v in x.values())
    return sum(nbytes(getattr(x, f)) for f in x.__dataclass_fields__ if isinstance(getattr(x, f), (torch.Tensor, dict)))


def stage_channel(n_steps, slots, patched):
    """ChannelWorker: per-chunk steps arrive, then Trajectory.from_steps at flush."""
    gc.collect()
    base = rss()[0]
    reset_peak()
    steps = fake_steps(n_steps, slots)
    from_steps = Trajectory.from_steps if patched else Trajectory._t03_orig_from_steps
    traj = from_steps(steps, max_episode_length=350)
    copy = nbytes(traj)
    peak = rss()[1] - base
    del steps
    gc.collect()
    held = rss()[0] - base  # what the process still holds while the trajectory is sent
    return copy, {"peak": peak / copy, "held_while_sending": held / copy}


def stage_actor(n_steps, slots, patched, patched_shuffle):
    """Actor: the received trajectory (whole tensors, as gloo recv allocates them),
    to_batch, process_nested_dict_for_adv, then the shuffled copy in run_training."""
    epochs = n_steps // 25
    small = Trajectory.from_steps(fake_steps(n_steps, slots, hw=1), max_episode_length=350)
    gc.collect()
    base = rss()[0]
    reset_peak()
    fi = dict(small.forward_inputs)
    fi["pixel_values"] = torch.randint(0, 256, (n_steps, ENVS, slots, 3, HW, HW), dtype=torch.uint8)
    small.forward_inputs = fi
    copy = nbytes(small)
    to_batch = Trajectory.to_batch if patched else Trajectory._t03_orig_to_batch
    adv, train_fn = (shim_adv, shim_train) if patched_shuffle else (process_nested_dict_for_adv, process_nested_dict_for_train)
    batch = adv(to_batch([small]), epochs)
    del small, fi
    gc.collect()
    recv_peak = rss()[1] - base
    reset_peak()
    n = batch["prev_logprobs"].shape[0] * batch["prev_logprobs"].shape[1]
    train = train_fn(batch, torch.randperm(n))
    batch = None
    train_peak = rss()[1] - base
    del train, batch
    return copy, {"recv_peak": recv_peak / copy, "train_peak": train_peak / copy}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--steps", type=int, default=100, help="chunk steps per update (400 = full update), multiple of 25")
    ap.add_argument("--stage", choices=["exact", "channel", "actor"], required=True)
    ap.add_argument("--slots", type=int, default=2)
    ap.add_argument("--orig-to-batch", action="store_true")
    ap.add_argument("--orig-from-steps", action="store_true")
    ap.add_argument("--orig-actor", action="store_true", help="RLinf's adv/train functions instead of patch 10")
    args = ap.parse_args()
    if args.stage == "exact":
        out = check_exactness()
    elif args.stage == "channel":
        copy, out = stage_channel(args.steps, args.slots, not args.orig_from_steps)
    else:
        copy, out = stage_actor(args.steps, args.slots, not args.orig_to_batch, not args.orig_actor)
    if args.stage != "exact":
        out = {"copy_GB": round(copy / GB, 3), **{k: round(v, 2) for k, v in out.items()}}
    out.update(stage=args.stage, steps=args.steps, slots=args.slots, orig_to_batch=args.orig_to_batch,
               orig_from_steps=args.orig_from_steps, orig_actor=args.orig_actor, mallopt_set=shim._MALLOPT_OK)
    print(json.dumps(out))


if __name__ == "__main__":
    main()
