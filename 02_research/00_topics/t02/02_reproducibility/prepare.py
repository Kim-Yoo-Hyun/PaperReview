"""Fetch only the pinned first-task inputs, inside the task's Docker volume."""
import argparse
import hashlib
import json
import tarfile
import time
import zipfile
from pathlib import Path

import requests
from huggingface_hub import hf_hub_download, snapshot_download


def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(8 << 20), b""):
            h.update(block)
    return h.hexdigest()


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["sources", "model", "assets"])
    ap.add_argument("--data", type=Path, default=Path("/data"))
    ap.add_argument("--checkpoint", choices=["sft", "rl"], default="sft")
    args = ap.parse_args()
    if not Path("/.dockerenv").exists():
        raise SystemExit("Run in local Docker, not on the host.")
    pins = json.loads(Path(__file__).with_name("pins.json").read_text())
    started = time.time()
    report = {"stage": args.stage, "started_unix": started, "inputs": []}
    root = args.data
    if args.stage == "sources":
        for name, pin in pins["sources"].items():
            dst = root / "sources" / name
            archive = root / "sources" / (name + ".tar.gz")
            archive.parent.mkdir(parents=True, exist_ok=True)
            url = f"https://codeload.github.com/{pin['repo']}/tar.gz/{pin['revision']}"
            if not archive.exists():
                temp = archive.with_suffix(".partial")
                with requests.get(url, stream=True, timeout=120) as r:
                    r.raise_for_status()
                    with temp.open("wb") as out:
                        for block in r.iter_content(1 << 20):
                            out.write(block)
                temp.rename(archive)
            if not dst.exists():
                unpack = root / "sources" / (name + "-unpack")
                unpack.mkdir(exist_ok=True)
                with tarfile.open(archive) as tar:
                    tar.extractall(unpack, filter="data")
                entries = list(unpack.iterdir())
                assert len(entries) == 1
                entries[0].rename(dst)
                unpack.rmdir()
            report["inputs"].append(dict(pin, path=str(dst), archive_sha256=digest(archive)))
            print(name, "ready", flush=True)
    elif args.stage == "model":
        pin = pins["model_rl" if args.checkpoint == "rl" else "model"]
        folder = root / ("model-rl" if args.checkpoint == "rl" else "model")
        snapshot_download(
            repo_id=pin["repo"], revision=pin["revision"], local_dir=folder,
            allow_patterns=["*.json", "*.safetensors", "*.pt", "*.model", "*.txt", "README.md", "LICENSE*"],
            max_workers=2,
        )
        r = requests.get(f"https://huggingface.co/api/models/{pin['repo']}/revision/{pin['revision']}?blobs=true", timeout=60)
        r.raise_for_status()
        metadata = r.json()
        assert metadata["sha"] == pin["revision"]
        for item in metadata["siblings"]:
            path = folder / item["rfilename"]
            if not path.is_file():
                continue
            sha = digest(path)
            if item.get("lfs"):
                assert sha == item["lfs"]["sha256"], path
            report["inputs"].append({"file": item["rfilename"], "bytes": path.stat().st_size, "sha256": sha})
        report["repo"] = pin
        report["license_metadata"] = metadata.get("cardData", {}).get("license")
    else:
        pin = pins["assets"]
        assets = root / "sources" / "RoboTwin" / "assets"
        assert assets.is_dir(), "Prepare sources first."
        for name, expected in pin["files"].items():
            archive = Path(hf_hub_download(pin["repo"], name, repo_type="dataset", revision=pin["revision"], local_dir=root / "downloads"))
            sha = digest(archive)
            assert sha == expected, name
            marker = root / "manifests" / (name + ".extracted")
            if not marker.exists():
                with zipfile.ZipFile(archive) as z:
                    for member in z.infolist():
                        target = (assets / member.filename).resolve()
                        if not target.is_relative_to(assets.resolve()):
                            raise ValueError(member.filename)
                    z.extractall(assets)
                marker.parent.mkdir(parents=True, exist_ok=True)
                marker.write_text(sha + "\n")
            report["inputs"].append({"file": name, "sha256": sha, "bytes": archive.stat().st_size})
            print(name, "ready", flush=True)
        # Same substitution as upstream update_embodiment_config_path.py;
        # only generated asset configs are written, never the pinned source.
        for template in (assets / "embodiments").rglob("*_tmp.yml"):
            target = template.with_name(template.name.replace("_tmp.yml", ".yml"))
            text = template.read_text().replace("${ASSETS_PATH}", str(assets.parent))
            target.write_text(text.replace("$ASSETS_PATH", str(assets.parent)))
        report["repo"] = pin
    report["elapsed_s"] = time.time() - started
    suffix = "-rl" if args.stage == "model" and args.checkpoint == "rl" else ""
    write_json(root / "manifests" / (args.stage + suffix + ".json"), report)
    print(json.dumps({"stage": args.stage, "files": len(report["inputs"]), "elapsed_s": report["elapsed_s"]}))


if __name__ == "__main__":
    main()
