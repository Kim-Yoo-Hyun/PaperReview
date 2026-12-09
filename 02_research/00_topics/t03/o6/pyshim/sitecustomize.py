# t03 O6 runtime shim, loaded via PYTHONPATH (o6/inside.sh). It first runs the
# smoke shim (/smoke/pyshim/sitecustomize.py, mounted read-only and unchanged:
# flash-attn hidden, eager attention matched to flash-attn masking, uint8 replay
# images, frozen VLM under no_grad), then adds the O6 patches selected by
# environment variables. Without O6_* variables only the smoke shim is active.
#
#   O6_SDE_EVAL=1  gate: evaluation actions come from the training sampler
#                  (_predict_action_batch_train: one stochastic denoising step,
#                  noise_level 0.5) instead of Evo-1's deterministic integrator.
#   O6_KL=1        prediction e: at every rollout step the rollout worker also
#                  computes, at the sampled stochastic step i and the path point
#                  x_i of the running (SFT) policy, the transition mean of each
#                  saved checkpoint's action head, and writes per state the KL
#                  between pairs of heads to o6_kl_pid<pid>.csv. Both sides have
#                  the same variance, so KL = sum (m_A - m_B)^2 / (2 sigma_i^2)
#                  over the executed 14 steps x 7 dims. Heads run in float32
#                  (weights as stored); the rollout itself is unchanged and draws
#                  the same random numbers in the same order. The meta file also
#                  records each head's parameter change from SFT per module
#                  (prediction f, window 0->10).
#   O6_NOTRAIN=1   the actor's run_training does nothing (rollout-only run).
#   O6_GRAD=1      predictions b, c: the actor's run_training computes, for every
#                  group of 8 episodes, the gradient of the training loss (same
#                  advantages, reward filter, ratio clip, episode-length weights;
#                  summed over the group) with respect to the trainable
#                  parameters, accumulates per-task sums and writes
#                  o6_grad.json. No optimizer or LR-scheduler step.
#   O6_NEXT_CKPTS  with O6_GRAD: "path,path" loaded into the actor, in order,
#                  after every O6_SEG_UPDATES updates (RLinf's own full-state-dict
#                  loader); the rollout receives them at the next weight sync.
#
# Checkpoint saving raises in every O6 training-entry run. Every O6 patch first
# checks the sha256 of the RLinf file it replaces code from (pinned commit
# 2348ece3) and raises on a mismatch.
import copy
import csv
import hashlib
import json
import os
import sys

_SMOKE = "/smoke/pyshim/sitecustomize.py"
_ns = {"__name__": "t03_smoke_shim", "__file__": _SMOKE}
exec(compile(open(_SMOKE).read(), _SMOKE, "exec"), _ns)
_PATCHES = _ns["_PATCHES"]

OUT = os.environ.get("O6_OUT", "/out")
_SHA = {
    "evo1_action_model.py": "266f9b8f3d1c682c2d12066e24155aa7126b1f241287f4914921ce67682167a6",
    "evo1_rl_head.py": "2c49b7b3e42cd7e7ff8a9bc8c03e28b9ca1e518a7e101d6d82318102d3a930d4",
    "embodied_fsdp_actor_worker.py": "9b8abf1f6ca0f90cbf2ee6969bb6969033d465ebb6765ce7aa405e807bf29d76",
    "fsdp_model_manager.py": "c7fe3719fcfbb17646e3b51a7bb666dd287043c22990edecd750e0b2d5e58e03",
}
UPDATES = (10, 20, 30, 40, 50, 60)
TRAIN = {0: "s0r2", 1: "s1r3", 2: "s2r2"}  # as TRAIN in ../smoke/queue.sh
CKPT = "/data/runs/{run}/libero_spatial_grpo_evo1/checkpoints/global_step_{u}/actor/model_state_dict/full_weights.pt"
# Wrapper prefixes that FSDP, activation checkpointing and torch.compile may add to parameter names.
WRAPPER_PREFIXES = ("_fsdp_wrapped_module.", "_checkpoint_wrapped_module.", "_orig_mod.")


def _clean(name):
    for w in WRAPPER_PREFIXES:
        name = name.replace(w, "")
    return name


def _fail(msg):
    raise RuntimeError(f"[t03 pyshim] O6: {msg}")


