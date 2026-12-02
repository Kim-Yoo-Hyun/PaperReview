"""Prepare and physically reconstruct original and closed-drawer control starts."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import partial
import json
import math
from pathlib import Path
import subprocess
import sys

from drawer_basic_control import DESIGN, starts
from inside import write_json
from verify_atomic import CAMERAS, PACKET, read


def environment(arm):
    from drawer_heldout_gate import environment as original
    from drawer_heldout_starts import LAYOUT
    return original(int(arm.split('-')[-1]) if arm.startswith('original-') else LAYOUT[arm])


def restore(env,scene,arm,out):
    from drawer_heldout_starts import restore as opening
    from stove_pose_sim import posture
    return posture(env) if arm.startswith('original-') else opening(env,scene,arm,out/'parent')


def prepare(env,scene,common,mode,length,*,out,arm):
    from drawer_heldout_starts import branch
    from stove_pose_sim import prepare as hold
    assert length==60
    if mode=='original':
        return hold(env,scene,common,'wait',length)
    assert mode in ('native-closed','crossed-closed')
    corrections=read(out/'parent/clearance.json')['arrangements'][arm]
    for setting in corrections.values():setting['width_m']=0.
    return branch(env,scene,common,mode.replace('-closed','-bottom'),length,corrections=corrections)


def record(out,s):
    import numpy as np
    from atomic_control import capture_state
    from drawer_location_sim import LocationCabinet
    from drawer_sim import state_hash
    from drawer_gripper_position_starts import contact_snapshot
    from drawer_view_window_layout3 import reference_observation
    from middle_aperture_sim import stationary_probe
    from verify_middle_aperture import TASK
    from OpenGL import GL
    arm,mode=s['arm'],s['mode'];env=environment(arm)
    try:
        scene=LocationCabinet(env);common=restore(env,scene,arm,out)
        donor=state_hash(capture_state(env))
        robot=env.robots[0];native,config,dim=robot.controller,robot.controller_config,env.env.action_dim
        tape=prepare(env,scene,common,mode,60,out=out,arm=arm)
        _,first=reference_observation(env,out,False,TASK['prompt'])
        finger_limits=[env.sim.model.jnt_range[np.flatnonzero(env.sim.model.jnt_qposadr==i)[0]].tolist()
                       for i in robot._ref_gripper_joint_pos_indexes]
        assert finger_limits==[[0.,.04],[-.04,0.]]
        tape.update(arm=arm,mode=mode,length=60,common=common,donor_physics=donor,finger_joint_limits=finger_limits,
            handoff=scene.read(),first=first,geometry=scene.geometry,contacts_at_start=contact_snapshot(env,scene),
            native_controller_restored=(native is robot.controller and config==robot.controller_config and dim==env.env.action_dim),
            renderer=GL.glGetString(GL.GL_RENDERER).decode(),stationary=stationary_probe(env,scene))
        return tape
    finally:env.close()


def validate(out):
    from drawer_heldout_gate_verify import hold_metrics
    from drawer_gripper_position_starts import finger_gap
    from verify_drawer import pixels
    from verify_stove_pose import angle
    limits=read(PACKET/'drawer/drawer_gripper_position.json')['limits']
    results,geometry={},{}
    for name,s in starts().items():
        arm,mode=s['arm'],s['mode'];t=read(out/'preparation'/f'{arm}-{mode}-60.json')
        h=t['handoff'];assert t['arm']==arm and t['mode']==mode and t['length']==60
        assert len(t['rows'])==len(t['actions'])==60 and all(a[-1]==-1. for a in t['actions'])
        assert t['first']['state'][:3]==h['tool']['xyz'] and t['first']['state'][-2:]==h['tool']['fingers']
        if s['group']=='original':
            expected=t['start'];target=expected['tool']['xyz'];orientation=expected['tool']['quat']
            assert t['common']==expected['tool'] and 'branch' not in t
            assert t['finger_joint_limits']==[[0.,.04],[-.04,0.]]
            target_gap=t['finger_joint_limits'][0][1]-t['finger_joint_limits'][1][0]
        else:
            old=read(out/'parent/preparation'/f"{arm}-{mode.replace('-closed','-bottom')}-60.json")
            assert all(t[k]==old[k] for k in ('common','donor_physics','actions','rows','start'))
            assert t['branch']['before']==old['branch']['before']
            altered=json.loads(json.dumps(old['branch']['after']))
            altered['integration_state'][1+t['geometry']['slides']['bottom']['qpos']]=0.
            assert altered==t['branch']['after']
            expected=old['handoff'];target=expected['tool']['xyz'];orientation=expected['tool']['quat']
            assert h['tool']==expected['tool'] and h['objects']==expected['objects']
            target_gap=finger_gap(expected['tool'])
        object_errors={n:dict(position_mm=1000*math.dist(v[:3],h['objects'][n][:3]),
                             angle_deg=angle(v[3:],h['objects'][n][3:])) for n,v in expected['objects'].items()}
        errors=dict(target_mm=1000*math.dist(target,h['tool']['xyz']),orientation_deg=angle(orientation,h['tool']['quat']),
            finger_gap_mm=1000*abs(finger_gap(h['tool'])-target_gap),
            joint_speed_rad_s=max(map(abs,h['tool']['velocity'])),
            object_mm=max(v['position_mm'] for v in object_errors.values()),drawer_mm=1000*max(map(abs,h['upper']['joints'][1:])))
        contacts=t['contacts_at_start'];hold=hold_metrics(t)
        checks=dict(tolerances=all(v<=limits[k] for k,v in errors.items()),
            object_rotations=all(v['angle_deg']<1e-4 for v in object_errors.values()),
            supported=set(contacts['supported'])=={'akita_black_bowl_1_main','plate_1_main'},
            contact_free=not contacts['obstructions'] and not h['robot_contacts'],
            clear_tail=all(not r['robot_contacts'] for r in t['rows'][-5:]),
            empty=not any(h['upper'][k] for k in ('bowl_in','middle_in','bottom_in')),
            closed=not h['upper']['middle_open'] and not h['upper']['bottom_open'],
            native_controller=t['native_controller_restored'],
            stationary=hold['passed'] and hold['maximum']['object_mm']<=.01 and hold['maximum']['drawer_mm']<=.01)
        samples=Counter(tuple(v) for v in t['first']['reference_samples'])
        assert sum(samples.values())==9 and samples[tuple(t['first']['live'][c] for c in CAMERAS)]>4
        for signatures in samples:
            for signature in signatures:pixels(out,signature)
        assert 'NVIDIA' in t['renderer']
        if str(s['layout']) in geometry:assert geometry[str(s['layout'])]==t['geometry']
        geometry[str(s['layout'])]=t['geometry']
        results[name]=dict(eligible=all(checks.values()),checks=checks,failures=[k for k,v in checks.items() if not v],
            errors=errors,object_poses=object_errors,stationary=hold,contacts=contacts,physics=t['first']['physics'],renderer=t['renderer'])
    n=sum(v['eligible'] for v in results.values())
    return dict(assigned=10,eligible=n,status='QUALIFIED' if n==10 else 'PREPARATION_FAILED',starts=results,geometry=geometry)


def child(out,stage,item):
    p=subprocess.run([sys.executable,str(PACKET/'drawer_basic_control_sim.py'),str(out),stage,item],
        capture_output=True,text=True,timeout=360)
    if p.returncode:raise RuntimeError(item+'\n'+p.stderr[-3000:])
    return json.loads(p.stdout.strip().splitlines()[-1])


def restore_one(out,s):
    from atomic_control import capture_state
    from drawer_location_sim import LocationCabinet
    from drawer_sim import observe,state_hash
    from middle_aperture_sim import stationary_probe
    from verify_middle_aperture import TASK
    arm,mode=s['arm'],s['mode'];old=read(out/'preparation'/f'{arm}-{mode}-60.json')
    env=environment(arm)
    try:
        scene=LocationCabinet(env);common=restore(env,scene,arm,out)
        assert common==old['common'] and state_hash(capture_state(env))==old['donor_physics']
        tape=prepare(env,scene,common,mode,60,out=out,arm=arm)
        assert all(v==old[k] for k,v in tape.items()) and scene.read()==old['handoff']
        _,sample=observe(env,None,False,TASK['prompt'])
        assert (sample['physics'],sample['state'])==(old['first']['physics'],old['first']['state'])
        assert stationary_probe(env,scene)==old['stationary']
        return dict(physics=sample['physics'],first_rgb_changed=sample['live']!=old['first']['live'],
                    prefix_controls=s['prefix_controls'],lead=60,stationary_controls=20)
    finally:env.close()


def restore_all(out):
    with ThreadPoolExecutor(max_workers=4) as pool:
        report=dict(pool.map(lambda n:(n,child(out,'restore-one',n)),starts()))
    return report


def run_path(out,e,replay=False):
    from drawer_location_sim import LocationCabinet
    from stove_pose_sim import trajectory
    return trajectory(out,e,replay=replay,open_env=environment,restore_prefix=restore,
        prepare_fn=partial(prepare,out=out,arm=e['arm']),scene_type=LocationCabinet)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('folder',type=Path)
    ap.add_argument('stage',choices=('prepare','record','verify','restore-one','restore-all'));ap.add_argument('item',nargs='?');a=ap.parse_args()
    if a.stage=='record':
        s=starts()[a.item];t=record(a.folder,s)
        write_json(a.folder/'preparation'/f"{s['arm']}-{s['mode']}-60.json",t)
        print(json.dumps(dict(start=a.item,recorded=True)))
    elif a.stage=='prepare':
        for n in starts():child(a.folder,'record',n)
        q=validate(a.folder);write_json(a.folder/'qualification.json',q)
        print(q['status'],q['eligible'],'/ 10',flush=True)
    elif a.stage=='verify':
        q=validate(a.folder);assert q==read(a.folder/'qualification.json');print(q['status'],q['eligible'])
    elif a.stage=='restore-one':print(json.dumps(restore_one(a.folder,starts()[a.item])))
    else:
        report=restore_all(a.folder);write_json(a.folder/'audit/preparation_replay.json',report)
        print('Restored',len(report),'assigned starts',flush=True)
