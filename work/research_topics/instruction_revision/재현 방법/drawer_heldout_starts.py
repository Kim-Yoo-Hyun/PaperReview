"""Build and qualify new-layout host/reference states without upper-task outcomes."""
import argparse
from collections import Counter
from contextlib import ExitStack
from functools import partial
from itertools import product
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys

from drawer_heldout_gate import DESIGN, environment as layout_env, sessions as donor_sessions
from inside import write_json
from verify_atomic import CAMERAS, PACKET, read
from verify_stove import sha

LAYOUT = {n:e['layout'] for n,e in donor_sessions().items()}
PAIR = {n: next(k for k,e in donor_sessions().items() if e['layout'] != LAYOUT[n]
               and e['key'] == donor_sessions()[n]['key']) for n in LAYOUT}
HOSTS = ('native-bottom', 'crossed-bottom')
MODES = (*HOSTS, 'native76-bottom', 'crossed76-bottom')
OBJECTS = ('akita_black_bowl_1_main', 'plate_1_main')


def alternate(mode):
    return mode.replace('-bottom', '76-bottom')


def environment(arm):
    return layout_env(LAYOUT[arm])


def restore(env, scene, arm, out):
    from atomic_control import capture_state
    from drawer_sim import state_hash
    from stove_pose_sim import posture
    tape = read(out / 'donors/paths' / (arm + '.json'))
    common = posture(env)
    assert common == tape['common'] and scene.read() == tape['initial']
    assert scene.geometry == tape['geometry'] and state_hash(capture_state(env)) == tape['initial_physics']
    for row in tape['rows']:
        env.step(row['action'])
        assert dict(action=row['action'], **scene.read()) == row
    assert state_hash(capture_state(env)) == tape['final_physics']
    return common


def branch(env, scene, common, mode, length, *, corrections):
    from drawer_gripper_position_starts import branch as native_branch
    return native_branch(env, scene, common, mode, length, corrections=corrections)


def settings(out):
    import numpy as np
    from drawer_gripper_position_starts import joint_target
    originals = {a:read(out / 'donors/preparation' / (a + '.json')) for a in LAYOUT}
    arrangements = {}
    for arm in LAYOUT:
        own, other = originals[arm], originals[PAIR[arm]]
        delta = np.subtract(other['handoff']['tool']['xyz'], own['handoff']['tool']['xyz'])
        env = environment(arm)
        try:
            cross = joint_target(env, own['common']['joints'], delta)
        finally:
            env.close()
        arrangements[arm] = {pos + suffix: dict(width_m=width, shift_xy_m=[0.,0.], joint_target=joints,
                                                target_xyz=target, requested_delta_m=shift)
            for pos,joints,target,shift in (
                ('native',own['common']['joints'],own['handoff']['tool']['xyz'],[0.,0.,0.]),
                ('crossed',cross,other['handoff']['tool']['xyz'],delta.tolist()))
            for suffix,width in (('',own['width_m']),('76',DESIGN['camera_width_m']))}
    return arrangements


