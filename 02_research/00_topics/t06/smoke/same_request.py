"""Same request, same noise: is the answer of Psi0 the same? Used by same_request.sh (../README.md, stage 2, added check 3).

same_request.py ask  <request a> <request b> <out.npz> <what> ...   in the server container; what = A, B, Ab (image of a, state of b), Ba
same_request.py show <request a> <request b> <dir with server1..6.npz>
A command is one row of 36 numbers: 28 hand and arm joints, 3 waist (rad), height (m), walking x, y, yaw, target yaw.
"""
import base64, copy, hashlib, json, sys
import numpy as np

arr = lambda d: np.frombuffer(base64.b64decode(d["__numpy__"]), np.dtype(d["dtype"])).reshape(d["shape"])
a, b = (json.load(open(f)) for f in sys.argv[2:4])
ra, rb = a["request"], b["request"]
if sys.argv[1] == "ask":
    import requests
    mix = lambda i, s: {**copy.deepcopy(i), "state": copy.deepcopy(s["state"])}
    W, out = dict(A=ra, B=rb, Ab=mix(ra, rb), Ba=mix(rb, ra)), {}
    for n, w in enumerate(sys.argv[5:]):
        out[f"{n}_{w}"] = arr(requests.post("http://127.0.0.1:22085/act", json=W[w]).json()["action"])
    import pathlib; pathlib.Path(sys.argv[4]).parent.mkdir(exist_ok=True); np.savez(sys.argv[4], **out); print("saved", sys.argv[4], list(out)); sys.exit()

sha = lambda x: hashlib.sha256(x.tobytes()).hexdigest()[:12]
def diff(x, y): d = np.abs(x.astype(np.float64) - y); return f"identical {bool(d.max() == 0)}, first command max {d[0].max():.2g}, all 24 max {d.max():.2g}"
for k in ra: print(f"request field {k}: same {ra[k] == rb[k]}", "" if k in ("image", "state") else (ra[k], rb[k]) if ra[k] != rb[k] else ra[k])
ia, ib = (arr(r["image"]["rgb_head_stereo_left"]) for r in (ra, rb)); d = np.abs(ia.astype(int) - ib)
print(f"image {ia.shape} {ia.dtype}: identical {bool(d.max() == 0)}, pixels that differ {100 * (d.max(-1) > 0).mean():.1f}%, mean abs {d.mean():.3f}, max {d.max()}")
sa, sb = (arr(r["state"]["states"]) for r in (ra, rb)); print(f"state {sa.shape} {sa.dtype}: identical {np.array_equal(sa, sb)}, max {np.abs(sa - sb).max():.2g}")
xa, xb = arr(a["answer"]["action"]), arr(b["answer"]["action"]); print("answers", xa.shape, xa.dtype, "in the two runs, a against b:", diff(xa, xb))
Z = [np.load(f"{sys.argv[4]}/server{k}.npz") for k in range(1, 7)]; ref = Z[0]["0_A"]
print("\nrequest a to newly started servers, against server 1:")
for k, z in enumerate(Z, 1): print(f"  server {k}: first call {sha(z['0_A'])} {diff(z['0_A'], ref)}; second call the same as the first {np.array_equal(z['0_A'], z['1_A'])}")
print("answer inside run a against server 1:", diff(xa, ref))
z = Z[5]; print("one running server (6), five calls:", [sha(z[f"{n}_A"]) for n in range(5)])
print("server 6, against request a:\n  request b           ", diff(z["5_B"], z["0_A"]), "\n  image a, state b    ", diff(z["6_Ab"], z["0_A"]), "\n  image b, state a    ", diff(z["7_Ba"], z["0_A"]),
      "\n  answer inside run b against server 6, request b:", diff(xb, z["5_B"]))
