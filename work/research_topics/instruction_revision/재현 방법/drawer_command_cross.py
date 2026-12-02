"""Frozen-command physical counterfactuals on qualified drawer layouts 4 and 5."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from datetime import datetime, timezone
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tarfile

from drawer_basic_control import sessions as closed_sessions
from drawer_heldout_timing import sessions as open_sessions
from inside import write_json
from verify_atomic import PACKET, read
from verify_stove import sha
from verify_stove_layouts import check_freeze, digest

DESIGN_FILE='drawer/drawer_command_cross.json'
DESIGN=read(PACKET/DESIGN_FILE)
NEW_SOURCES=(DESIGN_FILE,'drawer_command_cross.py','drawer_command_cross_score.py',
             'drawer_command_cross_report.py','drawer_command_cross.sh','plot_drawer_command_cross.py')


def utc():return datetime.now(timezone.utc).isoformat()


def sessions():
    result={}
    for source,entries in (('closed',closed_sessions()),('open',open_sessions())):
        for name,e in entries.items():
            if source=='closed' and e['group']!='prepared':continue
            if source=='open' and e['view']!='self':continue
            target='open' if source=='closed' else 'closed'
            key=source+'-to-'+target+'--'+name
            result[key]=dict(e,source_scene=source,target_scene=target,source_session=name,
                             position=e['mode'].split('-')[0],cross_session=key)
    assert len(result)==DESIGN['cross_paths']==256
    return result


def inputs(out):
    """Materialize immutable inputs for execution; they are not duplicated in the release."""
    root=out/'inputs'
    for kind,spec in DESIGN['sources'].items():
        folder=PACKET/spec['folder']
        assert all(sha(folder/n)==h for n,h in spec['sha256'].items())
        selected={e['source_session'] for e in sessions().values() if e['source_scene']==kind}
        target=root/kind
        if target.exists():continue
        target.mkdir(parents=True)
        for block in ('model-1.tar.xz','model-2.tar.xz'):
            with tarfile.open(folder/block,'r|xz') as archive:
                for item in archive:
                    n=Path(item.name)
                    assert item.isfile() and not n.is_absolute() and '..' not in n.parts
                    keep=(n.parts[0] in ('sources','preparation','donors','parent','frames') or
                          (n.parts[0] in ('paths','receipts') and n.stem in selected) or
                          n.as_posix() in ('runtime.json','sessions.json','rng.json','qualification.json','clearance.json','camera_inputs.json'))
                    if not keep:continue
                    dest=target/n;dest.parent.mkdir(parents=True,exist_ok=True)
                    with dest.open('xb') as dst,archive.extractfile(item) as src:shutil.copyfileobj(src,dst)
        shutil.copyfile(folder/'verification.json',target/'verification.json')
    return root


def source_files(out):
    names=set(NEW_SOURCES)
    for kind in DESIGN['sources']:
        r=read(out/'inputs'/kind/'runtime.json')
        for n,h in r['sources'].items():
            assert sha(PACKET/n)==sha(out/'inputs'/kind/'sources'/n)==h,n
            names.add(n)
    return {n:sha(PACKET/n) for n in sorted(names)}


def preparation(out,kind,arm,position):
    mode=position+('-closed' if kind=='closed' else '-bottom')
    return read(out/'inputs'/kind/'preparation'/f'{arm}-{mode}-60.json')


def matched_starts(out):
    from drawer_heldout_gate_verify import hold_metrics
    from drawer_heldout_starts import LAYOUT
    result={}
    for arm,layout in LAYOUT.items():
        for position in DESIGN['positions']:
            a,b=(preparation(out,k,arm,position) for k in ('closed','open'))
            assert all(a[k]==b[k] for k in ('common','donor_physics','start','rows','actions','geometry'))
            assert a['branch']['before']==b['branch']['before']
            assert a['handoff']['tool']==b['handoff']['tool'] and a['handoff']['objects']==b['handoff']['objects']
            assert a['first']['state']==b['first']['state']
            left,right=a['branch']['after'],b['branch']['after'];index=1+a['geometry']['slides']['bottom']['qpos']
            assert {k:v for k,v in left.items() if k!='integration_state'}=={k:v for k,v in right.items() if k!='integration_state'}
            assert [i for i,(x,y) in enumerate(zip(left['integration_state'],right['integration_state'],strict=True)) if x!=y]==[index]
            assert left['integration_state'][index]==0 and -.161<right['integration_state'][index]<-.159
            for kind,t in (('closed',a),('open',b)):
                assert digest(t['branch']['after'])==t['first']['physics']
                assert t['native_controller_restored'] and not t['handoff']['robot_contacts'] and not t['branch']['slide_contacts']
                contacts=t['contacts_at_start'];assert not contacts['obstructions'] and len(contacts['supported'])==2
                assert not any(t['handoff']['upper'][k] for k in ('bowl_in','middle_in','bottom_in'))
                hold=hold_metrics(t);assert hold['passed'] and hold['maximum']['object_mm']<=.01 and hold['maximum']['drawer_mm']<=.01
            result[arm+'/'+position]=dict(layout=layout,changed_index=index,opening_m=-right['integration_state'][index],
                closed_physics=a['first']['physics'],open_physics=b['first']['physics'],shared_proprioception=a['first']['state'])
    assert len(result)==8
    return result


@contextmanager
def restored(out,kind,arm,position):
    from atomic_control import capture_state
    from drawer_basic_control_sim import prepare as closed_prepare,restore as closed_restore
    from drawer_heldout_starts import environment,restore,branch
    from drawer_location_sim import LocationCabinet
    from drawer_sim import observe,state_hash
    from verify_middle_aperture import TASK
    ref=preparation(out,kind,arm,position);src=out/'inputs'/kind;env=environment(arm)
    try:
        scene=LocationCabinet(env);robot=env.robots[0]
        native,config,dim=robot.controller,robot.controller_config,env.env.action_dim
        common=(closed_restore if kind=='closed' else restore)(env,scene,arm,src)
        assert common==ref['common'] and state_hash(capture_state(env))==ref['donor_physics']
        prep=closed_prepare(env,scene,common,position+'-closed',60,out=src,arm=arm) if kind=='closed' else branch(
            env,scene,common,position+'-bottom',60,corrections=read(src/'clearance.json')['arrangements'][arm])
        assert all(v==ref[k] for k,v in prep.items()) and scene.read()==ref['handoff'] and scene.geometry==ref['geometry']
        assert native is robot.controller and config==robot.controller_config and dim==env.env.action_dim
        _,first=observe(env,None,False,TASK['prompt'])
        assert (first['physics'],first['state'])==(ref['first']['physics'],ref['first']['state'])
        yield env,scene,ref,first
    finally:env.close()


def start_check(out,key):
    from drawer_gripper_position_starts import contact_snapshot
    from middle_aperture_sim import stationary_probe
    from OpenGL import GL
    kind,arm,position=key.split('/')
    with restored(out,kind,arm,position) as (env,scene,ref,first):
        contacts=contact_snapshot(env,scene);assert contacts==ref['contacts_at_start']
        assert stationary_probe(env,scene)==ref['stationary']
        renderer=GL.glGetString(GL.GL_RENDERER).decode();assert 'NVIDIA' in renderer
        return dict(physics=first['physics'],first_rgb_changed=first['live']!=ref['first']['live'],
                    native_controller=True,stationary_controls=20,renderer=renderer)


def one(out,key):
    from atomic_control import capture_state
    from drawer_sim import state_hash
    e=sessions()[key];source=read(out/'inputs'/e['source_scene']/'paths'/(e['source_session']+'.json'))
    commands=[r['action'] for r in source['rows']];assert len(commands)==540
    result=dict(entry=e,commands_sha256=digest(commands),policy_calls=0)
    for kind in (e['source_scene'],e['target_scene']):
        native=kind==e['source_scene']
        with restored(out,kind,e['arm'],e['position']) as (env,scene,ref,first):
            rows,physics=[],[]
            for i,cmd in enumerate(commands):
                if i%5==0:
                    h=state_hash(capture_state(env));physics.append(h)
                    if native:assert h==source['queries'][i//5]['physics'],(key,i,'source physics')
                env.step(cmd);row=dict(action=cmd,**scene.policy_row());rows.append(row)
                if native:assert row==source['rows'][i],(key,i,'source row')
            final=state_hash(capture_state(env))
            if native:assert final==source['final_physics']
            data=dict(handoff=first['physics'],final_physics=final,query_physics=physics,
                      first_rgb_changed=first['live']!=ref['first']['live'],rows_sha256=digest(rows),controls=540)
            if not native:data['rows']=rows
            result['native' if native else 'cross']=data
    return result


def child(out,stage,key):
    proc=subprocess.run([sys.executable,str(PACKET/'drawer_command_cross.py'),str(out),stage,key],
                        capture_output=True,text=True,timeout=360)
    log=proc.stdout+proc.stderr
    if log:
        folder=out/'logs';folder.mkdir(exist_ok=True)
        dest=folder/(digest(log)+'.log')
        try:dest.write_text(log) if not dest.exists() else None
        except FileExistsError:pass
    if proc.returncode:raise RuntimeError(key+'\n'+log[-5000:])
    return json.loads(proc.stdout.strip().splitlines()[-1])


def prepare_all(out):
    from drawer_heldout_starts import LAYOUT
    keys=[f'{kind}/{arm}/{pos}' for kind in ('closed','open') for arm in LAYOUT for pos in DESIGN['positions']]
    with ThreadPoolExecutor(max_workers=4) as pool:
        return dict(pool.map(lambda k:(k,child(out,'start',k)),keys))


def run_all(out,repeat=False):
    keys=list(sessions());keys=keys[::-1] if repeat else keys
    result=dict(started=utc(),order=keys,policy_calls=0,runs={})
    def task(key):return key,child(out,'repeat' if repeat else 'path',key)
    with ThreadPoolExecutor(max_workers=6) as pool:
        for i,(key,value) in enumerate(pool.map(task,keys),1):
            result['runs'][key]=value
            if i%32==0:print(('Repeated' if repeat else 'Recorded'),i,'/ 256 crossovers plus source controls',flush=True)
    result['closed']=utc()
    return result


def initialize(out):
    assert Path('/.dockerenv').exists() and not out.exists()
    out.mkdir();inputs(out);check_freeze(PACKET)
    write_json(out/'input_files.json',{p.relative_to(out/'inputs').as_posix():sha(p) for p in sorted((out/'inputs').rglob('*')) if p.is_file()})
    sources=source_files(out)
    for n in sources:
        dest=out/'sources'/n;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(PACKET/n,dest)
    policy='/opt/resteer/third_party/openpi/.venv/bin/python'
    code="import json,platform;from importlib.metadata import version;from inside import artifacts;print(json.dumps(dict(files=artifacts(False)['files'],python=platform.python_version(),jax=version('jax'),cuda=version('nvidia-cuda-runtime-cu12'))))"
    model=json.loads(subprocess.check_output([policy,'-c',code],text=True))
    old=read(out/'inputs/closed/runtime.json')
    assert model['files']==old['checkpoint'] and digest(model['files'])==DESIGN['checkpoint_manifest_sha256']
    commits={n:subprocess.check_output(['git','-C',p,'rev-parse','HEAD'],text=True).strip()
             for n,p in (('resteer','/opt/resteer'),('openpi','/opt/resteer/third_party/openpi'))}
    simulator=dict(python=platform.python_version(),mujoco=version('mujoco'),robosuite=version('robosuite'))
    assert commits==old['commits'] and simulator==old['simulator']
    assert os.environ['REVISION_IMAGE_ID']==DESIGN['image']==old['image']
    assert os.environ['REVISION_DOCKER_ENDPOINT']=='unix:///var/run/docker.sock'
    runtime=dict(started=utc(),image=DESIGN['image'],endpoint=os.environ['REVISION_DOCKER_ENDPOINT'],
        docker=json.loads(os.environ['REVISION_DOCKER_INFO']),sources=sources,checkpoint=model,commits=commits,simulator=simulator,
        gpu=subprocess.check_output(['nvidia-smi','--query-gpu=name,driver_version,memory.total','--format=csv,noheader'],text=True).strip())
    write_json(out/'runtime.json',runtime);write_json(out/'design.json',DESIGN);write_json(out/'sessions.json',sessions())
    write_json(out/'matched_starts.json',matched_starts(out))
    write_json(out/'preparation.json',prepare_all(out));(out/'paths').mkdir()


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('folder',type=Path)
    ap.add_argument('stage',choices=('collect','start','path','repeat','repeat-all'));ap.add_argument('item',nargs='?');a=ap.parse_args()
    if a.stage=='collect':
        initialize(a.folder);write_json(a.folder/'raw_run.json',run_all(a.folder))
    elif a.stage=='start':print(json.dumps(start_check(a.folder,a.item)))
    elif a.stage in ('path','repeat'):
        from drawer_sim import save
        value=one(a.folder,a.item);dest=a.folder/'paths'/(a.item+'.json')
        if a.stage=='path':save(dest,value)
        else:
            old=read(dest)
            for section in ('native','cross'):
                assert {k:v for k,v in old[section].items() if k!='first_rgb_changed'}=={k:v for k,v in value[section].items() if k!='first_rgb_changed'}
            assert value['entry']==old['entry'] and value['commands_sha256']==old['commands_sha256']
        print(json.dumps(dict(file_sha256=sha(dest),native_rgb_changed=value['native']['first_rgb_changed'],
                              cross_rgb_changed=value['cross']['first_rgb_changed'])))
    else:
        inputs(a.folder);write_json(Path(a.item),dict(run=run_all(a.folder,True),preparation=prepare_all(a.folder)))