def _check_pinned(mod):
    name = os.path.basename(mod.__file__)
    with open(mod.__file__, "rb") as f:
        h = hashlib.sha256(f.read()).hexdigest()
    if h != _SHA[name]:
        _fail(f"{name} sha256 {h[:12]} is not the pinned RLinf 2348ece3 file")


def _task_map():
    with open(os.path.join(OUT, "tasks.json")) as f:
        return json.load(f)["language_to_task"]


def _chain(name, patch):
    prev = _PATCHES.get(name)

    def both(mod):
        if prev is not None:
            prev(mod)
        patch(mod)

    _PATCHES[name] = both


def _module_movement(a: dict, b: dict, prefix: str) -> dict:
    """Per owning module: elements, bit-level changes (same dtype only), squared L2."""
    out = {}
    for k, x in a.items():
        y = b[k]
        m = out.setdefault(f"{prefix}.{k}".rsplit(".", 1)[0], {"numel": 0, "changed": 0, "sq_diff": 0.0, "sq_norm": 0.0})
        m["numel"] += x.numel()
        if m["changed"] is not None and x.dtype == y.dtype:
            m["changed"] += int((x != y).sum())
        else:
            m["changed"] = None
        if x.is_floating_point():
            m["sq_diff"] += float((y.double() - x.double()).pow(2).sum())
            m["sq_norm"] += float(x.double().pow(2).sum())
    return out


