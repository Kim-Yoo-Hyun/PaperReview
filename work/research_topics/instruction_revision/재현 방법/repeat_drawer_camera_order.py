"""Repeat the sole upper-drawer placement from the camera-order study on two fresh policy loads."""
import argparse
from contextlib import contextmanager
import json
import os
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile

from drawer_camera_order import PACKET, SCRIPT, parent, sessions
from inside import write_json
from verify_atomic import read
from verify_stove import sha
from verify_stove_layouts import check_replayed_paths, digest, replay

SOURCE = 'repeat_drawer_camera_order.py'
PRIMARY_HASH = 'eab3da71a322a148acf4254d9488a73976ed0c4906ec91fb809f890930f857de'
TRIGGER = 'drawer-1-2-k1-native-bottom.both-b2-s3'
SHARED = ('sources','preparation','clearance.json','camera_inputs.json','qualification.json','rng.json')


def selection():
    return {n:e for n,e in sessions().items() if (e['arm'],e['mode'],e['key']) == ('drawer-1-2-k1','native-bottom',3)}


@contextmanager
def shared(out, raw):
    for n in SHARED:
        (out/n).symlink_to((raw/n).resolve())
    try:
        yield
    finally:
        for n in SHARED:
            (out/n).unlink()


def original(folder):
    path = folder/'verification.json'
    assert sha(path) == PRIMARY_HASH
    old = read(path)['paths_by_session']
    assert [n for n,r in old.items() if r['at30'] == 'top'] == [TRIGGER]
    return old


