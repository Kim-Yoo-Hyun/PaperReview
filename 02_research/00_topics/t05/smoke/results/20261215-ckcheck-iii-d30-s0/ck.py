# Integrity of the iii-d30-s0 checkpoint, against the finalized i-s0 checkpoint.
import hashlib, json, os, sys
import torch
from safetensors.torch import load_file
root = "/derived/train"
def info(name):
    d = f"{root}/{name}/checkpoints"
    steps = sorted(os.listdir(d)); last = os.path.realpath(f"{d}/last")
    pm = f"{d}/last/pretrained_model"
    files = sorted(os.listdir(pm))
    h = hashlib.sha256()
    with open(f"{pm}/model.safetensors", "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""): h.update(b)
    sd = load_file(f"{pm}/model.safetensors")
    nonfinite = [k for k, v in sd.items() if v.is_floating_point() and not torch.isfinite(v).all()]
    ts = json.load(open(f"{d}/last/training_state/training_step.json")) if os.path.exists(f"{d}/last/training_state/training_step.json") else None
    tc = json.load(open(f"{pm}/train_config.json"))
    return dict(steps=steps, last=os.path.basename(last), files=files, sha256=h.hexdigest(),
                size=os.path.getsize(f"{pm}/model.safetensors"), n_tensors=len(sd), nonfinite=nonfinite,
                training_step=ts, cfg=dict(steps=tc["steps"], seed=tc["seed"], batch=tc["batch_size"], root=tc["dataset"]["root"])), sd
a, sda = info("iii-d30-s0"); b, sdb = info("i-s0")
for k in ("steps", "last", "files", "sha256", "size", "n_tensors", "nonfinite", "training_step", "cfg"):
    print(f"{k:14s} iii-d30-s0: {a[k]}\n{'':14s} i-s0:       {b[k]}")
same_keys = sda.keys() == sdb.keys()
same_shapes = all(sda[k].shape == sdb[k].shape and sda[k].dtype == sdb[k].dtype for k in sda)
diff = [k for k in sda if not torch.equal(sda[k], sdb[k])]
print("same keys", same_keys, "same shapes/dtypes", same_shapes, "tensors that differ from i-s0", len(diff), "of", len(sda))
