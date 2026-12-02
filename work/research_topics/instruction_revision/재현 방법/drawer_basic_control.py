"""Collect original and closed-drawer preparation controls with one frozen policy."""
import argparse
from importlib.metadata import version
import json
import os
from pathlib import Path
import shutil
import subprocess
import tarfile

from drawer_heldout_starts import LAYOUT
from inside import write_json
from verify_atomic import PACKET, read
from verify_middle_aperture import TASK
from verify_stove import sha

SCRIPT='drawer_basic_control.py'
DESIGN_FILE='drawer/drawer_basic_control.json'
DESIGN=read(PACKET/DESIGN_FILE)


def starts():
    values=[dict(arm=f'original-{l}',mode='original',layout=l,group='original',position='original',prefix_controls=0)
            for l in DESIGN['layouts']]
    values += [dict(arm=a,mode=p+'-closed',layout=l,group='prepared',position=p,prefix_controls=160)
               for a,l in LAYOUT.items() for p in ('native','crossed')]
    return {e['arm']+'/'+e['mode']:e for e in values}


def sessions():
    base=[]
    for i,s in enumerate(starts().values()):
        for key in DESIGN['seeds']:
            base.append(dict(s,key=key,lead=60,horizon=600,source=TASK['prompt'],key_offset=32,queries=108))
    entries={}
    for block in (1,2):
        for e in base if block==1 else reversed(base):
            name=f"{e['arm']}-{e['mode']}-b{block}-s{e['key']}"
            entries[name]=dict(e,block=block,session=name,receipts=f'receipts/{name}.jsonl')
    assert len(entries)==DESIGN['paths']==160
    return entries


def copy_parent(out):
    source=PACKET/DESIGN['parent']
    assert sha(source)==DESIGN['parent_sha256']
    assert sha(source.with_name('verification.json'))==DESIGN['parent_verification_sha256']
    root=out/'parent';root.mkdir()
    with tarfile.open(source) as archive:
        names={'clearance.json','qualification.json','runtime.json','camera_inputs.json','audit/official_rows.json'}
        for member in archive.getmembers():
            if member.isfile() and (member.name in names or member.name.startswith(('donors/','preparation/','frames/'))):
                target=root/member.name
                assert target.resolve().is_relative_to(root.resolve())
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_bytes(archive.extractfile(member).read())
    official=read(PACKET/'drawer/heldout_4_5_source.json')
    assert sha(root/'donors/official-drawer.pruned_init')==official['sha256']
    assert read(root/'audit/official_rows.json')['selected_rows']==[4,5]


def collect(out):
    from run_atomic import SIM_PYTHON, utc
    from run_stove_layouts import initialize_study
    from run_stove_pose import policy_block
    with tarfile.open(PACKET/DESIGN['parent']) as archive:
        previous=json.load(archive.extractfile('runtime.json'))
    names=[*previous['sources'],DESIGN_FILE,SCRIPT,'drawer_basic_control_sim.py','drawer_basic_control.sh']
    initialize_study(out,DESIGN,names,key_count=152)
    (out/'audit').mkdir()
    write_json(out/'audit/environment.json',dict(cuda_runtime=version('nvidia-cuda-runtime-cu12'),
        docker=json.loads(os.environ['REVISION_DOCKER_INFO']),endpoint=os.environ['REVISION_DOCKER_ENDPOINT']))
    assert read(out/'audit/environment.json')['endpoint']=='unix:///var/run/docker.sock'
    copy_parent(out)
    current=read(out/'runtime.json')
    assert all(current[k]==previous[k] for k in ('image','checkpoint','simulator','commits','policy_python','jax'))
    sim=[SIM_PYTHON,str(PACKET/'drawer_basic_control_sim.py'),str(out)]
    subprocess.run([*sim,'prepare'],check=True)
    if read(out/'qualification.json')['eligible'] != DESIGN['states']:
        print('Preparation failed; no policy inference scheduled',flush=True)
        return
    preflight=out.parent/'preflight-evidence'
    if preflight.is_dir():
        shutil.copytree(preflight,out/'audit/preflight_failure')
        checks={}
        for s in starts().values():
            filename=f"{s['arm']}-{s['mode']}-60.json"
            old,new=read(preflight/'preparation'/filename),read(out/'preparation'/filename)
            fields=('common','donor_physics','actions','rows','start','handoff','geometry','stationary')
            assert all(old[k]==new[k] for k in fields)
            assert old['first']['physics']==new['first']['physics']
            checks[filename]=new['first']['physics']
        write_json(out/'audit/preflight_correction.json',dict(physical_starts_unchanged=checks,upper_inference_before_correction=0))
    subprocess.run([*sim,'restore-all'],check=True)
    entries=sessions();write_json(out/'sessions.json',entries)
    loads=[]
    for block in (1,2):
        cache=Path('/tmp/drawer-basic-control-jit')/str(block)
        assert not cache.exists()
        os.environ['JAX_COMPILATION_CACHE_DIR']=str(cache)
        loads.append(dict(block=block,cache=str(cache),empty_before_load=True,started=utc()))
        subset=[e for e in entries.values() if e['block']==block]
        policy_block(out,[SIM_PYTHON,str(PACKET/SCRIPT),str(out)],subset,f'block-{block}',f'policy-{block}.log',workers=6)
        loads[-1]['closed']=utc();write_json(out/'loads.json',loads)
        print('Completed model load',block,'paths',len(subset),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('folder',type=Path)
    ap.add_argument('stage',choices=('collect','run','replay'));ap.add_argument('item',nargs='?');a=ap.parse_args()
    if a.stage=='collect':collect(a.folder)
    else:
        from drawer_basic_control_sim import run_path
        result=run_path(a.folder,read(a.folder/'sessions.json')[a.item],a.stage=='replay')
        if result is not None:print(json.dumps(result),flush=True)
