#!/usr/bin/env python3
"""Check the CRC32C of the pi05_libero shards that GCS stores without an MD5 (fetch_models.py left them).

Reads the manifest that fetch_models.py wrote and recomputes every crc32c_b64 entry under
OPENPI_DATA_HOME, in the openpi image (google-crc32c ships with its gcsfs stack; a pure-Python table
version is the fallback). Writes verify_gcs.json; exit 1 on any mismatch.

  python verify_gcs.py --manifest /smoke/results/<date>-fetch-models/gcs_manifest.json --out /out
"""
import argparse
import base64
import json
import os
import sys
from pathlib import Path


def crc32c_file(path: Path) -> tuple[int, str]:
    try:
        import google_crc32c
        c = google_crc32c.Checksum()
        with open(path, "rb") as f:
            for block in iter(lambda: f.read(1 << 22), b""):
                c.update(block)
        return int.from_bytes(c.digest(), "big"), "google_crc32c"
    except ImportError:
        table = []
        for i in range(256):
            v = i
            for _ in range(8):
                v = (v >> 1) ^ 0x82F63B78 if v & 1 else v >> 1
            table.append(v)
        crc = 0xFFFFFFFF
        with open(path, "rb") as f:
            for block in iter(lambda: f.read(1 << 22), b""):
                for byte in block:
                    crc = table[(crc ^ byte) & 0xFF] ^ (crc >> 8)
        return crc ^ 0xFFFFFFFF, "pure-python"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--manifest", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    root = Path(os.environ["OPENPI_DATA_HOME"])
    out, ok = [], True
    for e in json.loads(args.manifest.read_text()):
        if "crc32c_b64" not in e:
            continue
        got, how = crc32c_file(root / e["path"])
        match = got == int.from_bytes(base64.b64decode(e["crc32c_b64"]), "big")
        ok &= match
        out.append({"path": e["path"], "size": e["size"], "crc32c_ok": match, "method": how})
        print(json.dumps(out[-1]), flush=True)
    (args.out / "verify_gcs.json").write_text(json.dumps({"all_ok": ok, "objects": out}, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