def select_shift(out, layout, arrangements):
    import numpy as np
    from drawer_location_clearance import Probe
    from drawer_location_sim import LocationCabinet
    from stove_pose_sim import prepare

    with ExitStack() as stack:
        probes = []
        for arm in LAYOUT:
            if LAYOUT[arm] != layout:
                continue
            for pos in ('native','crossed'):
                env = environment(arm)
                stack.callback(env.close)
                scene = LocationCabinet(env)
                common = restore(env, scene, arm, out)
                prepare(env, scene, {**common, 'joints':arrangements[arm][pos]['joint_target']}, 'pose', 60)
                p = Probe.__new__(Probe)
                p.env, p.scene = env, scene
                data, model = env.sim.data, env.sim.model
                p.qpos, p.qvel, p.warm = data.qpos.copy(), data.qvel.copy(), data.qacc_warmstart.copy()
                p.width = arrangements[arm][pos]['width_m']
                p.table = model.geom_name2id('table_collision')
                p.objects = {int(i):name for name in OBJECTS
                             for i in np.flatnonzero(model.geom_bodyid == model.body_name2id(name))}
                probes.append((arm + '/' + pos, p))
        p = probes[0][1]
        p.sample('bottom', 0., [0.,0.])
        closed = p.scene.policy_row()['bottom_xyz'][:2]
        p.sample('bottom', p.width, [0.,0.])
        opened = p.scene.policy_row()['bottom_xyz'][:2]
        outward = np.subtract(opened, closed)
        outward /= np.linalg.norm(outward)
        right = np.array([outward[1],-outward[0]])
        directions = [v/np.linalg.norm(v) for v in (outward,right,-right,outward+right,outward-right,
                                                   -outward,-outward+right,-outward-right)]
        def examine(shift, only=None):
            checks = {}
            for label, p in probes:
                for width in (p.width, DESIGN['camera_width_m']):
                    r = p.sample('bottom', width, shift)
                    if only is None:
                        valid = r['clear']
                    else:
                        collisions = [pair.split(' / ') for pair in r['contacts']]
                        valid = only in r['supported'] and not any(only in pair and set(pair) != set(OBJECTS) for pair in collisions)
                    checks[f'{label}/{width}'] = dict(valid=valid, **r)
            return dict(passed=all(v['valid'] for v in checks.values()), checks=checks)
        original = examine([0.,0.])
        common, independent, joint = [], {}, []
        if original['passed']:
            return dict(shift=[0.,0.], original=original, common=common, independent=independent, joint=joint)
        for mm in range(5,151,5):
            for index, vec in enumerate(directions):
                values = [(vec*d/1000).tolist() for d in (mm, mm-2)]
                checks = [examine(v) for v in values]
                passed = all(r['passed'] for r in checks)
                common.append(dict(mm=mm, direction=index, passed=passed,
                                   failures=[{k:v for k,v in r['checks'].items() if not v['valid']} for r in checks]))
                if passed:
                    return dict(shift=values[0], original=original, common=common, independent=independent, joint=joint)
        candidates = {}
        for name in OBJECTS:
            candidates[name], independent[name] = [], []
            for mm in range(0,151,5):
                for index, vec in enumerate(directions if mm else directions[:1]):
                    values = [(vec*d/1000).tolist() for d in (mm,max(0,mm-2))]
                    checks = [examine({n:(v if n == name else [0.,0.]) for n in OBJECTS}, only=name) for v in values]
                    passed = all(r['passed'] for r in checks)
                    independent[name].append(dict(mm=mm,direction=index,passed=passed))
                    if passed:
                        candidates[name].append((mm,index,*values))
        def rank(pair):
            a,b = pair
            return max(a[0],b[0]), a[0]**2+b[0]**2, a[:2], b[:2]
        for pair in sorted(product(*(candidates[n] for n in OBJECTS)), key=rank):
            passed = all(examine(dict(zip(OBJECTS, positions)))['passed'] for positions in product(*(v[2:] for v in pair)))
            joint.append(dict(grid_choice={n:v[:2] for n,v in zip(OBJECTS,pair)}, passed=passed))
            if passed:
                return dict(shift={n:v[2] for n,v in zip(OBJECTS,pair)}, original=original,
                            common=common, independent=independent, joint=joint)
        return dict(shift=None, original=original, common=common, independent=independent, joint=joint)


def record(out, arm, mode):
    from atomic_control import capture_state
    from drawer_location_sim import LocationCabinet
    from drawer_sim import state_hash
    from drawer_view_window_layout3 import reference_observation
    from middle_aperture_sim import stationary_probe
    from verify_middle_aperture import TASK
    from OpenGL import GL
    env = environment(arm)
    try:
        scene = LocationCabinet(env)
        common = restore(env, scene, arm, out)
        donor = state_hash(capture_state(env))
        native, config, dim = env.robots[0].controller, env.robots[0].controller_config, env.env.action_dim
        tape = branch(env, scene, common, mode, 60,
                      corrections=read(out / 'clearance.json')['arrangements'][arm])
        restored = native is env.robots[0].controller and config == env.robots[0].controller_config and dim == env.env.action_dim
        _, first = reference_observation(env,out,False,TASK['prompt'])
        tape.update(arm=arm,mode=mode,length=60,common=common,donor_physics=donor,first=first,
                    handoff=scene.read(), geometry=scene.geometry,
                    native_controller_restored=restored, renderer=GL.glGetString(GL.GL_RENDERER).decode(),
                    stationary=stationary_probe(env,scene))
        return tape
    finally:
        env.close()


