# t03 smoke runtime shim, loaded via PYTHONPATH (inside.sh). Nothing in the image
# or in the RLinf checkout is modified; the patches below are applied when the
# target modules are imported.
#
# 1) The image's flash-attn 2.8.3 has kernels for sm_80/sm_90 only; the RTX 5090
#    is sm_120. A None entry in sys.modules makes `import flash_attn` raise
#    ModuleNotFoundError and importlib.util.find_spec("flash_attn") return None,
#    so Evo-1 (flash_attn_is_available) and transformers both see it as missing
#    and InternVL3 loads its standard ("eager") attention path.
#
# 2) That path is not equivalent for Evo-1. Evo-1 pads the prompt to 1024 tokens
#    and masks empty camera slots, and its action head reads every position of
#    the LLM output without a mask. With flash-attn (how the checkpoint was
#    trained), masked query positions get a zero attention output (unpad/pad);
#    with eager attention they attend to earlier tokens and get non-zero values.
#    The Qwen2 patch zeroes the eager attention output at masked query positions
#    (a query is masked when its own key is masked, i.e. the mask diagonal), so
#    each layer matches flash-attn's varlen semantics.
#
# 3) Memory only, numerically lossless. RLinf's Evo-1 wrapper keeps the replay
#    images as float32 [B, 3 slots, 3, 448, 448] (about 7 MB per env step), which
#    filled the 62 GB host RAM after about 3 rollout epochs. The images are the
#    env's uint8 frames divided by 255 on CPU (LIBERO renders at 448, no resize),
#    so the Evo-1 patch stores round(x * 255) as uint8 and converts back with the
#    same CPU float32 division at replay. Every packed batch is checked to round-trip
#    exactly; a mismatch raises instead of training on altered inputs.
#
# 4) Memory only, same update. In the actor's replay forward the frozen VLM is
#    run with autograd on: FSDP (use_orig_params) hands it views of a flat
#    parameter that requires grad, so ViT and LLM activations are kept for a
#    backward that produces nothing used (one sample took 12.7 GB; micro batch
#    4 and 16 ran out of the 32 GB GPU). 20261207-graddebug1 showed that frozen
#    parameters never get .grad, so the optimizer and clip_grad_norm_ see only
#    the 114 trainable (action head) tensors. No trainable parameter is upstream
#    of the fused VLM tokens, so computing the VLM part under no_grad leaves every
#    trainable gradient unchanged. Module modes (train/eval, dropout) are
#    untouched. The FSDP-manager patch checks, before the first optimizer step is
#    applied, that no trainable parameter is inside the VLM (evo1.embedder) and
#    that frozen parameters carry no gradient; otherwise it raises.
#
# 5)-7) Memory only, same values (added 2026-12-08 after the 20261207 main run:
#    all three seeds were stopped by Ray's host-RAM monitor right after the first
#    update's 16 rollout epochs, with the actor at 16.0 GB and the trajectory
#    channel at 11.5 GB). One update's trajectory is ~5.8 GB, 97% replay images,
#    and it was held up to five times at once.
# 5) Evo-1 has 3 image slots; LIBERO fills 2 and the third is an all-zero padding
#    view (image_mask 0, data_pipeline.build_evo1_inputs). The pack patch stores
#    only the unmasked slots and the replay patch puts the zero view back, so the
#    model sees the identical float tensor. It raises unless every sample in the
#    batch has the same mask and the dropped slots are exactly zero.
# 6) Trajectory.to_batch with one trajectory (one env worker, one actor) copies
#    every tensor with a one-element torch.cat. The patch returns the received
#    tensors as they are; the next step (process_nested_dict_for_adv) copies them
#    anyway.
# 7) The actor keeps the previous update's batch (self.rollout_batch) through the
#    next rollout and until the new batch replaces it. The patch drops it when
#    the actor starts waiting for the next trajectories; nothing reads it after
#    run_training.
#
# 8)-10) Memory only, same values (added 2026-12-09 after seed 1 of the main run,
#    20261209-s1r2, was stopped by Ray's monitor at update 30: channel 11.7 GB and
#    actor 14.4 GB at once, 59.75 of 62.43 GB on the host).
# 8) Allocations of 1 MiB and more are served by mmap and returned to the OS on
#    free (glibc's default threshold adapts up to 32 MiB). The trajectory
#    channel's per-chunk replay images (~9.6 MB each) otherwise stayed in glibc
#    arenas after an update; in some updates the next update's chunks did not
#    reuse them and the channel held ~3.3 GB more at the hand-off.
# 9) Trajectory.from_steps stacks every chunk's forward_inputs with torch.stack
#    while the chunks are still held, so the channel held the trajectory twice.
#    The patch copies chunk by chunk into the stacked tensor and drops each
#    chunk's tensor once copied (with 8, that memory goes back at once). Same
#    result as put_tensor_device(stack_list_of_dict_tensor(...), "cpu"); the
#    chunks' forward_inputs are consumed (RLinf deletes the chunks right after).
# 10) The actor made two full copies of forward_inputs: the epoch/chunk transpose
#    in process_nested_dict_for_adv and the shuffle in process_nested_dict_for_train.
#    The patch leaves forward_inputs in the received layout until training and
#    then moves the rows in place into the shuffled order of the composed index,
#    so forward_inputs is never held twice. Same tensors as the two steps; any
#    other reader of forward_inputs in between fails loudly (in this config
#    nothing reads it: loss_type actor, recompute_logprobs false).
import ctypes
import functools
import gc
import importlib.abc
import importlib.util
import os
import sys