# ------------------------------------------------------------ gate and (e)
def _patch_evo1_o6(mod):
    import torch

    _check_pinned(mod)
    rlh = mod.rlh
    _check_pinned(rlh)
    cls = mod.Evo1ForRLActionPrediction
    kl_state = {}

    @torch.no_grad()
    def _sample(self, env_obs, pack, kl):
        # Body of _predict_action_batch_train (pinned file), with the KL record
        # added after sampling and the replay packing optional.
        images, image_mask, prompts, norm_state, batch_size, device = self._encode_env_obs(env_obs)
        action_mask_3d = self._action_mask_3d(batch_size, device)
        embodiment_id = torch.zeros(batch_size, dtype=torch.long, device=device)
        autocast_enabled = device.type == "cuda"
        with torch.autocast(device_type="cuda", dtype=torch.bfloat16, enabled=autocast_enabled):
            fused = self.evo1.get_vl_embeddings(
                images=images, image_mask=image_mask, prompt=prompts, return_cls_only=False)
            state_t = self.evo1.prepare_state(norm_state)
            x_0, chains, denoise_inds, log_probs = rlh.rl_denoise_sample(
                self.evo1.action_head, fused_tokens=fused, state=state_t, embodiment_id=embodiment_id,
                action_mask_3d=action_mask_3d, denoise_steps=self.rl_denoising_steps,
                rl_cfg=self.rl_head_config, mode="train")
        if kl:
            _kl_record(self, fused, state_t, embodiment_id, action_mask_3d, chains, denoise_inds, prompts)
        prev_logprobs = self._reduce_logprobs(log_probs, denoise_inds)
        env_chunk_actions = self._finalize_env_action(x_0.float())
        if not pack:
            return env_chunk_actions, {"prev_logprobs": None, "prev_values": None, "forward_inputs": {}}
        forward_inputs = self._pack_forward_inputs(
            chains=chains, denoise_inds=denoise_inds, images=images, image_mask=image_mask,
            prompts=prompts, norm_state=norm_state, action_mask_3d=action_mask_3d,
            embodiment_id=embodiment_id, x_0=x_0, device=device)
        return env_chunk_actions, {"prev_logprobs": prev_logprobs.float().cpu(), "prev_values": None,
                                   "forward_inputs": forward_inputs}

    def _sampler_config(self):
        return {"noise_level": float(rlh.cfg_get(self.rl_head_config, "noise_level", 0.1)),
                "denoising_steps": int(self.rl_denoising_steps),
                "joint_logprob": bool(rlh.cfg_get(self.rl_head_config, "joint_logprob", False)),
                "ignore_last": bool(rlh.cfg_get(self.rl_head_config, "ignore_last", True)),
                "num_action_chunks": int(self.num_action_chunks),
                "valid_action_dim": int(self.valid_action_dim)}

    def _kl_init(self, device):
        cfg = _sampler_config(self)
        if cfg["joint_logprob"]:
            _fail("KL record assumes one stochastic step (joint_logprob False)")
        head = self.evo1.action_head
        prefix = next(n for n, m in self.named_modules() if m is head)
        sft = {k: v.detach().clone() for k, v in head.state_dict().items()}
        heads = {"sft": sft}
        dtypes = {"sft": sorted({str(v.dtype) for v in sft.values()})}
        movement = {}
        seeds = os.environ.get("O6_KL_SEEDS", "0 1 2").split()
        for s in seeds:
            for u in UPDATES:
                path = CKPT.format(run=TRAIN[int(s)], u=u)
                ck = torch.load(path, map_location="cpu", mmap=True, weights_only=True)
                missing = [k for k in sft if f"{prefix}.{k}" not in ck]
                if missing:
                    _fail(f"{path}: action-head keys missing under '{prefix}.', e.g. {missing[:3]}")
                bad = [k for k, v in sft.items() if tuple(ck[f"{prefix}.{k}"].shape) != tuple(v.shape)]
                if bad:
                    _fail(f"{path}: shape mismatch, e.g. {bad[:3]}")
                h = {k: ck[f"{prefix}.{k}"].to(device) for k in sft}
                heads[f"s{s}u{u}"] = h
                dtypes[f"s{s}u{u}"] = sorted({str(v.dtype) for v in h.values()})
                movement[f"s{s}u{u}"] = _module_movement(sft, h, prefix)
                del ck
        work = copy.deepcopy(head).float().eval()
        for p in work.parameters():
            p.requires_grad_(False)
        try:
            work.dtype = torch.float32  # flow_velocity casts its inputs to head.dtype
        except AttributeError:
            pass
        if getattr(work, "dtype", torch.float32) != torch.float32:
            _fail(f"work head dtype is {work.dtype}, expected float32")
        pairs = []
        for s in seeds:
            for u in UPDATES:
                prev = "sft" if u == UPDATES[0] else f"s{s}u{u - 10}"
                pairs.append((f"w_s{s}_{u}", prev, f"s{s}u{u}"))   # consecutive checkpoints (u-10 -> u)
            for u in UPDATES:
                pairs.append((f"c_s{s}_{u}", "sft", f"s{s}u{u}"))   # cumulative (SFT -> u)
        f = open(os.path.join(OUT, f"o6_kl_pid{os.getpid()}.csv"), "w", newline="", buffering=1)
        w = csv.writer(f)
        w.writerow(["call", "row", "task", "step", "sigma", "z_abs"] + [c for c, _, _ in pairs])
        meta = {"head_prefix": prefix, "head_tensors": len(sft), "head_numel": sum(v.numel() for v in sft.values()),
                "dtypes": dtypes, "pairs": pairs, "sampler": cfg, "head_movement_from_sft": movement,
                "note": "z_abs = mean |x_{i+1} - m_sft(x_i)| / sigma_i over 14x7; about 0.80 if the running head is reconstructed correctly"}
        with open(os.path.join(OUT, f"o6_kl_meta_pid{os.getpid()}.json"), "w") as mf:
            json.dump(meta, mf, indent=2)
        print(f"[t03 pyshim] O6 KL: {len(heads)} heads loaded, prefix '{prefix}'", file=sys.stderr)
        return {"heads": heads, "work": work, "work_sd": work.state_dict(), "pairs": pairs, "cfg": cfg,
                "lang": _task_map(), "file": f, "writer": w, "calls": 0}

    def _kl_record(self, fused, state_t, embodiment_id, action_mask_3d, chains, denoise_inds, prompts):
        st = kl_state.get(id(self))
        if st is None:
            st = kl_state[id(self)] = _kl_init(self, fused.device)
        cfg = st["cfg"]
        idx = int(denoise_inds[0, 0])
        if not bool((denoise_inds[:, 0] == idx).all()):
            _fail("stochastic step differs within the batch")
        C, V = cfg["num_action_chunks"], cfg["valid_action_dim"]
        mask = action_mask_3d.float()
        x = chains[:, idx].float()
        fused32 = fused.float()
        state32 = state_t.float() if state_t is not None else None
        means, std = {}, None
        for name, sd in st["heads"].items():
            for k, t in st["work_sd"].items():
                t.copy_(sd[k])
            ctx = rlh.build_context_tokens(st["work"], fused32, state32, embodiment_id)
            v = rlh.flow_velocity(st["work"], ctx, x * mask, idx, cfg["denoising_steps"], embodiment_id)
            m, std = rlh.flow_sde_mean_std(x, v, idx, cfg["denoising_steps"], cfg["noise_level"], "train")
            means[name] = (m * mask)[:, :C, :V]
        sigma = float(std[0, 0, 0])
        z = ((chains[:, idx + 1].float()[:, :C, :V] - means["sft"]) / sigma).abs().mean(dim=(1, 2)).tolist()
        cols = [(((means[a] - means[b]) ** 2).sum(dim=(1, 2)) / (2 * sigma * sigma)).tolist()
                for _, a, b in st["pairs"]]
        try:
            tasks = [st["lang"][p] for p in prompts]
        except KeyError as e:
            _fail(f"prompt not in tasks.json: {e}")
        st["calls"] += 1
        for r in range(len(prompts)):
            st["writer"].writerow([st["calls"], r, tasks[r], idx, f"{sigma:.6g}", f"{z[r]:.5f}"]
                                  + [f"{c[r]:.6g}" for c in cols])

    if os.environ.get("O6_KL"):
        def _predict_action_batch_train(self, env_obs):
            return _sample(self, env_obs, pack=True, kl=True)

        cls._predict_action_batch_train = _predict_action_batch_train
        print("[t03 pyshim] O6 (e): rollout records KL to saved checkpoints", file=sys.stderr)

    if os.environ.get("O6_SDE_EVAL"):
        orig = cls.predict_action_batch
        checked = []

        def predict_action_batch(self, env_obs, calculate_logprobs=False, calculate_values=False,
                                 return_obs=True, mode="eval", **kwargs):
            if mode != "eval":
                return orig(self, env_obs, calculate_logprobs=calculate_logprobs,
                            calculate_values=calculate_values, return_obs=return_obs, mode=mode, **kwargs)
            if not checked:
                cfg = _sampler_config(self)
                want = (float(os.environ["O6_EXPECT_NOISE"]), int(os.environ["O6_EXPECT_STEPS"]))
                if (cfg["noise_level"], cfg["denoising_steps"]) != want or cfg["joint_logprob"]:
                    _fail(f"eval sampler config {cfg} differs from training (noise, steps) {want}")
                with open(os.path.join(OUT, "o6_sde_config.json"), "w") as f:
                    json.dump(cfg, f, indent=2)
                checked.append(True)
            return _sample(self, env_obs, pack=False, kl=False)

        cls.predict_action_batch = predict_action_batch
        print("[t03 pyshim] O6 gate: eval actions from the training (SDE) sampler", file=sys.stderr)


