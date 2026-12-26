"""Which normalisation values do the official pi0.5 weights fit? (t06-openpi:0.1 image, GPU, a few minutes)

pi05_stats_check.py <official_dir> <out.json> <uid:gid>
The weights were trained to predict the demo actions in normalised units, so with the right values the predictions on
those demos are closest to the recorded actions. Same frames and same sampling noise for every candidate:
  april      stats.json of the 2026-04-08 demos (used in stage 0; third-party values are identical)
  april_run  the same demos with openpi's compute_norm_stats arithmetic (running histogram over 30-step action chunks)
  current    stats.json of the 2026-11-12 demos
Rule, set before the run: the release with the smaller error is the training release. april_run replaces april only if
its error is more than 5% smaller. Error = |prediction - action| / standard deviation of the action in the April demos.
"""
import glob, json, os, shutil, sys
import numpy as np, pandas as pd

O, OUT, OWNER = sys.argv[1:4]; T = "G1WholebodyLocomotionPickBetweenTablesTeleop-v0"
shutil.copytree("/cache/.cache/openpi", "/tmp/openpi", dirs_exist_ok=True)   # tokenizer; openpi wants to own its cache folder
os.environ["OPENPI_DATA_HOME"] = "/tmp/openpi"
import av, torch
import torch._inductor.config as ic
ic.max_autotune = False; ic.max_autotune_gemm_backends = "ATEN,CUTLASS,CPP"      # as in the authors' serve_policy.py
from openpi.policies import policy_config as pc
from openpi.shared import normalize as nz
from openpi.training import config as cfg

D = {k: f"{O}/demos/{v}/{T}" for k, v in (("april", "2026-04-08"), ("current", "2026-11-12"))}


def stats(root):
    j = json.load(open(f"{root}/meta/stats.json"))
    return {a: nz.NormStats(**{k: np.array(j[b][k], dtype=np.float64) for k in ("mean", "std", "q01", "q99")}) for a, b in (("state", "states"), ("actions", "action"))}


eps = [pd.read_parquet(p, columns=["states", "action"]) for p in sorted(glob.glob(f"{D['april']}/data/chunk-000/*.parquet"))]
eps = [(np.stack(e["states"].to_numpy()).astype(np.float32), np.stack(e["action"].to_numpy()).astype(np.float32)) for e in eps]
rs, ra = nz.RunningStats(), nz.RunningStats()
for s, a in eps:
    idx = np.minimum(np.arange(len(a))[:, None] + np.arange(30), len(a) - 1)
    rs.update(s.astype(np.float64)); ra.update(a[idx].astype(np.float64))
cand = {"april": stats(D["april"]), "april_run": {"state": rs.get_statistics(), "actions": ra.get_statistics()}, "current": stats(D["current"])}
sd = np.concatenate([a for _, a in eps]).std(0); use = np.flatnonzero(sd > 1e-3)
tasks = [json.loads(l) for l in open(f"{D['april']}/meta/tasks.jsonl")]; prompt = tasks[0]["task"]; print("prompt:", repr(prompt), len(tasks))
samples = []
for ep in range(0, 99, 9):
    v = glob.glob(f"{D['april']}/videos/**/episode_{ep:06d}.mp4", recursive=True)[0]
    s, a = eps[ep]
    for i, f in enumerate(av.open(v).decode(video=0)):
        if i % 60 == 0 and i < len(a) - 30:
            samples.append((ep, i, f.to_ndarray(format="rgb24"), s[i], a[i:i + 30]))
print("samples", len(samples), "dims", len(use))
rng = np.random.default_rng(0); noise = [rng.standard_normal((30, 36)).astype(np.float32) for _ in samples]
res = {}
for name, st in cand.items():
    p = pc.create_trained_policy(cfg.get_config(T), f"{O}/weights/openpi-05/{T}/40000", norm_stats=st)
    e = []
    for (ep, i, img, s, a), n in zip(samples, noise):
        y = np.asarray(p.infer({"observation/image": img, "states": s[:28].copy(), "prompt": prompt}, noise=n)["actions"])[:30, :36]
        e.append((np.abs(y - a)[:, use] / sd[use]).mean(0))
    e = np.array(e); per_ep = [float(e[[k for k, x in enumerate(samples) if x[0] == ep]].mean()) for ep in range(0, 99, 9)]
    res[name] = dict(error=float(e.mean()), per_demo=per_ep, per_dim={int(d): float(v) for d, v in zip(use, e.mean(0))}); print(name, round(res[name]["error"], 4), np.round(per_ep, 3), flush=True)
    del p; torch.cuda.empty_cache()
json.dump(dict(samples=len(samples), prompt=prompt, result=res), open(OUT, "w"), indent=1); os.chown(OUT, *map(int, OWNER.split(":")))
