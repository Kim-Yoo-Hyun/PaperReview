"""Fetch EgoDex test pose files (HDF5 only, no video) by HTTP range. usage: fetch.py <index.json> <out_dir> main|check"""
import json, random, struct, sys, urllib.request, zlib
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

URL = "https://ml-site.cdn-apple.com/datasets/egodex/test.zip"
index, out, mode = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
by_task = defaultdict(list)
for name, method, csize, usize, off in json.load(open(index)):
    if name.endswith(".hdf5") and "__MACOSX" not in name:
        by_task[name.split("/")[-2]].append((name, csize, off))

rng = random.Random(0)
eligible = sorted(t for t in by_task if len(by_task[t]) >= 10)
main = rng.sample(eligible, 50)
pick = main if mode == "main" else [t for t in eligible if t not in main][:3]
plan = []
for t in pick:
    eps = sorted(by_task[t]); random.Random(f"0/{t}").shuffle(eps)
    plan += [(t, k, *e) for k, e in enumerate(eps[:10])]
out.mkdir(parents=True, exist_ok=True)

def get(job):
    t, k, name, csize, off = job
    dst = out / f"{t}__{k}__{Path(name).stem}.hdf5"
    if dst.exists(): return 0
    req = urllib.request.Request(URL, headers={"Range": f"bytes={off}-{off + csize + 2000}"})
    b = urllib.request.urlopen(req, timeout=120).read()
    assert b[:4] == b"PK\x03\x04", name
    nl, xl = struct.unpack("<HH", b[26:30])
    raw = zlib.decompress(b[30 + nl + xl:30 + nl + xl + csize], -15)
    tmp = dst.with_suffix(".part"); tmp.write_bytes(raw); tmp.rename(dst)
    return len(raw)

with ThreadPoolExecutor(6) as ex:
    n = list(ex.map(get, plan))
json.dump(dict(eligible=len(eligible), tasks=pick, files=[j[2] for j in plan]), open(out / f"plan_{mode}.json", "w"), indent=1)
print(mode, "eligible tasks", len(eligible), "picked", len(pick), "files", len(plan), "MB", round(sum(n) / 1e6))
