"""Can the first image of a scene be made identical between newly started simulators? Method check only, not used by any result (stage 3 of t06).

render_same.py run '<settings as JSON>' <wait|no-wait> -- <arguments of sim_eval.py>     in simple:20261027; the authors' code and sim_eval.py stay as they are
render_same.py compare <traj dir> <run> ...                                              in psi:sm120; runs named <date>-same-<variant>-<k>
Settings are set before every episode and read back when the image is drawn. "wait": before that image, let Isaac Sim finish loading textures.
/rtx/rtpt/cached/enabled and /rtx/rtpt/lightcache/cached/enabled = false is what NVIDIA Isaac Lab 3.0.0 does for reproducible rendering
(isaaclab_physx/renderers/isaac_rtx_renderer_utils.py, apply_isaac_rtx_determinism_settings): the real-time path tracer without its colour and light caches.
"""
import json, sys

if sys.argv[1] == "run":
    import runpy
    SET, WAIT = json.loads(sys.argv[2]), sys.argv[3] == "wait"
    sys.argv = ["/smoke/sim_eval.py", *sys.argv[sys.argv.index("--") + 1:]]
    import simple.datasets.lerobot as lr
    from simple.envs.sonic_loco_manip import SonicLocoManipEnv as Env
    get0, refresh0 = lr.get_episode_lerobot, Env.refresh_obs

    def settings():
        import carb
        return carb.settings.get_settings()

    def get_episode(*a, **k):
        s = settings(); print("render_same before", {p: s.get(p) for p in SET}, flush=True)
        for p, v in SET.items(): s.set(p, v)
        return get0(*a, **k)

    def refresh_obs(self):
        s = settings(); n = 0
        if WAIT:
            import omni.kit.app, omni.usd
            while omni.usd.get_context().get_stage_streaming_status() and n < 2000:
                omni.kit.app.get_app().update(); n += 1
        for p, v in SET.items(): s.set(p, v)                         # again: loading a scene puts /rtx/post/aa/op back to 3
        print("render_same drawn with", {p: s.get(p) for p in [*SET, "/rtx/rendermode", "/rtx/post/aa/op", "/rtx/rtpt/cached/enabled", "/rtx/rtpt/lightcache/cached/enabled"]}, "updates waited", n, flush=True)
        out = refresh0(self); print("render_same after", {p: s.get(p) for p in SET}, flush=True)
        return out

    lr.get_episode_lerobot, Env.refresh_obs = get_episode, refresh_obs
    runpy.run_path("/smoke/sim_eval.py", run_name="__main__")
else:
    import collections, itertools, pathlib, re
    import numpy as np
    R, G = pathlib.Path(sys.argv[2]), collections.defaultdict(list)
    for r in sys.argv[3:]:
        for f in sorted((R / r).glob("ep*.npz")):
            a = np.load(f.with_name(f.name.replace("ep", "first_ep").replace(".npz", ".npy")))
            G[re.sub(r".*-same-(.*)-\d+$", r"\1", r), int(np.load(f)["scene"])].append((r.rsplit("-", 1)[1] + "/" + str(int(f.stem[2:])), a.astype(np.int16)))
    out = {}
    for (v, s), L in sorted(G.items()):
        d = [np.abs(a - b) for (_, a), (_, b) in itertools.combinations(L, 2)]
        base = G.get(("base", s)); far = None if v == "base" or not base else float(np.mean([np.abs(a - b).mean() for _, a in L for _, b in base]))
        out[f"{v}/{s}"] = dict(images=[n for n, _ in L], identical=bool(d) and all(x.max() == 0 for x in d), mean=round(max((float(x.mean()) for x in d), default=0), 3), largest=int(max((x.max() for x in d), default=0)), pixels=round(max((float((x.max(-1) > 0).mean()) for x in d), default=0), 3), from_base=None if far is None else round(far, 2))
        print(v, "scene", s, out[f"{v}/{s}"])
    for s in sorted({s for _, s in G}):                              # over all variants with the caches off: which single images are bit-identical
        L = [(v + "-" + n, a) for (v, t), I in sorted(G.items()) if t == s and v != "base" for n, a in I]; P = [(p, q, float(np.abs(a - b).mean())) for (p, a), (q, b) in itertools.combinations(L, 2)]
        print("caches off, scene", s, "pairs", len(P), "identical", sum(m == 0 for *_, m in P), "largest mean", round(max((m for *_, m in P), default=0), 2), [(p, q) for p, q, m in P if m == 0])
    V = sorted({v for v, _ in G}); print("IDENTICAL:", {v: all(o["identical"] for k, o in out.items() if k.startswith(v + "/")) for v in V})
