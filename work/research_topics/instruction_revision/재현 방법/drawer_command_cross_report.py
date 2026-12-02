"""Archive raw crossover geometry, repeat every command, and verify the release."""
import argparse
from contextlib import contextmanager
from pathlib import Path
import shutil
import tarfile
import tempfile

from drawer_command_cross import inputs,prepare_all,run_all,sessions
from drawer_command_cross_score import score
from inside import write_json
from verify_atomic import read
from verify_stove import sha


@contextmanager
def unpack(folder):
    if not (folder/'study.tar.xz').exists():yield folder;return
    if (folder/'SHA256SUMS').exists():
        expected={n:h for h,n in (v.split('  ',1) for v in (folder/'SHA256SUMS').read_text().splitlines())}
        assert expected=={p.name:sha(p) for p in folder.iterdir() if p.is_file() and p.name!='SHA256SUMS'}
    with tempfile.TemporaryDirectory() as tmp:
        out=Path(tmp)
        with tarfile.open(folder/'study.tar.xz','r|xz') as z:
            for m in z:
                name=Path(m.name);assert m.isfile() and not name.is_absolute() and '..' not in name.parts
                p=out/name;p.parent.mkdir(parents=True,exist_ok=True)
                with p.open('xb') as dst,z.extractfile(m) as src:shutil.copyfileobj(src,dst)
        yield out


def proof(folder,out):
    p=read(folder/'physical_replay.json');assert p['archive_sha256']==sha(folder/'study.tar.xz')
    raw=read(out/'raw_run.json');assert p['raw']==raw
    repeat=p['archived']['run'];entries=sessions()
    assert raw['started']<raw['closed']<=repeat['started']<repeat['closed']
    assert repeat['order']==list(entries)[::-1] and repeat['policy_calls']==0 and set(repeat['runs'])==set(entries)
    assert all(v['file_sha256']==sha(out/'paths'/(n+'.json')) for n,v in repeat['runs'].items())
    a,b=read(out/'preparation.json'),p['archived']['preparation'];assert set(a)==set(b)
    for n in a:assert {k:v for k,v in a[n].items() if k!='first_rgb_changed'}=={k:v for k,v in b[n].items() if k!='first_rgb_changed'}


def pack(out,dest):
    result=score(out);assert result==read(out/'verification.json') and not dest.exists()
    stage=dest.with_name(dest.name+'.partial');stage.mkdir()
    with tarfile.open(stage/'study.tar.xz','w:xz',preset=4) as z:
        for p in sorted(out.rglob('*')):
            n=p.relative_to(out)
            if not p.is_file() or n.parts[0]=='inputs' or n.as_posix()=='verification.json':continue
            info=tarfile.TarInfo(n.as_posix());info.size=p.stat().st_size
            with p.open('rb') as src:z.addfile(info,src)
    with unpack(stage) as restored:
        assert score(restored)==result
        repeat=dict(run=run_all(restored,True),preparation=prepare_all(restored))
        write_json(stage/'physical_replay.json',dict(archive_sha256=sha(stage/'study.tar.xz'),raw=read(out/'raw_run.json'),archived=repeat))
        proof(stage,restored)
    write_json(stage/'verification.json',result)
    stage.rename(dest)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('folder',type=Path)
    ap.add_argument('stage',choices=('score','pack','verify','replay'));ap.add_argument('item',nargs='?');a=ap.parse_args()
    if a.stage=='pack':pack(a.folder,Path(a.item))
    elif a.stage=='replay':
        assert a.item is not None
        with unpack(a.folder) as out:
            inputs(out);write_json(Path(a.item),dict(run=run_all(out,True),preparation=prepare_all(out)))
    else:
        with unpack(a.folder) as out:
            r=score(out)
            if a.stage=='score':assert out==a.folder;write_json(out/'verification.json',r)
            else:assert r==read(a.folder/'verification.json');proof(a.folder,out)
            print('Verified',r['cross_paths'],'crossovers,',r['same_scene_reconstructions'],'source replays and',r['source_receipts'],'archived receipts',flush=True)
