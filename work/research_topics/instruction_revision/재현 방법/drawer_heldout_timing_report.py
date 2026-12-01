"""Audit, archive and independently replay all held-out preparation and policy paths."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shutil
import subprocess
import sys

from drawer_camera_order_report import checksums, check_proof, combine, unpack, write_blocks
from drawer_heldout_gate import sessions as donor_sessions
from drawer_heldout_starts import HOSTS, LAYOUT, MODES, select_shift
from drawer_heldout_timing import SCRIPT, sessions
from drawer_heldout_timing_audit import open_start
from drawer_heldout_timing_score import score
from drawer_wrist_timing import CAMERAS, CHANNELS, ROUTES
from inside import write_json
from verify_atomic import PACKET, read
from verify_stove import sha
from verify_stove_layouts import check_replayed_paths, digest, replay

ANALYSIS=('drawer_heldout_timing_score.py','drawer_heldout_timing_report.py','plot_drawer_heldout_timing.py',
          'drawer_heldout_timing_replay.py','drawer_heldout_source.py',
          'drawer_wrist_timing_score.py','drawer_camera_order_score.py','drawer_camera_order_audit.py',
          'drawer_camera_order_report.py','archive_aperture.py')


def manifest(out, install=False):
    hashes={n:sha(PACKET/n) for n in ANALYSIS}
    if install:
        (out/'audit').mkdir(exist_ok=True)
        for n in hashes:
            shutil.copyfile(PACKET/n,out/'sources'/n)
        write_json(out/'audit/analysis_sources.json',hashes)
    assert read(out/'audit/analysis_sources.json') == hashes
    assert all(sha(out/'sources'/n) == h for n,h in hashes.items())


def child(script, *args):
    command=[sys.executable,str(PACKET/script),*map(str,args)]
    p=subprocess.run(command,capture_output=True,text=True,timeout=360)
    if p.returncode:
        raise RuntimeError(' '.join(map(str,args))+'\n'+p.stderr[-2500:])
    return json.loads(p.stdout.strip().splitlines()[-1])


def pixel_checks(out):
    selected={n:e for n,e in sessions().items() if e['key']==0 and e['block']==1}
    with ThreadPoolExecutor(max_workers=3) as pool:
        values=dict(pool.map(lambda n:(n,child('drawer_heldout_timing_audit.py',out,n)),selected))
    (out/'audit').mkdir(exist_ok=True)
    write_json(out/'audit/pixel_checks.json',values)


def check_pixels(out):
    selected={n:e for n,e in sessions().items() if e['key']==0 and e['block']==1}
    values=read(out/'audit/pixel_checks.json')
    assert set(values) == set(selected)
    rows,cutoffs=[],0
    for name,v in values.items():
        tape=read(out/'paths'/(name+'.json'))
        assert [r['query'] for r in v['queries']] == list(range(4))
        for r in v['queries']:
            q=tape['queries'][r['query']]
            assert r['physics'] == q['physics'] and r['selected'] == q['render']['selected']
            assert r['wire_match'] == (r['delivered'] == q['render']['sent'])
            assert r['exact'] == (r['wire_match'] and r['native'] == q['live'] and (not r['selected'] or r['narrow'] == q['render']['narrow_rgb']))
            assert 1 <= r['attempts'] <= 8
            rows.append(r)
        if v['contact_control'] is not None:
            expected={f'{view}/{i}' for view,routes in ROUTES.items() for i,route in enumerate(routes) if i>0 and CHANNELS[route]}
            assert set(v['cutoff']) == expected
            assert all(not r['selected'] and set(r['sent']) == set(CAMERAS) for r in v['cutoff'].values())
            cutoffs += len(v['cutoff'])
        else:
            assert not v['cutoff']
    return dict(paths=len(values),queries=len(rows),matched_wire=sum(r['wire_match'] for r in rows),
                exact=sum(r['exact'] for r in rows),suppressed_after_real_contact=cutoffs)


def replay_scene(out, arm, mode):
    from drawer_sim import observe
    from middle_aperture_sim import stationary_probe
    from verify_middle_aperture import TASK
    env,scene,ref=open_start(out,arm,mode)
    try:
        _,sample=observe(env,None,False,TASK['prompt'])
        assert (sample['physics'],sample['state']) == (ref['first']['physics'],ref['first']['state'])
        assert stationary_probe(env,scene) == ref['stationary']
        return dict(session=f'{arm}/{mode}',prefix_controls=160,return_controls=60,stationary_controls=20,
                    final_physics=sample['physics'],changed_first_rgb=sample['live'] != ref['first']['live'])
    finally:
        env.close()


def preparation_replay(out):
    tasks=[('donor',n) for n in donor_sessions()]+[('return',n) for n in donor_sessions()]
    tasks += [('scene',f'{a}/{m}') for a in LAYOUT for m in MODES]
    def one(task):
        kind,name=task
        if kind=='scene':
            value=child('drawer_heldout_timing_report.py',out,'one-prepare',name)
        else:
            value=child('drawer_heldout_gate.py',out/'donors','replay' if kind=='donor' else 'replay-return',name)
        return kind+'/'+name,value
    with ThreadPoolExecutor(max_workers=4) as pool:
        return dict(pool.map(one,tasks))


def clearance_one(out, layout):
    saved=read(out/'clearance.json')
    actual=json.loads(json.dumps(select_shift(out,layout,saved['arrangements'])))
    assert actual == saved['choices'][str(layout)]
    return dict(layout=layout,choice_sha256=digest(actual),shift=actual['shift'],
                common_candidates=len(actual['common']),
                independent_candidates={n:len(v) for n,v in actual['independent'].items()},joint_pairs=len(actual['joint']))


def clearance_replay(out):
    return {str(l):child('drawer_heldout_timing_report.py',out,'one-clearance',l) for l in (4,5)}


def check_preparation_replay(out, report):
    expected={*(f'{kind}/{n}' for kind in ('donor','return') for n in donor_sessions()),
              *(f'scene/{a}/{m}' for a in LAYOUT for m in MODES)}
    assert set(report) == expected
    for key,r in report.items():
        parts=key.split('/')
        if parts[0]=='donor':
            assert r['controls']==160 and r['queries']==32
            target=read(out/'donors/paths'/(parts[1]+'.json'))['final_physics']
        elif parts[0]=='return':
            assert r['controls']==60 and r['stationary_controls']==20
            target=read(out/'donors/preparation'/(parts[1]+'.json'))['first']['physics']
        else:
            assert r['prefix_controls']==160 and r['return_controls']==60 and r['stationary_controls']==20
            target=read(out/'preparation'/f'{parts[1]}-{parts[2]}-60.json')['first']['physics']
        assert r['final_physics'] == target


def evaluate(out, install=False):
    manifest(out,install)
    result=score(out)
    result['sampled_renders']=check_pixels(out)
    original=read(out/'donors/sources/drawer/heldout_4_5_source.json')
    assert sha(out/'donors/official-drawer.pruned_init') == original['sha256']
    source_check=read(out/'audit/official_rows.json')
    assert source_check['source_sha256'] == original['sha256']
    assert source_check['selected_rows'] == [4,5] and source_check['previous_exact_rows'] == [0,1,2,3]
    result['official_rows']=source_check
    if (out/'audit/preparation_replay.json').exists():
        check_preparation_replay(out,read(out/'audit/preparation_replay.json'))
    clearance=read(out/'audit/clearance_replay.json')
    assert set(clearance) == {'4','5'}
    for layout,value in clearance.items():
        choice=read(out/'clearance.json')['choices'][layout]
        assert value['choice_sha256'] == digest(choice) and value['shift'] == choice['shift']
    result['clearance_replay']=clearance
    return result


def physical(out):
    result=replay(out,script=SCRIPT,entries=sessions(),workers=6)
    check_replayed_paths(out,result,sessions(),{})
    return result


def pack(out,destination):
    assert not destination.exists()
    result=read(out/'verification.json')
    assert evaluate(out) == result
    stage=destination.with_name(destination.name+'.partial')
    stage.mkdir(exist_ok=True)
    first=read(out/'raw_replay.json')
    check_replayed_paths(out,first,sessions(),{})
    prep_first=read(out/'audit/preparation_replay.json')
    check_preparation_replay(out,prep_first)
    archive_marker=stage/'blocks-complete.pending.json'
    if not archive_marker.exists():
        write_blocks(out,stage,sessions())
        write_json(archive_marker,{n:sha(stage/n) for n in ('model-1.tar.xz','model-2.tar.xz')})
    assert read(archive_marker) == {n:sha(stage/n) for n in ('model-1.tar.xz','model-2.tar.xz')}
    shutil.copyfile(out/'verification.json',stage/'verification.json')
    checkpoint=stage/'archive_replay.pending.json'
    with unpack(stage) as restored:
        assert evaluate(restored) == result
        assert clearance_replay(restored) == read(restored/'audit/clearance_replay.json')
        hashes={n:sha(stage/n) for n in ('model-1.tar.xz','model-2.tar.xz')}
        if checkpoint.exists():
            cache=read(checkpoint)
            assert cache['blocks'] == hashes
            second,prep_second=cache['report'],cache['preparation']
        else:
            print('Archived recount complete. Replaying all 640 commands and 24 preparation checks.',flush=True)
            second=physical(restored)
            prep_second=preparation_replay(restored)
            write_json(checkpoint,dict(blocks=hashes,report=second,preparation=prep_second))
        check_replayed_paths(restored,second,sessions(),{})
        check_preparation_replay(restored,prep_second)
        first['runs'].sort(key=lambda x:x['session'])
        second['runs'].sort(key=lambda x:x['session'])
        write_json(stage/'physical_replay.json',combine(first,second,stage))
        write_json(stage/'preparation_replay.json',dict(raw=prep_first,archived=prep_second,block_sha256=hashes))
        check_proof(stage,restored,sessions())
    checkpoint.unlink()
    archive_marker.unlink()
    (stage/'SHA256SUMS').write_text(''.join(f'{h}  {n}\n' for n,h in checksums(stage).items()))
    stage.rename(destination)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path)
    ap.add_argument('stage',choices=('pixels','prepare-replay','one-prepare','clearance','one-clearance','score','verify','replay','pack'))
    ap.add_argument('item',nargs='?')
    a=ap.parse_args()
    if a.stage=='one-clearance':
        print(json.dumps(clearance_one(a.folder,int(a.item))))
    elif a.stage=='clearance':
        r=clearance_replay(a.folder)
        write_json(a.folder/'audit/clearance_replay.json',r)
        print('Both geometry-only candidate grids exactly reproduced')
    elif a.stage=='one-prepare':
        arm,mode=a.item.split('/')
        print(json.dumps(replay_scene(a.folder,arm,mode)))
    elif a.stage=='pixels':
        pixel_checks(a.folder)
        print(check_pixels(a.folder))
    elif a.stage=='prepare-replay':
        if not (a.folder/'audit/clearance_replay.json').exists():
            write_json(a.folder/'audit/clearance_replay.json',clearance_replay(a.folder))
        r=preparation_replay(a.folder)
        check_preparation_replay(a.folder,r)
        write_json(a.folder/'audit/preparation_replay.json',r)
        print('Replayed',len(r),'preparation checks')
    elif a.stage=='replay':
        with unpack(a.folder) as out:
            assert out == a.folder or a.item is not None, 'Supply a new output file for archive replay'
            destination=Path(a.item) if a.item else a.folder/'raw_replay.json'
            write_json(destination,physical(out))
    elif a.stage=='pack':
        pack(a.folder,Path(a.item))
    else:
        with unpack(a.folder) as out:
            value=evaluate(out,install=a.stage=='score')
            if a.stage=='score':
                assert out == a.folder
                write_json(out/'verification.json',value)
            else:
                assert value == read(a.folder/'verification.json')
                if (a.folder/'physical_replay.json').exists():
                    check_proof(a.folder,out,sessions())
                    proof=read(a.folder/'preparation_replay.json')
                    assert proof['block_sha256'] == {n:sha(a.folder/n) for n in ('model-1.tar.xz','model-2.tar.xz')}
                    check_preparation_replay(out,proof['raw'])
                    check_preparation_replay(out,proof['archived'])
            print('Verified',value['paths'],'paths and',value['queries'],'receipts',flush=True)