# ------------------------------------------------------------------- (b)(c)
def _patch_actor_o6(mod):
    import torch
    from rlinf.utils.nested_dict_process import process_nested_dict_for_train, split_dict_to_chunk

    _check_pinned(mod)
    cls = mod.EmbodiedFSDPActor
    micro = int(os.environ.get("O6_MICRO", "8"))
    seg_updates = int(os.environ.get("O6_SEG_UPDATES", "0"))
    next_ckpts = [p for p in os.environ.get("O6_NEXT_CKPTS", "").split(",") if p]
    m_sketch = int(os.environ.get("O6_SKETCH_DIM", "262144"))
    sketch_seed, chunk = 20261208, 1 << 24
    gs = {}

    def _sum_agg(values, mask, *args, **kwargs):
        # Group gradient = sum over the group's loss elements. When RLinf switches
        # to masked_mean_ratio (episode-length weights, used in training), every
        # micro batch has the same size, so its .mean() is the same constant.
        return (values * mask).sum() if mask is not None else values.sum()

    def _init(self):
        named = list(self.model.named_parameters())
        params = [p for n, p in named if p.requires_grad]
        if any("embedder." in n for n, p in named if p.requires_grad):
            _fail("a trainable parameter is inside the VLM")
        if self.grad_scaler.is_enabled():
            _fail("grad scaler enabled; group gradients would be scaled")
        dev = params[0].device
        P = sum(p.numel() for p in params)
        n_tasks = len(_task_map())
        print(f"[t03 pyshim] O6 GRAD: {len(params)} trainable tensors, {P} elements", file=sys.stderr)
        return {"params": params, "P": P, "dev": dev, "lang": _task_map(), "n_tasks": n_tasks,
                "S": torch.zeros(n_tasks, P, device=dev), "g": torch.zeros(P, device=dev),
                "groups": [], "sk": [], "update": 0, "seg": 0,
                "seg_names": [os.environ.get("O6_FIRST_LABEL", "start")] + next_ckpts}

    def _sketch(st, v):
        # CountSketch of v (same hash in every run), used only for bootstrap intervals.
        out = torch.zeros(m_sketch, device=st["dev"])
        gen = torch.Generator(device=st["dev"])
        for c, a in enumerate(range(0, st["P"], chunk)):
            b = min(a + chunk, st["P"])
            gen.manual_seed(sketch_seed + c)
            h = torch.randint(0, m_sketch, (b - a,), generator=gen, device=st["dev"])
            sgn = torch.randint(0, 2, (b - a,), generator=gen, device=st["dev"]).float().mul_(2).sub_(1)
            out.index_add_(0, h, v[a:b] * sgn)
        return out.cpu()

    def _flat_grad(self, st):
        g, off = st["g"], 0
        for p in st["params"]:
            n = p.numel()
            if p.grad is None:
                g[off:off + n].zero_()
            else:
                g[off:off + n].copy_(p.grad.reshape(-1))
            off += n
        for n_, p in self.model.named_parameters():
            if not p.requires_grad and p.grad is not None:
                _fail(f"frozen parameter {n_} has a gradient")
        return g

    def _slice(d, sl, batch):
        out = {}
        for k, v in d.items():
            if isinstance(v, dict):
                out[k] = _slice(v, sl, batch)
            elif isinstance(v, torch.Tensor):
                if v.dim() < 2 or v.shape[1] != batch:
                    _fail(f"rollout field {k} shape {tuple(v.shape)} has no batch axis {batch}")
                out[k] = v[:, sl]
            else:
                out[k] = v
        return out

    def _gram(S):
        # S S^T in float64, chunked (10 x 4M float64 = 0.34 GB per temporary).
        acc = torch.zeros(S.shape[0], S.shape[0], dtype=torch.float64, device=S.device)
        step = 1 << 22
        for a in range(0, S.shape[1], step):
            B = S[:, a:a + step].double()
            acc += B @ B.T
        return acc.cpu().tolist()

    def _write(st):
        n = [sum(1 for gr in st["groups"] if gr["task"] == k) for k in range(st["n_tasks"])]
        res = {"param_numel": st["P"], "trainable_tensors": len(st["params"]), "micro_batch_rows": micro,
               "updates_done": st["update"], "segments": st["seg_names"], "seg_updates": seg_updates,
               "sketch_dim": m_sketch, "sketch_seed": sketch_seed, "groups": st["groups"], "n": n,
               "S_gram": _gram(st["S"])}
        if st["sk"]:
            K = torch.stack(st["sk"]).double()
            res["sketch_gram"] = (K @ K.T).tolist()
        tmp = os.path.join(OUT, "o6_grad.json.tmp")
        with open(tmp, "w") as f:
            json.dump(res, f)
        os.replace(tmp, os.path.join(OUT, "o6_grad.json"))

    def _switch(self, st):
        # Load the next checkpoint into the actor with RLinf's full-state-dict
        # loader, then check every trainable tensor against the file.
        path = next_ckpts[st["seg"]]
        sd = torch.load(path, map_location="cpu", weights_only=True)
        self.load_model_with_state_dict(sd, cpu_offload=False, full_state_dict=True)
        for n_, p in self.model.named_parameters():
            if p.requires_grad:
                ref = sd[_clean(n_)].to(device=p.device, dtype=p.dtype)
                if not torch.equal(p.detach(), ref):
                    _fail(f"after loading {path}, {n_} differs from the file")
        st["seg"] += 1
        del sd
        print(f"[t03 pyshim] O6 GRAD: actor now at {path}", file=sys.stderr)

    def run_training_o6(self):
        if self.is_weight_offloaded:
            self.load_param_and_grad(self.device)
        st = gs.get("st") or gs.setdefault("st", _init(self))
        st["update"] += 1
        self.model.train()
        rb = self.rollout_batch
        n_chunk, batch = rb["prev_logprobs"].shape[:2]
        G = int(self.cfg.algorithm.group_size)
        if batch % G or (n_chunk * G) % micro:
            _fail(f"batch {batch} / group {G} / micro {micro} do not divide")
        saved = (self.loss_agg_func, self.gradient_accumulation)
        self.loss_agg_func, self.gradient_accumulation = _sum_agg, 1
        fi = rb["forward_inputs"]
        try:
            for p in range(batch // G):
                sl = slice(p * G, (p + 1) * G)
                prompts = set()
                for b in range(p * G, (p + 1) * G):
                    n = int(fi["prompt_len"][0, b].reshape(-1)[0])
                    prompts.add(bytes(fi["prompt_bytes"][0, b, :n].tolist()).decode("utf-8", errors="ignore"))
                if len(prompts) != 1:
                    _fail(f"group {p} mixes prompts {prompts}")
                task = st["lang"].get(prompts.pop())
                if task is None:
                    _fail("group prompt not in tasks.json")
                reward_sum = rb["rewards"][:, sl].float().sum(dim=tuple(i for i in range(rb["rewards"].dim()) if i != 1))
                filtered = not bool(rb["loss_mask"][:, sl].any())
                self.optimizer.zero_grad()
                metrics = {}
                if filtered:
                    st["g"].zero_()
                    g = st["g"]
                else:
                    group = _slice(rb, sl, batch)
                    flat = process_nested_dict_for_train(group, torch.arange(n_chunk * G))
                    for mb in split_dict_to_chunk(flat, n_chunk * G // micro):
                        self.train_micro_batch(micro_batch=mb, metrics=metrics, is_last=True)
                    g = _flat_grad(self, st)
                kl = metrics.get("actor/approx_kl", [])
                st["S"][task].add_(g)
                st["sk"].append(_sketch(st, g))
                st["groups"].append({
                    "update": st["update"], "segment": st["seg_names"][st["seg"]], "group": p, "task": task,
                    "filtered": filtered, "reward_sum": [round(float(r), 4) for r in reward_sum],
                    "successes": int((reward_sum > 0.5).sum()),
                    "sqnorm": float((g * g).sum(dtype=torch.float64)),
                    "approx_kl_mean": sum(kl) / len(kl) if kl else None})
        finally:
            self.loss_agg_func, self.gradient_accumulation = saved
            self.optimizer.zero_grad()
        _write(st)
        if seg_updates and st["update"] % seg_updates == 0 and st["seg"] < len(next_ckpts):
            _switch(self, st)
        return {"o6/groups": float(batch // G), "o6/update": float(st["update"])}

    def run_training_noop(self):
        return {}

    if os.environ.get("O6_GRAD"):
        cls.run_training = run_training_o6
        print("[t03 pyshim] O6 (b)(c): actor measures per-group gradients; no optimizer step", file=sys.stderr)
    elif os.environ.get("O6_NOTRAIN"):
        cls.run_training = run_training_noop
        print("[t03 pyshim] O6: actor does not train (rollout-only run)", file=sys.stderr)


def _patch_fsdp_manager_o6(mod):
    _check_pinned(mod)  # _switch uses FSDPModelManager.load_model_with_state_dict


def _patch_runner_o6(mod):
    def _save_checkpoint(self):
        _fail("O6 run must not save a checkpoint")

    mod.EmbodiedRunner._save_checkpoint = _save_checkpoint


if any(os.environ.get(k) for k in ("O6_SDE_EVAL", "O6_KL")):
    _chain("rlinf.models.embodiment.evo1.evo1_action_model", _patch_evo1_o6)
if any(os.environ.get(k) for k in ("O6_GRAD", "O6_NOTRAIN")):
    _chain("rlinf.workers.actor.embodied_fsdp_actor_worker", _patch_actor_o6)
    _chain("rlinf.runners.embodied_runner", _patch_runner_o6)
if os.environ.get("O6_GRAD"):
    _chain("rlinf.hybrid_engines.fsdp.fsdp_model_manager", _patch_fsdp_manager_o6)
