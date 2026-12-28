"""Stage 1: the authors' evaluation loop with the controller on simulation time and images only where the policy reads them.

The SIMPLE source (cb29f05) stays untouched and read-only; this file changes it from outside, before the loop starts.
  sim_eval.py --clock sim|wall [--demo] [--images DIR] [--subframes N] --traj DIR -- <arguments of eval-decoupled-wbc>

--clock sim   1. The agents read MuJoCo time (mjData.time) instead of time.monotonic(). One control step is 4 physics
                 steps of 0.005 s = 0.02 s, the ratio of the authors' own replay agent (ReplayDecoupledAgent._tick).
              2. pi0.5 and ACT get the rule Psi0 already has: an image is needed only when the action queue is empty.
              3. No real-time pacing: the loop sleeps only because the controller used the wall clock.
--clock wall  nothing is changed (the released behaviour).
--subframes N render each image that follows a gap N times (the authors' constant _SPARSE_RENDER_RT_SUBFRAMES, 1 as released),
              so that the renderer's history settles on the new state. "gap": as many times as control steps were
              skipped, at least 32.
--same-demo D N,N,..   render check: every episode replays demo D, the k-th one with the k-th value of N.
--start FILE:KEY       robot start pose per episode from FILE[KEY][episode] (nearest_starts.py) instead of the scene's own.
--old-spawn   start with straight legs and waist and without placing the feet, as before SIMPLE commit 22c06f2 (2026-11-09).
--demo        the "policy" is the demonstration itself: the Psi0 agent asks a client that returns the next 24 recorded
              actions, so the replay goes through exactly the code that a policy goes through.
--noise-seed N        the policy's random numbers restart at every episode from seed N + scene (serve_seed.py, serve_pi05.py read it).
--scenes a,b,..       run these scenes instead of consecutive ones; episode k is the k-th of the list.
--configs FILE        scenes of make_new_scenes.py instead of those of the evaluation set (stage 3); scene k is the k-th of the file.
--settle-only         no policy: the episode ends when the policy would get its first image (check_new_scenes.py).
Every control step is recorded (time, full MuJoCo qpos, and the command of the policy: upper body, walking, height) to compare runs and to look at episodes later, and the first image
the policy gets (first_epNNN.npy) to check that the scene is complete.
"""
import argparse, hashlib, importlib, json, pathlib, sys, time
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("--clock", choices=("sim", "wall"), required=True)
ap.add_argument("--demo", action="store_true")
ap.add_argument("--images")
ap.add_argument("--traj", required=True)
ap.add_argument("--subframes")
ap.add_argument("--same-demo", nargs=2)
ap.add_argument("--start")
ap.add_argument("--old-spawn", action="store_true")
ap.add_argument("--noise-seed", type=int)
ap.add_argument("--scenes")
ap.add_argument("--configs")
ap.add_argument("--settle-only", action="store_true")
i = sys.argv.index("--")
A = ap.parse_args(sys.argv[1:i])
sys.argv = ["eval-decoupled-wbc", *sys.argv[i + 1:]]
TRAJ = pathlib.Path(A.traj); TRAJ.mkdir(parents=True, exist_ok=True)

import simple.cli.eval_decoupled_wbc as ev
import simple.agents.sonic_decoupled_wbc_agent as base
import simple.datasets.lerobot as lr
from simple.envs.sonic_loco_manip import SonicLocoManipEnv as Env

AGENTS = [importlib.import_module(f"simple.baselines.{m}_decoupled_wbc") for m in ("psi0", "pi05", "act")]
S = dict(env=None, ep=None, scene=None, cmd=None, rows=None, policy=False, cur=None, sub=None, skipped=0)


def sim_time():
    d = getattr(S["env"], "mjData", None)
    return 0.0 if d is None else float(d.time)


class SimClock:                       # stands in for the module `time` in the agents
    monotonic = staticmethod(sim_time)

    def __getattr__(self, n):
        return getattr(time, n)


class NoSleep:                        # stands in for the module `time` in the loop: wall time is only reported there
    sleep = staticmethod(lambda s: None)

    def __getattr__(self, n):
        return getattr(time, n)


if A.clock == "sim":
    for m in (base, *AGENTS):
        m.time = SimClock()
    ev.time = NoSleep()
    ev._pace = lambda *a: None
    rule = AGENTS[0].Psi0DecoupledWbcAgent.needs_render_next
    AGENTS[1].Pi05DecoupledWbcAgent.needs_render_next = rule
    AGENTS[2].ActDecoupledWbcAgent.needs_render_next = rule


