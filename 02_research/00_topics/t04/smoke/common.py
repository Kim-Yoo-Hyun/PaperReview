"""Shared pieces of the t04 stage-0 scripts: LIBERO episodes and the two policies' official input paths.

Each policy keeps its own official LIBERO evaluation setting (BS-002 §7):
- SmolVLA `lerobot/smolvla_libero` 1611e7bf as `lerobot-eval --env.type=libero` (LeRobot 0.4.4) feeds it:
  256×256 frames rotated 180°, state = eef pos + axis-angle + finger qpos (LiberoProcessorStep,
  processor/env_processor.py), the checkpoint's pre/post processors, `select_action` queue of
  `n_action_steps`, seed 1000 (configs/eval.py:38).
- π0.5 `pi05_libero` as openpi 215abfb2 examples/libero/main.py feeds it: 256×256 frames rotated 180°
  and resized with padding to 224, the same state, `replan_steps` 5 of the 10-step chunk, seed 7.
Both: LIBERO-10 fixed initial states via `set_init_state`, 10 no-op steps, at most 520 steps
(both codebases' value for libero_10), success = `check_success()` (env.step's done).
Imports are lazy because the two policies live in different images (t05:0.1, t04-openpi:0.1).
"""
from __future__ import annotations

import time

import numpy as np

SUITE = "libero_10"
MAX_STEPS = 520
WAIT_STEPS = 10
RES = 256
DUMMY = [0.0] * 6 + [-1.0]
SUCCESS_CRITERION = "LIBERO check_success() within 520 steps after 10 no-op steps (rlinf-libero 0.1.3)"
SMOLVLA_REPO = "lerobot/smolvla_libero"  # resolved offline to 1611e7bf through refs/main (fetch_models.py)
PI05_CKPT = "gs://openpi-assets/checkpoints/pi05_libero"  # resolved offline under OPENPI_DATA_HOME
OFFICIAL_SEED = {"smolvla": 1000, "pi05": 7}


def suite():
    from libero.libero import benchmark
    return benchmark.get_benchmark(SUITE)()


def make_env(bench, task_id: int, seed: int):
    from libero.libero.envs import OffScreenRenderEnv
    env = OffScreenRenderEnv(bddl_file_name=bench.get_task_bddl_file_path(task_id),
                             camera_heights=RES, camera_widths=RES)
    env.seed(seed)
    return env


def start_episode(env, init_state):
    env.reset()
    obs = env.set_init_state(init_state)
    for _ in range(WAIT_STEPS):
        obs, _, _, _ = env.step(DUMMY)
    return obs


def state8(obs) -> np.ndarray:
    import robosuite.utils.transform_utils as T
    return np.concatenate([obs["robot0_eef_pos"], T.quat2axisangle(np.asarray(obs["robot0_eef_quat"], float)),
                           obs["robot0_gripper_qpos"]]).astype(np.float32)


