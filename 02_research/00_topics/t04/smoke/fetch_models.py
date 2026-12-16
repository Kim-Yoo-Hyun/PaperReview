#!/usr/bin/env python3
"""Put the t04 stage-0 weights into two Docker volumes at pinned versions, for offline runs.

- HF_HOME (volume t04-hf): lerobot/smolvla_libero and the VLM it names, at pinned commits. `refs/main`
  is written by hand so that `from_pretrained(name)` with HF_HUB_OFFLINE=1 resolves to the pinned
  commit (SmolVLA loads `vlm_model_name` without a revision). Same pattern as t05 fetch_model.py.
- OPENPI_DATA_HOME (volume t04-openpi): gs://openpi-assets/checkpoints/pi05_libero and
  gs://big_vision/paligemma_tokenizer.model, laid out as openpi's maybe_download() expects
  (<OPENPI_DATA_HOME>/<bucket>/<path>, openpi 215abfb2 src/openpi/shared/download.py:60). Public
  objects are fetched over HTTPS. Objects with an MD5 are checked here. Composite objects (the six
  large pi05_libero shards) have only a CRC32C, and this image has no CRC32C library: they are checked
  by size here and listed in /out/gcs_manifest.json for verify_gcs.py, run in the openpi image.

Runs in a container with network (fetch.sh). Prints one JSON line per item; exit 1 on any mismatch.
"""
import base64
import hashlib
import json
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path

HF = [  # (repo, revision, ignore patterns)
    ("lerobot/smolvla_libero", "1611e7bf8e0769ca05e39c7604fdee32a96dd82d", []),  # main 2026-11-30, BS-002 §7
    ("HuggingFaceTB/SmolVLM2-500M-Video-Instruct", "4cde9d208e19519c36917aa170fffc7e381aa0ad", ["onnx/*"]),  # as t05
]
GCS = [("openpi-assets", "checkpoints/pi05_libero/"), ("big_vision", "paligemma_tokenizer.model")]
UA = {"User-Agent": "research-client"}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 22), b""):
            h.update(block)
    return h.hexdigest()


def fetch_hf() -> bool:
    from huggingface_hub import snapshot_download

    ok = True
    for repo, rev, ignore in HF:
        path = Path(snapshot_download(repo, revision=rev, ignore_patterns=ignore or None, max_workers=2))
        refs = Path(os.environ["HF_HOME"]) / "hub" / f"models--{repo.replace('/', '--')}" / "refs"
        refs.mkdir(parents=True, exist_ok=True)
        (refs / "main").write_text(rev)
        weights = path / "model.safetensors"
        digest = sha256(weights)
        match = digest == weights.resolve().name  # LFS blobs are stored under their sha256
        ok &= match
        print(json.dumps({"hf": repo, "revision": rev, "files": sorted(p.name for p in path.iterdir()),
                          "model_sha256": digest, "matches_blob_name": match}), flush=True)
    return ok


def gcs_objects(bucket: str, prefix: str) -> list[dict]:
    """Objects under a prefix ending in '/', or the one object named. big_vision does not allow listing
    without credentials (HTTP 401, 2026-12-16), but a GET of a single object's metadata works."""
    if not prefix.endswith("/"):
        url = f"https://storage.googleapis.com/storage/v1/b/{bucket}/o/{urllib.parse.quote(prefix, safe='')}"
        with urllib.request.urlopen(urllib.request.Request(url + "?fields=name,size,md5Hash,crc32c", headers=UA)) as r:
            return [json.load(r)]
    q = urllib.parse.urlencode({"prefix": prefix, "fields": "items(name,size,md5Hash,crc32c),nextPageToken"})
    out, token = [], None
    while True:
        url = f"https://storage.googleapis.com/storage/v1/b/{bucket}/o?{q}" + (f"&pageToken={token}" if token else "")
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA)) as r:
            page = json.load(r)
        out += page.get("items", [])
        token = page.get("nextPageToken")
        if not token:
            return out


def fetch_gcs() -> bool:
    root = Path(os.environ["OPENPI_DATA_HOME"])
    ok, manifest = True, []
    for bucket, prefix in GCS:
        objs = gcs_objects(bucket, prefix)
        total = 0
        for o in objs:
            dest = root / bucket / o["name"]
            dest.parent.mkdir(parents=True, exist_ok=True)
            if not (dest.exists() and dest.stat().st_size == int(o["size"])):
                url = f"https://storage.googleapis.com/{bucket}/{urllib.parse.quote(o['name'])}"
                tmp = dest.with_suffix(dest.suffix + ".partial")
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA)) as r, open(tmp, "wb") as f:
                    for block in iter(lambda: r.read(1 << 22), b""):
                        f.write(block)
                tmp.rename(dest)
            entry = {"path": f"{bucket}/{o['name']}", "size": int(o["size"]),
                     "size_ok": dest.stat().st_size == int(o["size"])}
            if "md5Hash" in o:
                h = hashlib.md5()
                with open(dest, "rb") as f:
                    for block in iter(lambda: f.read(1 << 22), b""):
                        h.update(block)
                entry["md5_ok"] = h.hexdigest() == base64.b64decode(o["md5Hash"]).hex()
                match = entry["size_ok"] and entry["md5_ok"]
            else:
                entry["crc32c_b64"] = o["crc32c"]  # checked later by verify_gcs.py
                match = entry["size_ok"]
            manifest.append(entry)
            ok &= match
            total += int(o["size"])
            if not match:
                print(json.dumps({"gcs_mismatch": entry}), flush=True)
        print(json.dumps({"gcs": f"gs://{bucket}/{prefix}", "objects": len(objs), "bytes": total,
                          "md5_checked": sum("md5_ok" in e for e in manifest if e["path"].startswith(bucket)),
                          "crc32c_pending": sum("crc32c_b64" in e for e in manifest if e["path"].startswith(bucket)),
                          "ok_so_far": ok}), flush=True)
    Path("/out/gcs_manifest.json").write_text(json.dumps(manifest, indent=1))
    return ok


if __name__ == "__main__":
    good = fetch_hf()
    good = fetch_gcs() and good
    sys.exit(0 if good else 1)