def validate(out):
    import numpy as np
    from drawer_gripper_position_starts import finger_gap
    from drawer_heldout_gate_verify import hold_metrics
    from verify_stove_pose import angle
    from verify_drawer import pixels
    limits = read(PACKET / 'drawer/drawer_gripper_position.json')['limits']
    arrangements = read(out / 'clearance.json')['arrangements']
    starts, images, geometries = {}, {}, {}
    for arm in LAYOUT:
        original = read(out / 'donors/preparation' / (arm + '.json'))
        tapes = {m: read(out / 'preparation' / f'{arm}-{m}-60.json') for m in MODES}
        starts[arm], images[arm] = {}, {}
        for mode,t in tapes.items():
            setting = arrangements[arm][mode.split('-')[0]]
            h, first, branch_state = t['handoff'],t['first'],t['branch']
            assert t['common'] == original['common'] and t['donor_physics'] == original['donor_physics']
            assert len(t['rows']) == len(t['actions']) == 60 and all(a[-1] == -1. for a in t['actions'])
            assert t['actions'][:8] == original['actions'][:8]
            if mode.startswith('native'):
                assert t['rows'] == original['rows'] and t['actions'] == original['actions']
                assert sha(PACKET / DESIGN['starts_file']) == DESIGN['starts_sha256']
            own = original['handoff']['tool']
            shifts = setting['shift_xy_m']
            errors = dict(target_mm=1000*math.dist(h['tool']['xyz'],setting['target_xyz']),
                orientation_deg=angle(h['tool']['quat'],own['quat']),
                finger_gap_mm=1000*abs(finger_gap(h['tool'])-finger_gap(own)),
                joint_speed_rad_s=max(map(abs,h['tool']['velocity'])))
            target_objects = dict(original['handoff']['objects'])
            for name in OBJECTS:
                shift = shifts[name] if isinstance(shifts,dict) else shifts
                value = target_objects[name]
                target_objects[name] = [value[0]+shift[0],value[1]+shift[1],*value[2:]]
            errors['object_mm'] = 1000*max(math.dist(v[:3],h['objects'][n][:3]) for n,v in target_objects.items())
            target_joints = [original['handoff']['upper']['joints'][0],0.,-setting['width_m']]
            errors['drawer_mm'] = 1000*max(abs(a-b) for a,b in zip(h['upper']['joints'],target_joints))
            hold = hold_metrics(t)
            contacts = t['contacts_at_start']
            checks = dict(tolerances=all(v <= limits[k] for k,v in errors.items()),
                contact_free=not contacts['obstructions'] and not h['robot_contacts'] and not branch_state['slide_contacts'],
                supported=set(contacts['supported']) == set(OBJECTS),
                clear_tail=all(not r['robot_contacts'] for r in t['rows'][-5:]),
                empty=not any(h['upper'][k] for k in ('bowl_in','middle_in','bottom_in')),
                native_controller=t['native_controller_restored'],
                stationary=hold['passed'] and hold['maximum']['object_mm'] < .01 and hold['maximum']['drawer_mm'] < .01)
            assert first['state'][:3] == h['tool']['xyz'] and first['state'][-2:] == h['tool']['fingers']
            pair = tuple(first['live'][c] for c in CAMERAS)
            samples = Counter(tuple(v) for v in first['reference_samples'])
            assert sum(samples.values()) == 9 and samples[pair] > 4
            for s in samples:
                for signature in s:
                    pixels(out,signature)
            assert 'NVIDIA' in t['renderer']
            images[arm][mode] = first['live']
            if str(LAYOUT[arm]) in geometries:
                assert geometries[str(LAYOUT[arm])] == t['geometry']
            geometries[str(LAYOUT[arm])] = t['geometry']
            starts[arm][mode] = dict(checks=checks,eligible=all(checks.values()),
                failures=[k for k,v in checks.items() if not v],errors=errors,stationary=hold,
                contacts=contacts,physics=first['physics'],width_m=setting['width_m'],
                requested_delta_m=setting['requested_delta_m'],
                achieved_delta_m=np.subtract(h['tool']['xyz'],own['xyz']).tolist())
        for host in HOSTS:
            a,b = tapes[host],tapes[alternate(host)]
            assert all(a[k] == b[k] for k in ('common','donor_physics','actions','rows'))
            assert all(a['handoff'][k] == b['handoff'][k] for k in ('tool','objects'))
            assert a['first']['state'] == b['first']['state']
            before,after = a['branch']['after'],b['branch']['after']
            expected = json.loads(json.dumps(before))
            index = 1 + a['geometry']['slides']['bottom']['qpos']
            expected['integration_state'][index] = -DESIGN['camera_width_m']
            assert expected == after
    eligible = sum(v['eligible'] for modes in starts.values() for v in modes.values())
    return dict(status='QUALIFIED' if eligible == 16 else 'SCENE_PREPARATION_FAILED',eligible=eligible,
                assigned=16,starts=starts,geometry=geometries),dict(images=images)