# ---- the demonstration as a policy
class DemoClient:
    def __init__(self, *a):
        pass

    def query_action(self, observations, *a, **k):
        c = S["cur"]; n = c["asked"]
        if A.images:
            d = pathlib.Path(A.images); d.mkdir(parents=True, exist_ok=True)
            np.save(d / f"ep{S['ep']:03d}_{n:05d}.npy", np.asarray(observations["rgb_head_stereo_left"], dtype=np.uint8))
        if A.settle_only:             # the agent asks before the recorded method runs
            np.save(TRAJ / f"first_ep{S['ep']:03d}.npy", np.asarray(observations["rgb_head_stereo_left"], dtype=np.uint8))
        if n >= len(S["rows"]):
            raise StopIteration
        c["asked"] = n + 24
        return (S["rows"][n:n + 24],)


if A.noise_seed is not None:          # sent with the first query of an episode; the server seeds its generator with it
    q0, ws = AGENTS[0].HttpActionClient.query_action, AGENTS[1]._websocket_client_policy.WebsocketClientPolicy
    i0 = ws.infer

    def query_action(self, *a, history=None, **k):
        if history and "reset" in history:
            history = {**history, "noise_seed": A.noise_seed + S["scene"]}
        return q0(self, *a, history=history, **k)

    def infer(self, obs):
        return i0(self, {**obs, "noise_seed": A.noise_seed + S["scene"]} if obs.get("reset") else obs)

    AGENTS[0].HttpActionClient.query_action, ws.infer = query_action, infer
    import simple.baselines.client as cl
    post0 = cl.requests.post

    def post(url, **k):               # Psi0: keep the first request of an episode exactly as sent, with the answer (same_request.py)
        r = post0(url, **k)
        if "reset" in k["json"]["history"]:
            (TRAJ / f"request_ep{S['ep']:03d}.json").write_text(json.dumps(dict(request=k["json"], answer=r.json())))
        return r

    cl.requests = argparse.Namespace(post=post)

get0 = lr.get_episode_lerobot
CONF = json.loads(pathlib.Path(A.configs).read_text()) if A.configs else None
if CONF:                              # the loop only runs as many episodes as the evaluation set has
    init_ds = lr.LeRobotParquetDataset.__init__

    def init_dataset(self, *a, **k):
        init_ds(self, *a, **k)
        self.num_episodes = len(CONF)

    lr.LeRobotParquetDataset.__init__ = init_dataset
SCENES = [int(x) for x in A.scenes.split(",")] if A.scenes else None
START = None
if A.start:
    f, key = A.start.rsplit(":", 1)
    START = json.loads(pathlib.Path(f).read_text())[key]
if A.old_spawn:
    import simple.robots.g1_sonic as g1
    for c in (g1.G1Sonic.controller_cfg.left_leg_cfg, g1.G1Sonic.controller_cfg.right_leg_cfg, g1.G1Sonic.controller_cfg.waist_cfg):
        c.init_qpos = [0.0] * len(c.init_qpos)
    g1.G1Sonic._place_feet_on_ground = lambda self: None


def subframes(n):                     # simple.engines.isaacsim can only be imported after Isaac has started
    S["sub"] = n
    sys.modules["simple.engines.isaacsim"]._SPARSE_RENDER_RT_SUBFRAMES = 32 if n == "gap" else int(n)
    print("render subframes after a gap:", n, flush=True)


def get_episode(ds, idx, *a, **k):
    flush()
    S["ep"] = int(idx); S["scene"] = idx = SCENES[idx] if SCENES else int(idx)
    if A.subframes:
        subframes(A.subframes)
    if A.same_demo:
        v = A.same_demo[1].split(",")
        subframes(v[idx % len(v)]); idx = int(A.same_demo[0])
    conf, ep = get0(ds, 0 if CONF else idx, *a, **k)
    if CONF:
        conf = json.loads(json.dumps(CONF[idx]["config"]))
    if A.old_spawn:                   # the April demos carry the task's former name; the scene is the same
        conf["uid"] = conf["uid"].replace("_sonic", "_teleop")
    if START:
        p = START[str(int(idx))]
        conf["dr_state_dict"]["spatial"]["g1_sonic"].update(position=list(p["position"]), quaternion=list(p["quaternion"]))
    if A.demo:
        S["rows"] = np.stack([np.asarray(r["action"], dtype=np.float32) for r in ep])
        assert S["rows"].shape[1] == 36, S["rows"].shape
    if A.settle_only:
        S["rows"] = np.zeros((0, 36), np.float32)
    return conf, ep


lr.get_episode_lerobot = get_episode
if A.demo or A.settle_only:
    AGENTS[0].HttpActionClient = DemoClient

# ---- recording
init0, reset0, step0, act0 = Env.__init__, Env.reset, Env.step, base.SonicDecoupledWbcAgent.get_action


def init(self, *a, **k):
    S["env"] = self
    init0(self, *a, **k)


def reset(self, *a, **k):
    out = reset0(self, *a, **k)
    S["policy"] = False; S["skipped"] = 0; S["cmd"] = None
    S["cur"] = dict(asked=0, cmd=[], t=[], wall=[], q=[], policy=[], rendered=[], done=[], hz=(self.mujoco.physics_dt, self.control_decimal))
    return out


