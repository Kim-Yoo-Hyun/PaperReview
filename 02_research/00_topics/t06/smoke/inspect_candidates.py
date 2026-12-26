"""No GPU, no Docker, standard library only: are the L2 scenes of the stage 2 candidate tasks inside the range of the demos,
and does the robot start from different places?

inspect_candidates.py <out.json>    reads meta/episodes.jsonl out of the official zips with HTTP range requests
Demos: USC-PSI-Lab/psi-data simple/<task>.zip, current file and the file of the time the Psi0 weight was trained.
Scenes: USC-PSI-Lab/SIMPLE-eval <task>/<level>/meta/episodes.jsonl
"""
import io, json, math, sys, urllib.request, zipfile

HF = "https://huggingface.co"
TASKS = {"G1WholebodyLocomotionPickBetweenTablesTeleop-v0": "2026-04-09", "G1WholebodyOpenFaucetTeleop-v0": "2026-05-09",
         "G1WholebodyPickAndPlaceAndHugContainerTeleop-v0": "2026-04-29", "G1WholebodyOpenTrashCanTeleop-v0": "2026-05-30"}


def get(url, rng=None):
    h = {"User-Agent": "python-urllib"}
    if rng:
        h["Range"] = f"bytes={rng[0]}-{rng[1]}"
    return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=120)


class Remote(io.RawIOBase):
    def __init__(self, url):
        r = get(url, (0, 0)); self.url, self.n, self.p = r.geturl(), int(r.headers["Content-Range"].split("/")[1]), 0
    def seekable(self): return True
    def readable(self): return True
    def tell(self): return self.p
    def seek(self, o, w=0):
        self.p = o if w == 0 else self.p + o if w == 1 else self.n + o; return self.p
    def readinto(self, b):
        if self.p >= self.n: return 0
        d = get(self.url, (self.p, min(self.n, self.p + len(b)) - 1)).read(); b[:len(d)] = d; self.p += len(d); return len(d)


def commits():
    out, page = [], 0
    while True:
        c = json.loads(get(f"{HF}/api/datasets/USC-PSI-Lab/psi-data/commits/main?limit=100&p={page}").read())
        out += c; page += 1
        if len(c) < 100: return out


def oid(rev, t):
    tree = json.loads(get(f"{HF}/api/datasets/USC-PSI-Lab/psi-data/tree/{rev}/simple").read())
    return next((x.get("lfs", {}).get("oid", x["oid"]) for x in tree if x["path"] == f"simple/{t}.zip"), None)


def spatial(e):
    c = e["environment_config"]; c = json.loads(c) if isinstance(c, str) else c
    out = {}
    for k, v in (c["dr_state_dict"].get("spatial") or {}).items():
        if isinstance(v, dict) and v.get("position") is not None:
            q = v.get("quaternion") or [1, 0, 0, 0]
            out[k] = [*v["position"][:3], math.degrees(math.atan2(2 * (q[0] * q[3] + q[1] * q[2]), 1 - 2 * (q[2] ** 2 + q[3] ** 2)))]
    return out, c


def demos(rev, t):
    z = zipfile.ZipFile(io.BufferedReader(Remote(f"{HF}/datasets/USC-PSI-Lab/psi-data/resolve/{rev}/simple/{t}.zip"), 1 << 20))
    n = next(x for x in z.namelist() if x.endswith("meta/episodes.jsonl"))
    return [json.loads(l) for l in z.read(n).decode().splitlines() if l.strip()]


def span(rows, i): return [round(min(r[i] for r in rows), 4), round(max(r[i] for r in rows), 4)]


CM = commits(); out = {"head": CM[0]["id"], "tasks": {}}
for t, day in TASKS.items():
    r = out["tasks"][t] = {"demos": {}, "eval": {}}
    old = next(c["id"] for c in CM if c["date"][:10] < day)
    revs = {"now": CM[0]["id"]}
    a, b = oid(revs["now"], t), oid(old, t)
    r["same_file_at_training_time"] = a == b
    if b and a != b: revs["training time"] = old
    D = {}
    for name, rev in revs.items():
        eps = demos(rev, t); sp = [spatial(e)[0] for e in eps]; D[name] = sp
        keys = sorted({k for s in sp for k in s})
        r["demos"][name] = dict(commit=rev, episodes=len(eps), range={k: {ax: span([s[k] for s in sp if k in s], i) for i, ax in enumerate(("x", "y", "z", "yaw_deg"))} | {"n": sum(k in s for s in sp)} for k in keys})
    r["conf_keys"] = sorted(spatial(eps[0])[1]["dr_state_dict"])
    for lvl in ("dr-level-0", "dr-level-1", "dr-level-2", "dr-level-hard"):
        try:
            txt = get(f"{HF}/datasets/USC-PSI-Lab/SIMPLE-eval/resolve/main/{t}/{lvl}/meta/episodes.jsonl").read().decode()
        except Exception as e:
            r["eval"][lvl] = str(e); continue
        sp = [spatial(json.loads(l))[0] for l in txt.splitlines() if l.strip()]
        q = {}
        for k in sorted({k for s in sp for k in s}):
            rows = [s[k] for s in sp if k in s]; q[k] = {"n": len(rows), **{ax: span(rows, i) for i, ax in enumerate(("x", "y", "z", "yaw_deg"))}}
            for name, ds in D.items():
                d = [s[k] for s in ds if k in s]
                if not d: continue
                (x0, x1), (y0, y1) = span(d, 0), span(d, 1); e = 5e-4
                near = [min(math.hypot(p[0] - v[0], p[1] - v[1]) for v in d) for p in rows]
                off = [max(x0 - p[0], p[0] - x1, y0 - p[1], p[1] - y1, 0) for p in rows]
                q[k][f"vs {name}"] = dict(inside_xy=sum(o <= e for o in off), max_outside_cm=round(100 * max(off), 2), same_xy=sum(n <= 1e-4 for n in near), nearest_cm=[round(100 * min(near), 2), round(100 * max(near), 2)])
        r["eval"][lvl] = {"episodes": len(sp), "objects": q}
json.dump(out, open(sys.argv[1], "w"), indent=1)
for t, r in out["tasks"].items():
    print("\n##", t, "| same demo file at training time:", r["same_file_at_training_time"])
    for n, d in r["demos"].items():
        print("  demos", n, d["episodes"])
        for k, v in d["range"].items(): print("     ", k, v)
    for l, d in r["eval"].items():
        print("  ", l, d if isinstance(d, str) else d["episodes"])
        if isinstance(d, dict):
            for k, v in d["objects"].items():
                if v["n"]: print("     ", k, {a: b for a, b in v.items()})
