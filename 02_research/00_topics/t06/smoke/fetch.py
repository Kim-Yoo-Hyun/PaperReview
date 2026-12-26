"""Download the official SIMPLE weights, demos and eval scenes of one task at pinned commits.

Runs in the psi:sm120 image (it has huggingface_hub), no GPU:  fetch.py <out_dir>
fetch.py <out_dir> <task> ...   only the current demos (2026-11-12 archive) of other tasks, added to the same folder and manifest
Every file comes from the authors' Hugging Face organisation USC-PSI-Lab, nothing from other
folders on this machine. Writes <out_dir>/manifest.json with repo, commit, size and SHA256.
"""
import hashlib, json, pathlib, shutil, sys, zipfile
from huggingface_hub import hf_hub_download, snapshot_download

OUT = pathlib.Path(sys.argv[1])
T = "G1WholebodyLocomotionPickBetweenTablesTeleop-v0"
MODEL = ("USC-PSI-Lab/psi-model", "model", "ebb4129deaff227b7c1ebbbc69a2a5cdaf9e1fc1")
DATA, EVAL = "USC-PSI-Lab/psi-data", "USC-PSI-Lab/SIMPLE-eval"
low = T.lower()
WEIGHTS = [
    f"psi0/simple-checkpoints/{low}.simple.flow1000.cosine.lr1.0e-04.b64.gpus4.2604081126/*",
    *[f"act/act-g1-simple/{low}.g1.cosine.lr1.0e-04.b128.gpus4.2604150549/{f}"
      for f in ("argv.txt", "run_config.json", "envs.txt", "checkpoints/ckpt_40000/model.safetensors",
                "wandb/run-20260415_054931-d0y5ddgb/files/wandb-metadata.json",
                "wandb/run-20260415_054931-d0y5ddgb/files/config.yaml")],
    f"openpi-05/{T}/*",
]
# every distinct archive of this task's demos and eval scenes in the history of psi-data
DEMOS = {"2026-04-08": "b58dcbc9", "2026-06-17": "05f471e9", "2026-08-09": "19e9a215",
         "2026-11-02a": "bf9f4b37", "2026-11-02b": "7e63b1fc", "2026-11-12": "7a4b4bea"}
EVALS = {"2026-04-08a": "b58dcbc9", "2026-04-08b": "3df63260", "2026-06-17": "a7d4cb67",
         "2026-08-09": "19e9a215", "2026-09-14": "7fb4a11d", "2026-11-02": "bf9f4b37", "2026-11-12": "43b666e7"}
FULL = json.loads((pathlib.Path(__file__).parent / "psi_data_commits.json").read_text())


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while b := f.read(1 << 24):
            h.update(b)
    return h.hexdigest()


def unzip(src, dst):
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True)
    with zipfile.ZipFile(src) as z:
        for n in z.namelist():  # refuse paths that leave dst
            assert not n.startswith("/") and ".." not in pathlib.PurePosixPath(n).parts, n
        z.extractall(dst)


if len(sys.argv) > 2:
    man = json.loads((OUT / "manifest.json").read_text())
    for t in sys.argv[2:]:
        tag = "2026-11-12"; rev = DEMOS[tag]; dst = OUT / "demos" / tag / t
        z = hf_hub_download(DATA, f"simple/{t}.zip", repo_type="dataset", revision=FULL[rev], local_dir=OUT / "zips" / "demos" / tag)
        with zipfile.ZipFile(z) as f:
            roots = {pathlib.PurePosixPath(n).parts[0] for n in f.namelist()}
        assert roots == {t} and not dst.exists(), (roots, dst)
        unzip(z, OUT / "zips" / "tmp"); shutil.move(OUT / "zips" / "tmp" / t, dst)
        man.append(dict(repo=DATA, commit=FULL[rev], path=f"demos/{tag}/{t}", file=f"simple/{t}.zip", size=pathlib.Path(z).stat().st_size, sha256=sha(z)))
        (OUT / "manifest.json").write_text(json.dumps(man, indent=1))
    print("added", sys.argv[2:]); sys.exit()

man = []
snapshot_download(MODEL[0], repo_type="model", revision=MODEL[2], allow_patterns=WEIGHTS,
                  local_dir=OUT / "weights", max_workers=4)
for p in sorted((OUT / "weights").rglob("*")):
    if p.is_file() and ".cache" not in p.parts:
        man.append(dict(repo=MODEL[0], commit=MODEL[2], path=str(p.relative_to(OUT)), size=p.stat().st_size, sha256=sha(p)))
for kind, table, sub in (("demos", DEMOS, "simple"), ("eval_history", EVALS, "simple-eval")):
    for tag, rev in table.items():
        z = hf_hub_download(DATA, f"{sub}/{T}.zip", repo_type="dataset", revision=FULL[rev], local_dir=OUT / "zips" / kind / tag)
        unzip(z, OUT / kind / tag)
        man.append(dict(repo=DATA, commit=FULL[rev], path=f"{kind}/{tag}", file=f"{sub}/{T}.zip",
                        size=pathlib.Path(z).stat().st_size, sha256=sha(z)))
ev = "beed3bedbbed5d2894ca11a97606fe37451ee223"
snapshot_download(EVAL, repo_type="dataset", revision=ev, allow_patterns=[f"{T}/*", "README.md"], local_dir=OUT / "SIMPLE-eval")
man.append(dict(repo=EVAL, commit=ev, path=f"SIMPLE-eval/{T}"))
(OUT / "manifest.json").write_text(json.dumps(man, indent=1))
print("done", len(man))