class SmolVLA:
    """lerobot/smolvla_libero through LeRobot 0.4.4's own policy and processors."""

    name = "smolvla"

    def __init__(self, device: str = "cuda", n_action_steps: int | None = None):
        import torch
        from lerobot.policies.factory import make_pre_post_processors
        from lerobot.policies.smolvla.modeling_smolvla import SmolVLAPolicy
        self.torch, self.device = torch, device
        self.policy = SmolVLAPolicy.from_pretrained(SMOLVLA_REPO)
        if n_action_steps:
            self.policy.config.n_action_steps = n_action_steps
        self.policy.to(device).eval()
        self.pre, self.post = make_pre_post_processors(
            self.policy.config, pretrained_path=SMOLVLA_REPO,
            preprocessor_overrides={"device_processor": {"device": device}})
        self.replan = self.policy.config.n_action_steps

    def describe(self) -> dict:
        c = self.policy.config
        dtypes = sorted({str(p.dtype) for p in self.policy.parameters()})
        return {"policy": SMOLVLA_REPO, "chunk_size": c.chunk_size, "n_action_steps": c.n_action_steps,
                "num_denoise_steps": c.num_steps, "param_dtypes": dtypes,
                "params": sum(p.numel() for p in self.policy.parameters())}

    def batch(self, obs, language: str) -> dict:
        torch = self.torch

        def image(key):
            img = np.ascontiguousarray(obs[key][::-1, ::-1])  # 180°, LiberoProcessorStep
            return torch.from_numpy(img).permute(2, 0, 1)[None].float().div(255).to(self.device)

        return {"observation.images.image": image("agentview_image"),
                "observation.images.image2": image("robot0_eye_in_hand_image"),
                "observation.state": torch.from_numpy(state8(obs))[None].to(self.device), "task": [language]}

    def reset(self):
        self.policy.reset()

    def act(self, obs, language: str) -> np.ndarray:
        """One env action through the policy's own action queue (official path)."""
        with self.torch.inference_mode():
            a = self.post(self.policy.select_action(self.pre(self.batch(obs, language))))
        return a.to("cpu").numpy().reshape(-1)

    def candidates(self, obs, language: str, n: int) -> np.ndarray:
        """n action chunks for one decision: the VLM prefix (KV cache) once, n noises through the expert.

        Follows VLAFlowMatching.sample_actions (modeling_smolvla.py 800-869) with the cache repeated n
        times. Candidate 0's noise is drawn first, as a single call would draw it. Returns unnormalized
        chunks (n, chunk_size, 7).
        """
        torch = self.torch
        from lerobot.policies.smolvla.modeling_smolvla import make_att_2d_masks
        pol, model = self.policy, self.policy.model
        with torch.inference_mode():
            b = pol._prepare_batch(self.pre(self.batch(obs, language)))
            images, img_masks = pol.prepare_images(b)
            st = pol.prepare_state(b)
            lt, lm = b["observation.language.tokens"], b["observation.language.attention_mask"]
            embs, pad, att = model.embed_prefix(images, img_masks, lt, lm, state=st)
            _, kv = model.vlm_with_expert.forward(
                attention_mask=make_att_2d_masks(pad, att), position_ids=torch.cumsum(pad, dim=1) - 1,
                past_key_values=None, inputs_embeds=[embs, None], use_cache=model.config.use_cache,
                fill_kv_cache=True)
            kv = {i: {k: v.repeat_interleave(n, dim=0) for k, v in layer.items()} for i, layer in kv.items()}
            pad = pad.repeat_interleave(n, dim=0)
            x = model.sample_noise((n, model.config.chunk_size, model.config.max_action_dim), st.device)
            dt = -1.0 / model.config.num_steps
            for step in range(model.config.num_steps):
                t = torch.tensor(1.0 + step * dt, dtype=torch.float32, device=st.device).expand(n)
                x = x + dt * model.denoise_step(x_t=x, prefix_pad_masks=pad, past_key_values=kv, timestep=t)
            x = x[:, :, : pol.config.action_feature.shape[0]]
            out = self.post(x)
        return out.to("cpu").float().numpy()


class Pi05:
    """openpi pi05_libero, called in-process as scripts/serve_policy.py would serve it."""

    name = "pi05"
    replan = 5  # examples/libero/main.py Args.replan_steps

    def __init__(self):
        from openpi.policies import policy_config
        from openpi.shared import download
        from openpi.training import config as _config
        self.cfg = _config.get_config("pi05_libero")
        self.ckpt = download.maybe_download(PI05_CKPT)
        self.policy = policy_config.create_trained_policy(self.cfg, self.ckpt)
        self.plan: list = []

    def describe(self) -> dict:
        m = self.cfg.model
        return {"policy": "openpi pi05_libero", "checkpoint": str(self.ckpt), "action_horizon": m.action_horizon,
                "replan_steps": self.replan, "dtype": m.dtype}

    def element(self, obs, language: str) -> dict:
        from openpi_client import image_tools

        def image(key):
            img = np.ascontiguousarray(obs[key][::-1, ::-1])
            return image_tools.convert_to_uint8(image_tools.resize_with_pad(img, 224, 224))

        return {"observation/image": image("agentview_image"), "observation/wrist_image": image("robot0_eye_in_hand_image"),
                "observation/state": state8(obs).astype(np.float64), "prompt": str(language)}

    def reset(self):
        self.plan = []

    def act(self, obs, language: str) -> np.ndarray:
        if not self.plan:
            chunk = self.policy.infer(self.element(obs, language))["actions"]
            self.plan = list(chunk[: self.replan])
        return np.asarray(self.plan.pop(0), float)


def run_episode(policy, env, init_state, language: str) -> dict:
    """One closed-loop episode. Times env.step (simulation + rendering) and policy calls separately."""
    obs = start_episode(env, init_state)
    policy.reset()
    success, steps, sim_s, pol_s, calls = False, 0, 0.0, 0.0, 0
    for steps in range(1, MAX_STEPS + 1):
        t0 = time.perf_counter()
        queued = len(getattr(policy, "plan", [])) if policy.name == "pi05" else len(policy.policy._queues["action"])
        a = policy.act(obs, language)
        pol_s += time.perf_counter() - t0
        calls += queued == 0
        t0 = time.perf_counter()
        obs, _, done, _ = env.step(a.tolist())
        sim_s += time.perf_counter() - t0
        if done:
            success = True
            break
    return {"success": int(success), "steps": steps, "policy_calls": calls,
            "sim_step_ms": round(1e3 * sim_s / steps, 3), "policy_s": round(pol_s, 3)}