def prepare(out, donors):
    from drawer_heldout_gate_verify import score
    gate = score(donors)
    assert gate['eligible'] == 4
    out.mkdir()
    for name in ('preparation','frames','logs'):
        (out/name).mkdir()
    shutil.copytree(donors,out/'donors')
    sources = {n:sha(PACKET/n) for n in ('drawer_heldout_starts.py','drawer_heldout_gate_verify.py')}
    write_json(out/'source_manifest.json',sources)
    arrangements = settings(out)
    choices = {str(l):select_shift(out,l,arrangements) for l in DESIGN['layouts']}
    if any(v['shift'] is None for v in choices.values()):
        write_json(out/'clearance.json',dict(arrangements=arrangements,choices=choices))
        write_json(out/'qualification.json',dict(status='NO_GEOMETRY_SOLUTION',eligible=0,assigned=16))
        return
    for arm,modes in arrangements.items():
        for setting in modes.values():
            setting['shift_xy_m'] = choices[str(LAYOUT[arm])]['shift']
    write_json(out/'clearance.json',dict(arrangements=arrangements,choices=choices))
    for arm in LAYOUT:
        for mode in MODES:
            subprocess.run([sys.executable,str(PACKET/'drawer_heldout_starts.py'),str(out),'record',arm,mode],check=True)
    qualification,bank = validate(out)
    write_json(out/'qualification.json',qualification)
    write_json(out/'camera_inputs.json',bank)
    print(qualification['status'],qualification['eligible'],'/',qualification['assigned'],flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('folder',type=Path)
    ap.add_argument('stage',choices=('prepare','record','verify'))
    ap.add_argument('item',nargs='?')
    ap.add_argument('mode',nargs='?')
    a=ap.parse_args()
    if a.stage == 'prepare':
        prepare(a.folder,Path(a.item))
    elif a.stage == 'record':
        t=record(a.folder,a.item,a.mode)
        write_json(a.folder/'preparation'/f'{a.item}-{a.mode}-60.json',t)
        print('Recorded',a.item,a.mode,flush=True)
    else:
        assert read(a.folder/'source_manifest.json') == {n:sha(PACKET/n) for n in read(a.folder/'source_manifest.json')}
        qual,bank=validate(a.folder)
        assert qual == read(a.folder/'qualification.json') and bank == read(a.folder/'camera_inputs.json')
        print(qual['status'],qual['eligible'],'/',qual['assigned'])