def collect(raw, out):
    from inside import artifacts
    from run_atomic import SIM_PYTHON, utc
    from run_stove_pose import policy_block
    runtime = read(raw/'runtime.json')
    assert os.environ['REVISION_IMAGE_ID'] == runtime['image'] and artifacts(download=False)['files'] == runtime['checkpoint']
    assert all(sha(PACKET/n) == h for n,h in runtime['sources'].items())
    out.mkdir()
    for name in ('paths','logs','receipts','frames'):
        (out/name).mkdir()
    entries = selection()
    write_json(out/'sessions.json',entries)
    os.environ.update(XLA_PYTHON_CLIENT_PREALLOCATE='false',XLA_PYTHON_CLIENT_MEM_FRACTION='0.50',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
    sim = [SIM_PYTHON,str(PACKET/SCRIPT),str(out)]
    loads = []
    with shared(out,raw):
        for b in (1,2):
            cache = Path('/tmp/upper-placement-repeat')/str(b)
            assert not cache.exists()
            os.environ['JAX_COMPILATION_CACHE_DIR'] = str(cache)
            batch = [e for e in entries.values() if e['block'] == b]
            loads.append(dict(block=b,cache=str(cache),empty_before_load=True,started=utc()))
            policy_block(out,sim,batch,f'block-{b}',f'policy-{b}.log',workers=6)
            loads[-1]['closed'] = utc()
            write_json(out/'environment.json',dict(primary_sha256=PRIMARY_HASH,trigger=TRIGGER,post_hoc=True,
                       source_sha256=sha(PACKET/SOURCE),image=runtime['image'],gpu=runtime['gpu'],
                       checkpoint_sha256=digest(runtime['checkpoint']),loads=loads))
            print('Closed targeted model load',b,flush=True)


def check(out, raw, old):
    from drawer_camera_order_audit import geometry_reader
    from drawer_camera_order_score import make_cell, path_record
    from verify_middle_aperture import check_sessions, contact_geometry
    from drawer_width import tape_for
    entries = selection()
    check_sessions(out,entries,[1,2])
    env = read(out/'environment.json')
    assert env['primary_sha256'] == PRIMARY_HASH and env['source_sha256'] == sha(PACKET/SOURCE)
    assert env['image'] == read(raw/'runtime.json')['image'] and env['post_hoc'] and env['trigger'] == TRIGGER
    loads = env['loads']
    assert [l['block'] for l in loads] == [1,2] and loads[0]['cache'] != loads[1]['cache'] and all(l['empty_before_load'] for l in loads)
    assert loads[0]['started'] < loads[0]['closed'] <= loads[1]['started'] < loads[1]['closed']
    keys, geo = read(raw/'rng.json'), read(raw/'qualification.json')['geometry']['2']
    refs = {(e['arm'],m):tape_for(raw,e['arm'],m) for e in entries.values() for m in (e['mode'],parent.alternate(e['mode']))}
    seen, outcomes, groups = set(), {}, {}
    with geometry_reader() as (independent,_):
        for b in (1,2):
            infos, before = {}, {}
            for n,e in entries.items():
                if e['block'] != b:
                    continue
                path, prefix, _, _ = path_record(out,e,contact_geometry(geo),refs,keys,seen)
                measured,_ = independent(lambda filename:(out/filename).read_bytes(),e,geo,keys)
                assert all(path[f] == v for f,v in measured.items())
                first = lambda folder: json.loads((folder/e['receipts']).read_bytes().splitlines()[0])
                prior, now = first(raw), first(out)
                assert all(prior[f] == now[f] for f in ('rgb_sha256','proprioception','rng_before','rng_after','prompt'))
                infos[e['view']], before[e['view']] = path, prefix
                outcomes[n] = dict(repeat=path, primary={f:old[n][f] for f in ('contact','first_destination','at15','at30')},
                                   first_reply_matches_primary=prior['actions_sha256'] == now['actions_sha256'])
            cell = make_cell(infos,before)
            groups[str(b)] = dict(targets=cell['targets'],prefix=cell['prefix'],at15={v:r['at15'] for v,r in infos.items()},
                                  at30={v:r['at30'] for v,r in infos.items()})
    return dict(paths=len(entries), queries=sum(e['queries'] for e in entries.values()),groups=groups,paths_by_session=outcomes)


def seal(raw, out, old, target):
    assert not target.exists()
    with shared(out,raw):
        write_json(out/'verification.json',check(out,raw,old))
        proof = replay(out,script=SCRIPT,entries=selection(),workers=3)
        check_replayed_paths(out,proof,selection(),{})
        write_json(out/'physical_replay.json',proof)
    files = [p for p in sorted(out.rglob('*')) if p.is_file() and (p.parent.name != 'logs' or p.name.startswith('policy-'))]
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        archive = Path(tmp)/target.name
        with tarfile.open(archive,'w:xz',preset=4) as z:
            for p in files:
                z.add(p,arcname=p.relative_to(out))
            z.add(PACKET/SOURCE,arcname=SOURCE)
        verify_bundle(raw,old,archive)
        archive.rename(target)


def verify_bundle(raw, old, archive):
    with tempfile.TemporaryDirectory() as tmp, tarfile.open(archive,'r|xz') as z:
        out = Path(tmp)
        for member in z:
            n = Path(member.name)
            assert member.isfile() and not n.is_absolute() and '..' not in n.parts
            (out/n).parent.mkdir(parents=True,exist_ok=True)
            with (out/n).open('xb') as dst, z.extractfile(member) as src:
                shutil.copyfileobj(src,dst)
        assert sha(out/SOURCE) == sha(PACKET/SOURCE)
        with shared(out,raw):
            assert check(out,raw,old) == read(out/'verification.json')
            check_replayed_paths(out,read(out/'physical_replay.json'),selection(),{})


if __name__ == '__main__':
    from drawer_camera_order_report import unpack
    ap = argparse.ArgumentParser()
    ap.add_argument('stage',choices=('collect','seal','verify'))
    ap.add_argument('primary',type=Path)
    ap.add_argument('repeat',type=Path)
    ap.add_argument('bundle',nargs='?',type=Path)
    args = ap.parse_args()
    old = original(args.primary)
    with unpack(args.primary) as raw:
        if args.stage == 'collect':
            collect(raw,args.repeat)
        elif args.stage == 'seal':
            seal(raw,args.repeat,old,args.bundle)
        else:
            verify_bundle(raw,old,args.repeat)
    print('Completed targeted',args.stage,flush=True)