sys.modules["flash_attn"] = None

_M_MMAP_THRESHOLD = -3  # glibc mallopt parameter (item 8)
try:
    _MALLOPT_OK = ctypes.CDLL("libc.so.6").mallopt(_M_MMAP_THRESHOLD, 1 << 20) == 1
except OSError:
    _MALLOPT_OK = False


def _patch_qwen2(mod):
    import torch

    orig = mod.eager_attention_forward

    def eager_attention_forward_varlen_like(module, query, key, value, attention_mask, *args, **kwargs):
        out, weights = orig(module, query, key, value, attention_mask, *args, **kwargs)
        if attention_mask is not None and attention_mask.dim() == 4:
            q_len = query.shape[-2]
            if attention_mask.shape[-2] == q_len and attention_mask.shape[-1] >= q_len:
                diag = torch.diagonal(attention_mask[..., :q_len, -q_len:], dim1=-2, dim2=-1)
                masked_q = ~diag if diag.dtype == torch.bool else diag < -1.0  # (B, 1|H, Q)
                out = out.masked_fill(masked_q[:, 0, :, None, None], 0.0)  # out: (B, Q, H, D)
        return out, weights

    mod.eager_attention_forward = eager_attention_forward_varlen_like
    print("[t03 pyshim] qwen2 eager attention: masked query outputs set to zero", file=sys.stderr)


