#!/usr/bin/env python3
"""Download the files in data_manifest.json into ROOT and check size and SHA256 (stdlib only).

Runs in a container (fetch_data.sh). Verified files are skipped, so it can be rerun after an
interruption. Exit code 0 only when every file matches the manifest.

  python -I fetch_data.py data_manifest.json /data/libero
"""

import hashlib
import json
import sys
import time
import urllib.request
from pathlib import Path


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 22), b""):
            h.update(block)
    return h.hexdigest()


def main() -> int:
    manifest, root = json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2])
    base = f"{manifest['source']}/resolve/{manifest['revision']}/"
    bad = 0
    for f in manifest["files"]:
        dst = root / f["path"]
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists() and dst.stat().st_size == f["size"] and sha256(dst) == f["sha256"]:
            print(f"ok (already) {f['path']}", flush=True)
            continue
        part = dst.with_suffix(dst.suffix + ".part")
        t0, h, n = time.time(), hashlib.sha256(), 0
        for attempt in range(3):
            try:
                with urllib.request.urlopen(base + f["path"], timeout=60) as r, open(part, "wb") as out:
                    for block in iter(lambda: r.read(1 << 22), b""):
                        out.write(block)
                        h.update(block)
                        n += len(block)
                break
            except OSError as e:
                print(f"retry {attempt + 1} {f['path']}: {e}", flush=True)
                h, n = hashlib.sha256(), 0
        if n == f["size"] and h.hexdigest() == f["sha256"]:
            part.rename(dst)
            print(f"ok {f['path']} {n / 1e6:.0f} MB {time.time() - t0:.0f} s", flush=True)
        else:
            bad += 1
            print(f"MISMATCH {f['path']}: {n} bytes, sha256 {h.hexdigest()}", flush=True)
    print(f"done: {len(manifest['files']) - bad}/{len(manifest['files'])} files match", flush=True)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
