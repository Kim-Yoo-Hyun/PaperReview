"""Audit native camera receipts and preserve repeated physical reconstructions."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shutil
import subprocess
import sys

from drawer_basic_control import DESIGN, SCRIPT, sessions, starts
from drawer_basic_control_sim import environment, prepare, restore, restore_all
from drawer_basic_control_score import score
from drawer_camera_order_report import checksums, check_proof, combine, unpack, write_blocks
from inside import write_json
from verify_atomic import PACKET, read
from verify_stove import sha
from verify_stove_layouts import check_replayed_paths, replay

ANALYSIS=('drawer_basic_control_score.py','drawer_basic_control_report.py','plot_drawer_basic_control.py',
    'drawer_wrist_timing_score.py','drawer_camera_order_audit.py','drawer_camera_order_report.py',
    'archive_aperture.py','drawer_bowl_position.py')


def manifest(out,install=False):
    hashes={n:sha(PACKET/n) for n in ANALYSIS}
    if install:
        for n in hashes:shutil.copyfile(PACKET/n,out/'sources'/n)
        write_json(out/'audit/analysis_sources.json',hashes)
    assert read(out/'audit/analysis_sources.json')==hashes
    assert all(sha(out/'sources'/n)==h for n,h in hashes.items())


def pixels_one(out,name):
    from atomic_control import capture_state
    from drawer_location_sim import LocationCabinet
    from drawer_sim import observe,state_hash
    e=sessions()[name];env=environment(e['arm'])
    try:
        scene=LocationCabinet(env);common=restore(env,scene,e['arm'],out)
        prep=prepare(env,scene,common,e['mode'],60,out=out,arm=e['arm'])
        ref=read(out/'preparation'/f"{e['arm']}-{e['mode']}-60.json")
        assert all(v==ref[k] for k,v in prep.items()) and scene.read()==ref['handoff']
        tape=read(out/'paths'/(name+'.json'));wire=[json.loads(v) for v in (out/e['receipts']).read_bytes().splitlines()]
        records=[]
        for i in range(4):
            q=tape['queries'][i]
            for attempt in range(1,9):
                _,sample=observe(env,None,False,e['source'])
                assert (sample['physics'],sample['state'])==(q['physics'],q['state'])
                if sample['live']==q['live']==wire[i]['rgb_sha256']:break
            records.append(dict(query=i,attempts=attempt,physics=sample['physics'],live=sample['live'],exact=sample['live']==q['live']==wire[i]['rgb_sha256']))
            assert state_hash(capture_state(env))==q['physics']
            if i<3:
                for row in tape['rows'][5*i:5*i+5]:
                    env.step(row['action']);assert scene.policy_row()=={k:v for k,v in row.items() if k!='action'}
        return records
    finally:env.close()


def pixels(out):
    selected=[n for n,e in sessions().items() if e['key']==0 and e['block']==1]
    def one(n):
        proc=subprocess.run([sys.executable,str(PACKET/'drawer_basic_control_report.py'),str(out),'one-pixels',n],capture_output=True,text=True,timeout=360)
        if proc.returncode:raise RuntimeError(n+'\n'+proc.stderr[-2000:])
        return n,json.loads(proc.stdout.strip().splitlines()[-1])
    with ThreadPoolExecutor(max_workers=3) as pool:result=dict(pool.map(one,selected))
    write_json(out/'audit/pixel_checks.json',result)


def check_pixels(out):
    report=read(out/'audit/pixel_checks.json')
    assert set(report)=={n for n,e in sessions().items() if e['key']==0 and e['block']==1}
    matched=0
    for n,records in report.items():
        queries=read(out/'paths'/(n+'.json'))['queries'];assert [v['query'] for v in records]==list(range(4))
        for r in records:
            q=queries[r['query']];assert r['physics']==q['physics'] and 1<=r['attempts']<=8
            assert r['exact']==(r['live']==q['live']);matched+=r['exact']
    return dict(paths=10,queries=40,exact=matched)


def check_preparation(out,proof):
    assert set(proof)==set(starts())
    for name,s in starts().items():
        p=read(out/'preparation'/f"{s['arm']}-{s['mode']}-60.json");r=proof[name]
        assert r['physics']==p['first']['physics'] and r['prefix_controls']==s['prefix_controls']
        assert r['lead']==60 and r['stationary_controls']==20


def evaluate(out,install=False):
    manifest(out,install);result=score(out);result['sampled_renders']=check_pixels(out)
    check_preparation(out,read(out/'audit/preparation_replay.json'))
    source=read(out/'audit/official_rows_current.json');meta=read(PACKET/'drawer/heldout_4_5_source.json')
    assert source['source_sha256']==meta['sha256']==sha(out/'parent/donors/official-drawer.pruned_init')
    assert source['selected_rows']==[4,5] and source['previous_exact_rows']==[0,1,2,3]
    result['official_source']=source
    if (out/'audit/preflight_correction.json').exists():
        correction=read(out/'audit/preflight_correction.json');assert correction['upper_inference_before_correction']==0
        for filename,physics in correction['physical_starts_unchanged'].items():
            old=read(out/'audit/preflight_failure/preparation'/filename);new=read(out/'preparation'/filename)
            assert old['first']['physics']==new['first']['physics']==physics
            assert all(old[k]==new[k] for k in ('common','donor_physics','actions','rows','start','handoff','geometry','stationary'))
        assert len(correction['physical_starts_unchanged'])==10
        result['preflight_correction']=correction
    return result


def physical(out):
    result=replay(out,script=SCRIPT,entries=sessions(),workers=6)
    check_replayed_paths(out,result,sessions(),{})
    return result


def pack(out,destination):
    assert not destination.exists()
    result=read(out/'verification.json');assert evaluate(out)==result
    first=read(out/'raw_replay.json');check_replayed_paths(out,first,sessions(),{})
    preparation=read(out/'audit/preparation_replay.json');check_preparation(out,preparation)
    stage=destination.with_name(destination.name+'.partial');stage.mkdir(exist_ok=True)
    marker=stage/'blocks-complete.pending.json'
    if not marker.exists():
        write_blocks(out,stage,sessions())
        write_json(marker,{n:sha(stage/n) for n in ('model-1.tar.xz','model-2.tar.xz')})
    hashes={n:sha(stage/n) for n in ('model-1.tar.xz','model-2.tar.xz')};assert read(marker)==hashes
    shutil.copyfile(out/'verification.json',stage/'verification.json')
    checkpoint=stage/'archive_replay.pending.json'
    with unpack(stage) as restored:
        assert evaluate(restored)==result
        if checkpoint.exists():
            cache=read(checkpoint);assert cache['blocks']==hashes
            second,prep=cache['report'],cache['preparation']
        else:
            print('Replaying archived 160 policy paths and ten starts',flush=True)
            second=physical(restored);prep=restore_all(restored)
            write_json(checkpoint,dict(blocks=hashes,report=second,preparation=prep))
        check_preparation(restored,prep);check_replayed_paths(restored,second,sessions(),{})
        first['runs'].sort(key=lambda v:v['session']);second['runs'].sort(key=lambda v:v['session'])
        write_json(stage/'physical_replay.json',combine(first,second,stage))
        write_json(stage/'preparation_replay.json',dict(raw=preparation,archived=prep,block_sha256=hashes))
        check_proof(stage,restored,sessions())
    marker.unlink();checkpoint.unlink()
    (stage/'SHA256SUMS').write_text(''.join(f'{h}  {n}\n' for n,h in checksums(stage).items()))
    stage.rename(destination)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('folder',type=Path)
    ap.add_argument('stage',choices=('pixels','one-pixels','score','verify','replay','pack'));ap.add_argument('item',nargs='?');a=ap.parse_args()
    if a.stage=='one-pixels':print(json.dumps(pixels_one(a.folder,a.item)))
    elif a.stage=='pixels':pixels(a.folder);print(check_pixels(a.folder))
    elif a.stage=='pack':pack(a.folder,Path(a.item))
    elif a.stage=='replay':
        with unpack(a.folder) as out:
            assert out==a.folder or a.item is not None
            write_json(Path(a.item) if a.item else out/'raw_replay.json',physical(out))
    else:
        with unpack(a.folder) as out:
            result=evaluate(out,install=a.stage=='score')
            if a.stage=='score':
                assert out==a.folder;write_json(out/'verification.json',result)
            else:
                assert result==read(a.folder/'verification.json');check_proof(a.folder,out,sessions())
                prep=read(a.folder/'preparation_replay.json')
                assert prep['block_sha256']=={n:sha(a.folder/n) for n in ('model-1.tar.xz','model-2.tar.xz')}
                for key in ('raw','archived'):check_preparation(out,prep[key])
            print('Verified',result['paths'],'paths and',result['queries'],'receipts',flush=True)