def _patch_evo1(mod):
    import torch

    cls = mod.Evo1ForRLActionPrediction
    orig_pack = cls._pack_forward_inputs
    orig_forward = cls.default_forward

    # On CPU, as in RLinf's _to_chw_float. CUDA computes a scalar division as a
    # reciprocal multiply and differs in the last bit for 126 of the 256 values.
    def _to_float(u8):
        return u8.cpu().float().div_(255.0)

    def _slots(image_mask, n_stored):
        # Slots kept in storage: the unmasked ones, identical for every sample.
        m = image_mask.cpu()
        if m.dim() != 2 or not bool((m == m[0]).all()):
            raise RuntimeError("[t03 pyshim] image_mask differs across samples; compact replay images need one mask")
        keep = m[0] != 0
        if n_stored not in (m.shape[1], int(keep.sum())):
            raise RuntimeError(f"[t03 pyshim] stored views {n_stored} match neither {m.shape[1]} slots nor {int(keep.sum())} unmasked")
        return keep

    def _compact(u8, image_mask):
        keep = _slots(image_mask, u8.shape[1])
        if bool(keep.all()):
            return u8
        if bool(u8[:, ~keep].any()):
            raise RuntimeError("[t03 pyshim] a masked image slot is not all zero; dropping it would be lossy")
        return u8[:, keep].contiguous()

    def _expand(u8, image_mask):
        keep = _slots(image_mask, u8.shape[1])
        if u8.shape[1] == keep.numel():
            return u8
        full = torch.zeros((u8.shape[0], keep.numel(), *u8.shape[2:]), dtype=torch.uint8)
        full[:, keep] = u8.cpu()
        return full

    def _pack_forward_inputs_uint8(self, **kwargs):
        out = orig_pack(self, **kwargs)
        pv = out["pixel_values"]
        u8 = torch.round(pv * 255.0).clamp_(0, 255).to(torch.uint8)
        if not torch.equal(_to_float(u8), pv.cpu()):
            raise RuntimeError("[t03 pyshim] pixel_values are not uint8/255; uint8 replay storage would be lossy")
        u8 = _compact(u8.cpu(), out["image_mask"]).to(pv.device)
        if not torch.equal(_to_float(_expand(u8, out["image_mask"])), pv.cpu()):
            raise RuntimeError("[t03 pyshim] compact replay images do not round-trip")
        out["pixel_values"] = u8
        return out

    calls = [0]

    def _memdebug(model, pv):
        # Diagnostic only (T03_MEMDEBUG=1): GPU memory per replay call.
        import gc
        import os

        calls[0] += 1
        n = calls[0]
        gb = 1024**3
        with open(f"/out/memdebug_pid{os.getpid()}.txt", "a") as f:
            f.write(f"call={n} grad={torch.is_grad_enabled()} train={model.training} pv={tuple(pv.shape)} "
                    f"alloc={torch.cuda.memory_allocated() / gb:.2f}GB max={torch.cuda.max_memory_allocated() / gb:.2f}GB\n")
            if n in (1, 41, 201):
                big = []
                for o in gc.get_objects():
                    try:
                        if torch.is_tensor(o) and o.is_cuda:
                            big.append((o.numel() * o.element_size(), tuple(o.shape), str(o.dtype), o.requires_grad, o.grad_fn is not None))
                    except Exception:
                        pass
                big.sort(reverse=True)
                f.write(f"  cuda tensors={len(big)} total={sum(b[0] for b in big) / gb:.2f}GB top:\n")
                for b in big[:12]:
                    f.write(f"    {b[0] / 1024**2:9.1f}MB {b[1]} {b[2]} req_grad={b[3]} has_grad_fn={b[4]}\n")

    def default_forward_uint8(self, forward_inputs, *args, **kwargs):
        pv = forward_inputs["pixel_values"]
        if os.environ.get("T03_MEMDEBUG"):
            _memdebug(self, pv)
        if pv.dtype == torch.uint8:
            forward_inputs = dict(forward_inputs)
            forward_inputs["pixel_values"] = _to_float(_expand(pv, forward_inputs["image_mask"]))
        if not torch.is_grad_enabled():
            return orig_forward(self, forward_inputs, *args, **kwargs)
        vl = self.evo1.get_vl_embeddings

        def get_vl_embeddings_no_grad(*a, **k):
            with torch.no_grad():
                return vl(*a, **k)

        self.evo1.get_vl_embeddings = get_vl_embeddings_no_grad
        try:
            return orig_forward(self, forward_inputs, *args, **kwargs)
        finally:
            del self.evo1.get_vl_embeddings

    cls._pack_forward_inputs = _pack_forward_inputs_uint8
    cls.default_forward = default_forward_uint8
    cls._t03_compact, cls._t03_expand = staticmethod(_compact), staticmethod(_expand)  # for memcheck.py
    print("[t03 pyshim] evo1 replay: images stored as uint8 without zero padding slots (exact round-trip checked); "
          "frozen VLM under no_grad", file=sys.stderr)


def _stack_release(dicts):
    # Item 9: put_tensor_device(stack_list_of_dict_tensor(dicts), "cpu"), copying
    # one chunk at a time and deleting each chunk's tensor once it is copied.
    import torch

    if len({id(d) for d in dicts}) != len(dicts):
        raise RuntimeError("[t03 pyshim] from_steps: chunks share a forward_inputs dict")
    ret = {}
    for key in list(dicts[0].keys()):
        v0 = dicts[0][key]
        if isinstance(v0, torch.Tensor):
            out = torch.empty((len(dicts), *v0.shape), dtype=v0.dtype)
            for i, d in enumerate(dicts):
                v = d[key]
                if not isinstance(v, torch.Tensor) or v.shape != v0.shape or v.dtype != v0.dtype:
                    raise RuntimeError(f"[t03 pyshim] from_steps: forward_inputs[{key!r}] differs across chunks")
                out[i].copy_(v)
                if i:
                    del d[key]
                v = None
            del dicts[0][key]
            v0 = None
            ret[key] = out
        elif isinstance(v0, dict):
            ret[key] = _stack_release([d[key] for d in dicts])
        elif v0 is None:
            pass
        else:
            raise ValueError(f"{key=}, {type(v0)} is not supported!")
    return ret


class _RecvLayout:
    """Item 10: forward_inputs still in the received [epochs*chunks, envs, ...]
    layout. Only the patched process_nested_dict_for_train reads it."""

    __slots__ = ("tensors", "rollout_epoch")

    def __init__(self, tensors, rollout_epoch):
        self.tensors, self.rollout_epoch = tensors, rollout_epoch


