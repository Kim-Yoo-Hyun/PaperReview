"""Audit live/restored rendering and contact cutoff in the new-layout wrist experiment."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

from drawer_heldout_starts import HOSTS, LAYOUT, alternate, branch, environment, restore
from drawer_wrist_timing import CAMERAS, CHANNELS, ROUTES, TimingViews
from inside import write_json
from verify_atomic import PACKET, read


def open_start(out, arm, mode):
    from atomic_control import capture_state
    from drawer_location_sim import LocationCabinet
    from drawer_sim import state_hash
    env=environment(arm)
    try:
        scene=LocationCabinet(env)
        common=restore(env,scene,arm,out)
        tape=branch(env,scene,common,mode,60,corrections=read(out/'clearance.json')['arrangements'][arm])
        ref=read(out/'preparation'/f'{arm}-{mode}-60.json')
        assert all(v == ref[k] for k,v in tape.items())
        assert scene.read() == ref['handoff'] and state_hash(capture_state(env)) == ref['first']['physics']
        return env,scene,ref
    except BaseException:
        env.close()
        raise


def start_one(out, arm, mode):
    from atomic_control import capture_state, digest
    from drawer_sim import observe,state_hash
    from verify_middle_aperture import TASK
    bank=read(out/'camera_inputs.json')['images']
    env,scene,ref=open_start(out,arm,mode)
    try:
        records={}
        for view,routes in ROUTES.items():
            for i,route in enumerate(routes):
                schedule=TimingViews(env,scene,host=bank[arm][mode],narrow=bank[arm][alternate(mode)],view=view)
                selected=CHANNELS[route]
                for attempt in range(1,9):
                    query,sample=observe(env,None,False,TASK['prompt'])
                    schedule.apply(i,query,sample,[])
                    expected={c:bank[arm][alternate(mode) if c in selected else mode][c] for c in CAMERAS}
                    if sample['live'] == bank[arm][mode] and sample['render']['sent'] == expected:
                        break
                else:
                    raise AssertionError((arm,mode,view,i,'unmatched start images'))
                assert sample['render']['selected'] == selected
                assert {c:digest(query[c]) for c in CAMERAS} == expected
                assert state_hash(capture_state(env)) == ref['first']['physics']
                records[f'{view}/{i}']=dict(selected=selected,attempts=attempt,physics=sample['physics'],
                                          native=sample['live'],sent=expected)
        return records
    finally:
        env.close()


def starts(out):
    report={}
    # Each restored environment owns one EGL lifetime. Old render references
    # must not survive into another environment in the same process.
    for arm in LAYOUT:
        for mode in HOSTS:
            p=subprocess.run([sys.executable,str(PACKET/'drawer_heldout_timing_audit.py'),str(out),
                              f'start/{arm}/{mode}'],capture_output=True,text=True,check=True)
            report[f'{arm}/{mode}']=json.loads(p.stdout.strip().splitlines()[-1])
    write_json(out/'start_checks.json',report)
    print('Restored all eight hosts and verified 160 scheduled start queries',flush=True)


def path_checks(out, entry):
    from atomic_control import capture_state,digest
    from drawer_sim import observe,state_hash
    from drawer_view_render import DrawerViews
    from verify_middle_aperture import TASK
    arm,mode=entry['arm'],entry['mode']
    env,scene,ref=open_start(out,arm,mode)
    try:
        tape=read(out/'paths'/(entry['session']+'.json'))
        wire=[json.loads(r) for r in (out/entry['receipts']).read_bytes().splitlines()]
        renderer=DrawerViews(env,'bottom')
        target_geoms=set().union(*(scene.geometry[n] for n in ('top','middle','bottom','bowl')))
        rows=[]
        for i in range(4):
            q=tape['queries'][i]
            touched=any(g in target_geoms for r in tape['rows'][:i*5] for _,g in r['gripper_pairs'])
            selected=CHANNELS[ROUTES[entry['view']][i]] if not touched else []
            assert selected == q['render']['selected']
            for attempt in range(1,9):
                query,sample=observe(env,None,False,TASK['prompt'])
                assert (sample['physics'],sample['state']) == (q['physics'],q['state'])
                imgs,desc=renderer.images(query,sample,scene.slides['bottom']['closed']-.076)
                delivered={c:digest((imgs if c in selected else query)[c]) for c in CAMERAS}
                wire_match=delivered == wire[i]['rgb_sha256']
                exact=wire_match and desc['self_rgb'] == q['live'] and (not selected or desc['sent'] == q['render']['narrow_rgb'])
                if exact:
                    break
            assert state_hash(capture_state(env)) == q['physics']
            if i >= 2:
                data,site=env.sim.data._data,env.robots[0].eef_site_id
                assert q['tool']['xyz_m'] == data.site_xpos[site].tolist()
                assert q['tool']['rotation'] == data.site_xmat[site].reshape(3,3).tolist()
            rows.append(dict(query=i,selected=selected,attempts=attempt,wire_match=wire_match,exact=exact,
                             physics=q['physics'],native=desc['self_rgb'],narrow=desc['sent'],delivered=delivered))
            if i < 3:
                for r in tape['rows'][i*5:i*5+5]:
                    env.step(r['action'])
                    assert scene.policy_row() == {k:v for k,v in r.items() if k != 'action'}
        # Use this path's first real target contact to exercise the actual cutoff.
        contact=next((i for i,r in enumerate(tape['rows']) if any(g in target_geoms for _,g in r['gripper_pairs'])),None)
        cutoff={}
        if contact is not None:
            for r in tape['rows'][15:contact+1]:
                env.step(r['action'])
                assert scene.policy_row() == {k:v for k,v in r.items() if k != 'action'}
            bank=read(out/'camera_inputs.json')['images'][arm]
            for view,routes in ROUTES.items():
                for i,route in enumerate(routes):
                    if i == 0 or not CHANNELS[route]:
                        continue
                    schedule=TimingViews(env,scene,host=bank[mode],narrow=bank[alternate(mode)],view=view)
                    query,sample=observe(env,None,False,TASK['prompt'])
                    before=sample['physics']
                    schedule.apply(i,query,sample,tape['rows'][:contact+1])
                    assert not sample['render']['selected'] and not sample['render']['exchange']
                    assert sample['render']['sent'] == sample['live']
                    assert state_hash(capture_state(env)) == before
                    cutoff[f'{view}/{i}']=dict(physics=before,selected=[],sent=sample['render']['sent'])
        return dict(queries=rows,contact_control=None if contact is None else contact+1,cutoff=cutoff)
    finally:
        env.close()


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path)
    ap.add_argument('item')
    a=ap.parse_args()
    if a.item=='starts':
        starts(a.folder)
    elif a.item.startswith('start/'):
        _,arm,mode=a.item.split('/')
        print(json.dumps(start_one(a.folder,arm,mode)),flush=True)
    else:
        print(json.dumps(path_checks(a.folder,read(a.folder/'sessions.json')[a.item])),flush=True)
