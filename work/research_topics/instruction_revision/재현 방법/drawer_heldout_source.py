"""Verify official LIBERO rows in the pinned auxiliary Docker image before archiving."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen

import numpy as np
import torch


def verify(out, source=None):
    assert Path('/.dockerenv').is_file()
    packet=Path(__file__).resolve().parent
    meta=json.loads((packet/'drawer/heldout_4_5_source.json').read_text())
    raw=source.read_bytes() if source else urlopen(meta['url'],timeout=60).read()
    # Validate the known official bytes before deserializing the benchmark asset.
    assert hashlib.sha256(raw).hexdigest() == meta['sha256'] and len(raw) == meta['bytes']
    destination=out/'donors/official-drawer.pruned_init'
    assert destination.parent.is_dir()
    destination.write_bytes(raw)
    states=np.asarray(torch.load(destination,map_location='cpu',weights_only=False))
    assert list(states.shape) == meta['shape'] == [50,79] and np.isfinite(states).all()
    for name in ('starts.json','heldout_starts.json','heldout_4_5_starts.json'):
        for i,state in json.loads((packet/'drawer'/name).read_text()).items():
            assert np.array_equal(states[int(i)],state)
    proof=dict(source_sha256=meta['sha256'],selected_rows=[4,5],previous_exact_rows=[0,1,2,3],
               shape=list(states.shape),
               auxiliary_image='sha256:08b7618262f5d72767267bbdf8a98dd9538853ea0ec1cab8a976f3377fff1274',
               row_sha256={str(i):hashlib.sha256(np.asarray(states[i],dtype='<f8').tobytes()).hexdigest() for i in range(6)})
    assert len(set(proof['row_sha256'].values())) == 6
    (out/'audit').mkdir(exist_ok=True)
    (out/'audit/official_rows.json').write_text(json.dumps(proof,indent=2)+'\n')
    print('Verified official source hash and exact rows 0 through 5')


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path)
    ap.add_argument('--source',type=Path)
    a=ap.parse_args()
    verify(a.folder,a.source)