_TRAIN_TRIMMED = ("dones", "terminations", "truncations", "prev_values")


def _permute_rows_(flat, k):
    # flat[j] <- flat[k[j]] for every j, in place, following the cycles of k.
    k = k.tolist()
    done = bytearray(len(k))
    for start in range(len(k)):
        if done[start]:
            continue
        done[start] = 1
        if k[start] == start:
            continue
        tmp = flat[start].clone()
        cur = start
        while True:
            nxt = k[cur]
            if nxt == start:
                flat[cur].copy_(tmp)
                break
            flat[cur].copy_(flat[nxt])
            done[nxt] = 1
            cur = nxt


def _make_actor_batch_fns(orig_adv, orig_train):
    """Item 10: drop-in replacements for RLinf's process_nested_dict_for_adv and
    process_nested_dict_for_train in the actor module (also used by memcheck.py)."""
    import torch

    def process_nested_dict_for_adv(nested_dict, rollout_epoch):
        fi = nested_dict.get("forward_inputs")
        if (not isinstance(fi, dict) or not fi or not all(isinstance(v, torch.Tensor) for v in fi.values())
                or any(k in _TRAIN_TRIMMED or "env_info" in k for k in fi)):
            raise RuntimeError("[t03 pyshim] actor batch: forward_inputs is not a flat dict of tensors")
        rest = orig_adv({k: v for k, v in nested_dict.items() if k != "forward_inputs"}, rollout_epoch)
        layout = _RecvLayout(dict(fi), rollout_epoch)
        return {k: (layout if k == "forward_inputs" else rest[k])
                for k in nested_dict if k == "forward_inputs" or k in rest}

    def process_nested_dict_for_train(nested_dict, shuffle_id):
        layout = nested_dict.get("forward_inputs")
        if not isinstance(layout, _RecvLayout):
            raise RuntimeError("[t03 pyshim] actor batch: forward_inputs did not come from the patched process_nested_dict_for_adv")
        rest = orig_train({k: v for k, v in nested_dict.items() if k != "forward_inputs"}, shuffle_id)
        e, fi = layout.rollout_epoch, {}
        for key, v in layout.tensors.items():
            t, b = v.shape[0], v.shape[1]
            if t % e or shuffle_id.numel() != t * b:
                raise RuntimeError(f"[t03 pyshim] actor batch: forward_inputs[{key!r}] {tuple(v.shape)} does not match "
                                   f"{e} epochs and {shuffle_id.numel()} samples")
            # adv layout [chunk, epoch*env] flattened, then shuffled: row j is
            # received row idx[shuffle_id[j]] of [epoch*chunk*env]
            idx = torch.arange(t * b).reshape(e, t // e, b).transpose(0, 1).reshape(-1)
            k = idx[shuffle_id.cpu()]
            if not torch.equal(torch.sort(k).values, torch.arange(t * b)):
                raise RuntimeError("[t03 pyshim] actor batch: shuffle is not a permutation")
            flat = v.contiguous().view(t * b, *v.shape[2:])
            _permute_rows_(flat, k)
            fi[key] = flat
        layout.tensors = None
        return {k: (fi if k == "forward_inputs" else rest[k])
                for k in nested_dict if k == "forward_inputs" or k in rest}

    return process_nested_dict_for_adv, process_nested_dict_for_train


def _patch_embodied_types(mod):
    import torch

    cls = mod.Trajectory
    orig_from_steps = cls.from_steps.__func__
    logged = [False]

    def from_steps_release(klass, steps, *, max_episode_length=0):
        fi = [s.forward_inputs for s in steps if s.forward_inputs]
        stacked = _stack_release(fi) if fi else None
        trajectory = orig_from_steps(klass, steps, max_episode_length=max_episode_length)
        if stacked is not None:
            trajectory.forward_inputs = stacked
        if not logged[0]:
            logged[0] = True
            print(f"[t03 pyshim] from_steps: forward_inputs stacked chunk by chunk (pid {os.getpid()}, "
                  f"mmap threshold 1 MiB set: {_MALLOPT_OK})", file=sys.stderr)
        return trajectory

    cls.from_steps = classmethod(from_steps_release)
    cls._t03_orig_from_steps = classmethod(orig_from_steps)  # for memcheck.py
    orig = cls.to_batch.__func__

    def to_batch_single_no_copy(klass, trajectories):
        if len(trajectories) != 1:
            return orig(klass, trajectories)
        (t,) = trajectories
        batch = {}
        for name in ("curr_obs", "next_obs", "forward_inputs"):
            if getattr(t, name):
                batch[name] = dict(getattr(t, name))
        for name in t.__dataclass_fields__:
            if isinstance(getattr(t, name), torch.Tensor):
                batch[name] = getattr(t, name)
        return batch

    cls.to_batch = classmethod(to_batch_single_no_copy)
    cls._t03_orig_to_batch = classmethod(orig)  # for memcheck.py
    print("[t03 pyshim] Trajectory.to_batch: no copy for a single trajectory", file=sys.stderr)


def _patch_actor(mod):
    cls = mod.EmbodiedFSDPActor
    orig = cls.recv_rollout_trajectories

    @functools.wraps(orig)
    async def recv_rollout_trajectories(self, input_channel):
        self.rollout_batch = None
        gc.collect()
        return await orig(self, input_channel)

    cls.recv_rollout_trajectories = recv_rollout_trajectories
    mod.process_nested_dict_for_adv, mod.process_nested_dict_for_train = _make_actor_batch_fns(
        mod.process_nested_dict_for_adv, mod.process_nested_dict_for_train)
    print("[t03 pyshim] actor: previous rollout batch dropped before the next one is received; "
          f"forward_inputs shuffled in place (mmap threshold 1 MiB set: {_MALLOPT_OK})", file=sys.stderr)


def _patch_fsdp_manager(mod):
    # Before each optimizer step (outside forward, where parameters are the real
    # registered ones): which parameters carry a gradient. no_shard clips with
    # torch.nn.utils.clip_grad_norm_ over model.parameters(), which skips params
    # whose .grad is None. Check (always): no trainable parameter inside the VLM
    # and no gradient on a frozen one, i.e. the conditions under which the
    # no_grad VLM replay (item 4) leaves the update unchanged. Log with
    # T03_MEMDEBUG=1.
    cls = mod.FSDPModelManager
    orig_step = cls.optimizer_step

    def optimizer_step_checked(self):
        tr, fr, vlm_trainable, n_vlm = [], [], [], 0
        for name, p in self.model.named_parameters():
            if "embedder." in name:
                n_vlm += 1
                if p.requires_grad:
                    vlm_trainable.append(name)
            if p.grad is not None:
                (tr if p.requires_grad else fr).append((name, p.grad.detach().float().norm().item()))
        if os.environ.get("T03_MEMDEBUG"):
            norm = lambda xs: sum(v * v for _, v in xs) ** 0.5
            with open(f"/out/graddebug_pid{os.getpid()}.txt", "a") as f:
                f.write(f"step trainable_with_grad={len(tr)} norm={norm(tr):.6g} "
                        f"frozen_with_grad={len(fr)} norm={norm(fr):.6g} "
                        f"vlm_params={n_vlm} vlm_trainable={len(vlm_trainable)} first_trainable={tr[0][0] if tr else None}\n")
        if n_vlm == 0 or vlm_trainable or fr:
            raise RuntimeError(f"[t03 pyshim] no_grad VLM replay invalid: VLM params found {n_vlm}, trainable VLM params {vlm_trainable[:3]}, "
                               f"frozen params with grad {[n for n, _ in fr[:3]]}")
        return orig_step(self)

    cls.optimizer_step = optimizer_step_checked
    print("[t03 pyshim] fsdp optimizer_step: frozen-VLM gradient conditions checked", file=sys.stderr)


_PATCHES = {
    "transformers.models.qwen2.modeling_qwen2": _patch_qwen2,
    "rlinf.models.embodiment.evo1.evo1_action_model": _patch_evo1,
    "rlinf.hybrid_engines.fsdp.fsdp_model_manager": _patch_fsdp_manager,
    "rlinf.data.schema.embodied_types": _patch_embodied_types,
    "rlinf.workers.actor.embodied_fsdp_actor_worker": _patch_actor,
}


class _PostImportPatcher(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path, target=None):
        patch = _PATCHES.get(name)
        if patch is None:
            return None
        sys.meta_path.remove(self)
        try:
            spec = importlib.util.find_spec(name)
        finally:
            sys.meta_path.insert(0, self)
        if spec is None or spec.loader is None:
            return spec
        exec_module = spec.loader.exec_module

        def exec_and_patch(module):
            exec_module(module)
            patch(module)

        spec.loader.exec_module = exec_and_patch
        return spec


sys.meta_path.insert(0, _PostImportPatcher())