def step(self, action):
    t0 = float(self.mjData.time)
    if S["sub"] == "gap":
        sys.modules["simple.engines.isaacsim"]._SPARSE_RENDER_RT_SUBFRAMES = max(32, S["skipped"] + 1)
    out = step0(self, action)
    S["skipped"] = 0 if self.render_isaac else S["skipped"] + 1
    c = S["cur"]
    c["t"].append((t0, float(self.mjData.time))); c["wall"].append(time.perf_counter()); c["q"].append(self.mjData.qpos.copy())
    c["cmd"].append(np.full(36, np.nan, np.float32) if S["cmd"] is None else S["cmd"]); c["policy"].append(S["policy"]); c["rendered"].append(bool(self.render_isaac)); c["done"].append(bool(out[2]))
    return out


def get_action(self, *a, **k):        # the base method is called once per policy step
    if not S["policy"]:
        np.save(TRAJ / f"first_ep{S['ep']:03d}.npy", np.asarray(a[0]["head_stereo_left"], dtype=np.uint8))
    S["policy"] = True
    out = act0(self, *a, **k)
    if out.type == "vla_cmd":
        u = out["target_upper_body_pose"]; S["names"] = list(u)
        S["cmd"] = np.concatenate([[u[j] for j in u], np.ravel(out["navigate_cmd"]), np.ravel(out["base_height_command"])]).astype(np.float32)
    return out


def flush():
    c, S["cur"] = S["cur"], None
    if c is None or not c["t"]:
        return
    t, p, done = np.array(c["t"]), np.array(c["policy"]), np.array(c["done"])
    q, wall = np.stack(c["q"]), np.array(c["wall"])
    if A.settle_only:
        np.savez_compressed(TRAJ / f"ep{S['ep']:03d}.npz", t=t, qpos=q, policy=p, scene=S["scene"], joints=json.dumps({S["env"].mjModel.joint(j).name: int(S["env"].mjModel.jnt_qposadr[j]) for j in range(S["env"].mjModel.njnt)}))
        with open(TRAJ / "episodes.jsonl", "a") as f:
            f.write(json.dumps(dict(episode=S["ep"], scene=S["scene"], settle_steps=len(p), qpos_sha256=hashlib.sha256(q.tobytes()).hexdigest()[:16])) + "\n")
        return
    first = np.flatnonzero(done & p)
    n = int(first[0]) + 1 - int((~p).sum()) if len(first) else int(p.sum())
    pw = wall[p][:n]
    joints = {self_n: int(a) for self_n, a in ((S["env"].mjModel.joint(j).name, S["env"].mjModel.jnt_qposadr[j]) for j in range(S["env"].mjModel.njnt))}
    np.savez_compressed(TRAJ / f"ep{S['ep']:03d}.npz", t=t, wall=wall, qpos=q, policy=p, rendered=np.array(c["rendered"]), done=done, joints=json.dumps(joints), scene=S["scene"],
                        cmd=np.stack(c["cmd"]), cmd_names=json.dumps([*S.get("names", []), "vx", "vy", "vyaw", "target_yaw", "base_height"]))
    k = int((~p).sum()) + n
    row = dict(episode=S["ep"], scene=S["scene"], noise_seed=None if A.noise_seed is None else A.noise_seed + S["scene"], success=bool(len(first)), steps=n, settle_steps=int((~p).sum()), physics_dt=c["hz"][0], physics_steps_per_control=c["hz"][1],
               control_dt_min=float((t[:, 1] - t[:, 0]).min()), control_dt_max=float((t[:, 1] - t[:, 0]).max()),
               gap_max=float(np.abs(t[1:, 0] - t[:-1, 1]).max()), rendered_steps=int(np.array(c["rendered"])[p][:n].sum()),
               steps_per_s=round((n - 1) / max(pw[-1] - pw[0], 1e-9), 2), qpos_sha256=hashlib.sha256(q[:k].tobytes()).hexdigest()[:16])
    w = q[int(np.argmax(p))][:7]; s = q[0][:7]
    yaw = lambda v: float(np.degrees(np.arctan2(2 * (v[3] * v[6] + v[4] * v[5]), 1 - 2 * (v[5] ** 2 + v[6] ** 2))))
    row["robot_xy_yaw_at_policy_start"] = [round(float(w[0]), 4), round(float(w[1]), 4), round(yaw(w), 3)]
    row["robot_xy_yaw_after_first_step"] = [round(float(s[0]), 4), round(float(s[1]), 4), round(yaw(s), 3)]
    if A.demo:
        row["demo_rows"] = len(S["rows"])
    with open(TRAJ / "episodes.jsonl", "a") as f:
        f.write(json.dumps(row) + "\n")


Env.__init__, Env.reset, Env.step = init, reset, step
base.SonicDecoupledWbcAgent.get_action = get_action
close0 = Env.close


def close(self):
    flush()
    return close0(self)


Env.close = close
ev.typer_main()
