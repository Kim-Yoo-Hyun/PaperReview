"""Reconstruct all four camera queries and test routes before and after physical contact."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import subprocess
import sys
from zipfile import ZipFile

from drawer_camera_prefix import CAMERAS, CHANNELS, DESIGN, ROUTES, PrefixViews, parent
from inside import write_json
from verify_atomic import PACKET, read

ARCHIVE = PACKET / DESIGN['parent']
QUERIES = (0, 1, 2, 3)


def rerender_path(out, e):
    from atomic_control import capture_state, digest
    from drawer_location_sim import LocationCabinet
    from drawer_sim import observe, state_hash
    from drawer_view_render import DrawerViews
    from drawer_width import tape_for
    from middle_aperture_sim import environment, restore
    arm, mode = e['arm'], e['mode']
    env = environment(arm, layout=e['layout'])
    try:
        scene = LocationCabinet(env)
        common = restore(env, scene, arm, out, donors_file=parent.live_study(out,e['layout'])['donors'])
        parent.branch(env,scene,common,mode,parent.BASE['lead'],corrections=read(out/'clearance.json')['arrangements'][arm])
        prep = tape_for(out,arm,mode)
        assert scene.read() == prep['handoff'] and state_hash(capture_state(env)) == prep['first']['physics']
        tape = read(out/'paths'/(e['session']+'.json'))
        wire = [json.loads(r) for r in (out/e['receipts']).read_bytes().splitlines()]
        render = DrawerViews(env,'bottom')
        recorded = []
        target_geoms = set().union(*(scene.geometry[n] for n in ('top','middle','bottom','bowl')))
        for i in range(4):
            if i in QUERIES:
                q = tape['queries'][i]
                data = env.sim.data._data
                site = env.robots[0].eef_site_id
                if i >= 2:
                    assert q['tool']['xyz_m'] == data.site_xpos[site].tolist()
                    assert q['tool']['rotation'] == data.site_xmat[site].reshape(3,3).tolist()
                else:
                    assert 'tool' not in q
                touched = any(g in target_geoms for row in tape['rows'][:i*5] for _,g in row['gripper_pairs'])
                channels = CHANNELS[ROUTES[e['view']][i]] if not touched else []
                assert channels == q['render']['selected']
                for attempt in range(1,9):
                    query, sample = observe(env,None,False,parent.TASK['prompt'])
                    assert sample['state'] == q['state'] == wire[i]['proprioception'] and sample['physics'] == q['physics']
                    imgs, desc = render.images(query,sample,scene.slides['bottom']['closed']-DESIGN['camera_width_m'])
                    mixed = {c:digest((imgs if c in channels else query)[c]) for c in CAMERAS}
                    wire_ok = mixed == wire[i]['rgb_sha256']
                    exact = wire_ok and desc['self_rgb'] == q['live'] and (not channels or desc['sent'] == q['render']['narrow_rgb'])
                    if exact:
                        break
                assert state_hash(capture_state(env)) == q['physics']
                recorded.append(dict(query=i,selected=channels,attempts=attempt,wire_match=wire_ok,exact=exact,
                                     physics=q['physics'],native=desc['self_rgb'],narrow=desc['sent'],delivered=mixed))
            if i < 3:
                for row in tape['rows'][i*5:i*5+5]:
                    env.step(row['action'])
                    assert scene.policy_row() == {k:v for k,v in row.items() if k != 'action'}
        return recorded
    finally:
        env.close()


def restored_schedule_checks(out, arm, mode):
    from atomic_control import capture_state, digest
    from drawer_location_sim import LocationCabinet
    from drawer_sim import observe, state_hash
    from middle_aperture_sim import environment, restore
    env = environment(arm,layout=parent.LAYOUT[arm])
    try:
        scene = LocationCabinet(env)
        common = restore(env,scene,arm,out,donors_file=parent.live_study(out,parent.LAYOUT[arm])['donors'])
        parent.branch(env,scene,common,mode,parent.BASE['lead'],corrections=read(out/'clearance.json')['arrangements'][arm])
        bank = read(out/'camera_inputs.json')['images'][arm]
        own, narrow = bank[mode], bank[parent.alternate(mode)]
        start_physics = state_hash(capture_state(env))
        def probe(history):
            records = {}
            for view,pattern in ROUTES.items():
                schedule = PrefixViews(env,scene,host=own,narrow=narrow,view=view)
                for i,route in zip(QUERIES,pattern,strict=True):
                    if history and (i == 0 or not CHANNELS[route]):
                        continue
                    chosen = [] if history else CHANNELS[route]
                    for attempt in range(1,9):
                        query,sample = observe(env,None,False,parent.TASK['prompt'])
                        schedule.apply(i,query,sample,history)
                        r = sample['render']
                        parent.check_routing(r,sample['live'],chosen)
                        assert {c:digest(query[c]) for c in CAMERAS} == r['sent']
                        expected = sample['live'] if history else {c:(narrow if c in chosen else own)[c] for c in CAMERAS}
                        if r['sent'] == expected and (history or sample['live'] == own):
                            break
                    else:
                        raise RuntimeError((arm,mode,view,i,'width reference mismatch'))
                    records[f'{view}/{i}'] = dict(physics=sample['physics'],native=sample['live'],sent=r['sent'],
                                                  selected=chosen,attempts=attempt)
            return records
        before = probe([])
        assert state_hash(capture_state(env)) == start_physics
        name = f'{arm}-{mode}.self-b1-s0'
        with ZipFile(ARCHIVE) as z:
            old = json.loads(z.read('paths/'+name+'.json'))
        target_geoms = {g:label for label in ('top','middle','bottom','bowl') for g in scene.geometry[label]}
        history = []
        for row in old['rows']:
            env.step(row['action'])
            actual = scene.policy_row()
            assert actual == {k:v for k,v in row.items() if k != 'action'}
            history.append(actual)
            contacts = sorted({target_geoms[g] for _,g in actual['gripper_pairs'] if g in target_geoms})
            if contacts:
                break
        assert contacts
        contact_physics = state_hash(capture_state(env))
        after = probe(history)
        assert state_hash(capture_state(env)) == contact_physics
        return dict(parent_path=name,start_physics=start_physics,at_start=before,contact_tick=len(history),
                    contact_targets=contacts,contact_physics=contact_physics,after_contact=after)
    finally:
        env.close()


if __name__ == '__main__':
    out = Path(sys.argv[1])
    entries = read(out/'sessions.json')
    (out/'audit').mkdir(exist_ok=True)
    if sys.argv[2:3] == ['--starts']:
        if len(sys.argv) == 5:
            print(json.dumps(restored_schedule_checks(out,sys.argv[3],sys.argv[4])))
        else:
            keys = [(arm,mode) for arm in parent.LAYOUT for mode in parent.HOSTS]
            def static(pair):
                log = subprocess.check_output([sys.executable,__file__,str(out),'--starts',*pair],text=True)
                return json.loads(log.strip().splitlines()[-1])
            with ThreadPoolExecutor(max_workers=2) as pool:
                proofs = {'/'.join(k):v for k,v in zip(keys,pool.map(static,keys),strict=True)}
            write_json(out/'audit/schedule_checks.json',proofs)
            print('Checked all scheduled routes at eight restored starts and their first recorded physical contact')
    elif len(sys.argv) > 2:
        print(json.dumps(rerender_path(out, entries[sys.argv[2]])))
    else:
        selected = [n for n,e in entries.items() if e['block'] == 1 and e['key'] == 0]
        assert len(selected) == 48
        def one(n):
            result = subprocess.check_output([sys.executable, __file__, str(out), n], text=True)
            return json.loads(result.strip().splitlines()[-1])
        with ThreadPoolExecutor(max_workers=2) as pool:
            samples = dict(zip(selected, pool.map(one,selected), strict=True))
        write_json(out/'audit/pixel_checks.json', samples)
        rows = [row for sample in samples.values() for row in sample]
        print(len(rows),'reconstructed camera observations,',sum(r['exact'] for r in rows),'matched both sources and wire')
