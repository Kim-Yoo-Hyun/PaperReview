"""Independent geometry, wire-dose and selected physical camera checks for the six schedules."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

import numpy as np

from drawer_camera_order import ARCHIVE, CAMERAS, CANDIDATES, CHANNELS, DESIGN, QUERIES, ROUTES, OrderedViews, parent
from inside import write_json
from verify_atomic import read


@contextmanager
def geometry_reader():
    # The parent's independent raw-geometry implementation is pinned by the design archive hash.
    with tempfile.TemporaryDirectory() as folder, ZipFile(ARCHIVE) as z:
        path = Path(folder)/'geometry_receipts.py'
        path.write_bytes(z.read('audit/geometry_receipts.py'))
        spec = importlib.util.spec_from_file_location('order_geometry', path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        yield module.raw_path, z


def recount(out, score):
    from scipy.spatial.transform import Rotation
    get = lambda name: (out/name).read_bytes()
    entries = read(out/'sessions.json')
    keys = read(out/'rng.json')
    geometry = read(out/'qualification.json')['geometry']
    cells, previous, doses = defaultdict(dict), defaultdict(dict), defaultdict(Counter)
    endpoints, old_agreement, ever = defaultdict(Counter), defaultdict(Counter), defaultdict(Counter)
    prefixes, states, switches = defaultdict(dict), {}, defaultdict(dict)
    exposures = requests = 0
    with geometry_reader() as (raw_path, z):
        assert json.loads(z.read('rng.json')) == keys and json.loads(z.read('qualification.json'))['geometry'] == geometry
        for name, e in entries.items():
            group = f"{e['layout']}/{e['mode']}"
            view = e['view']
            k = f"{group}/{e['arm']}/{e['block']}/{e['key']}"
            values, pre = raw_path(get, e, geometry[str(e['layout'])], keys)
            assert all(score['paths_by_session'][name][f] == value for f,value in values.items()), name
            prefixes[k][view] = pre
            cells[k][view] = values['contact']
            for f in ('contact','at15','at30'):
                endpoints[group,view,f][values[f]] += 1
            if view in ('self','both'):
                old, _ = raw_path(z.read,e,geometry[str(e['layout'])],keys)
                previous[k][view] = old['contact']
                for f in ('contact','at15','at30'):
                    old_agreement[group,view][f] += int(old[f] == values[f])
            tape = json.loads(get('paths/'+name+'.json'))
            for level,flag in [('top','bowl_in'),('middle','middle_in'),('bottom','bottom_in')]:
                tick = next((i for i,row in enumerate(tape['rows'],1) if row[flag]),None)
                assert score['paths_by_session'][name]['per_drawer_first_tick'][level] == tick
                ever[group,view][level] += int(tick is not None)
                ever['all',view][level] += int(tick is not None)
            wire = [json.loads(s) for s in get(e['receipts']).splitlines()]
            q2, q3 = (tape['queries'][i] for i in QUERIES)
            for i in QUERIES:
                assert np.allclose(tape['queries'][i]['tool']['xyz_m'],wire[i]['proprioception'][:3],rtol=0,atol=1e-12)
            switches[k][view] = dict(q2physics=q2['physics'], q2wire=(wire[2]['rgb_sha256'], wire[2]['proprioception']),
                commands=[r['action'] for r in tape['rows'][10:15]], q3physics=q3['physics'], q3native=q3['live'],
                q3state=wire[3]['proprioception'])
            actual = []
            for i,(q,r) in enumerate(zip(tape['queries'],wire,strict=True)):
                if i in QUERIES:
                    allowed = CHANNELS[ROUTES[view][i-2]] if values['contact_tick'] is None or values['contact_tick'] > i*5 else []
                    swapped = [cam for cam in CAMERAS if r['rgb_sha256'][cam] != q['live'][cam]]
                    assert swapped == list(allowed) == q['render']['selected']
                    for cam in CAMERAS:
                        source = q['render']['narrow_rgb'] if cam in swapped else q['live']
                        assert r['rgb_sha256'][cam] == source[cam]
                    actual.append(len(swapped))
                    exposures += len(swapped)
                    requests += bool(swapped)
                else:
                    assert r['rgb_sha256'] == q['live']
            assert actual == score['paths_by_session'][name]['dose']
            doses[view]['/'.join(map(str,actual))] += 1
            states[name] = (wire[0]['rgb_sha256'],wire[0]['proprioception'],wire[0]['rng_before'],
                            wire[0]['actions_sha256'],tape['rows'][0]['action'])
    matches = defaultdict(Counter)
    historic = defaultdict(Counter)
    controls = same_prefix = 0
    contexts = defaultdict(Counter)
    position_errors, angle_errors = [], []
    for k, targets in cells.items():
        record = score['sextets_by_start'][k]
        assert targets == record['targets']
        ps = list(prefixes[k].values())
        stable = all(v == ps[0] for v in ps)
        same_prefix += stable
        if stable:
            assert record['prefix']['first_two_inputs'] and record['prefix']['first_ten_controls']
        group = k.rsplit('/',3)[0]
        first = [(p['physics'], p['actions'], [(r['rgb_sha256'],r['proprioception']) for r in p['inputs']]) for p in ps]
        clean = all(v == first[0] for v in first)
        for comparison, expected in record['pose_pairs'].items():
            a,b = (switches[k][v] for v in comparison.split('/'))
            pa,pb = (np.array(s['q3state']) for s in (a,b))
            mm = 1000 * np.linalg.norm(pa[:3]-pb[:3])
            deg = np.degrees((Rotation.from_rotvec(pa[3:6]).inv()*Rotation.from_rotvec(pb[3:6])).magnitude())
            position_errors.append(abs(mm-expected['q3_xyz_mm']))
            angle_errors.append(abs(deg-expected['q3_angle_deg']))
        for context,base,treated in [('after_native','self','late'),('after_both','early','both')]:
            a,b = switches[k][base], switches[k][treated]
            if clean and all(a[f]==b[f] for f in ('q2physics','q2wire','commands','q3physics','q3native','q3state')):
                for g in (group,'all'):
                    contexts[g,context]['matched'] += 1
                    contexts[g,context]['contact_changed'] += int(targets[base] != targets[treated])
        old = previous[k]
        old_change, new_change = old['self'] != old['both'], targets['self'] != targets['both']
        historic[group][str(int(old_change))+'->'+str(int(new_change))] += 1
        if not new_change:
            controls += 1
            continue
        for target in ('all', targets['both']):
            for g in (group,'all'):
                count = matches[g,target]
                count['n'] += 1
                for v in CANDIDATES:
                    count[v] += int(targets[v] == targets['both'])
    for (g,target), counts in matches.items():
        primary = score['groups'][g]['primary']['reference_targets'][target]
        assert counts['n'] == primary['n'] and all(counts[v] == primary['routes'][v]['both'] for v in CANDIDATES)
    for (g,v,f), counts in endpoints.items():
        assert dict(counts) == score['groups'][g]['outcomes'][v][f]
    for (g,v), counts in ever.items():
        assert dict(counts) == score['groups'][g]['ever_occupied'][v]
    for (g,v), counts in old_agreement.items():
        assert all(score['parent_controls'][g][v][f] == n for f,n in counts.items())
    for (g,context),counts in contexts.items():
        d = score['groups'][g]['second_query']['contexts'][context]
        assert counts['matched'] == d['matched'] and counts['contact_changed'] == d['changed']['contact']
    assert max(position_errors) < 1e-8 and max(angle_errors) < 1e-4
    assert dict(doses) == score['actual_doses'] and requests == score['actual_swapped_queries']
    twins = [(s,states[n.replace('-b1-s','-b2-s')]) for n,s in states.items() if '-b1-s' in n]
    return dict(paths=len(entries), sextets=len(cells), receipts=sum(e['queries'] for e in entries.values()),
                matched_first_two_receipts_and_ten_actions=same_prefix, controls_agree=controls, actual_queries=requests,
                actual_frames=exposures, actual_doses=doses, historical_change_pairs=historic,
                pose_checks=dict(pairs=len(position_errors),max_position_difference_mm=max(position_errors),
                                 max_relative_angle_difference_deg=max(angle_errors)),
                matched_second_queries={'/'.join(k):v for k,v in contexts.items()},
                matches={'/'.join(k):v for k,v in matches.items()},
                model_reload=dict(pairs=len(twins), same_first_input_rng=sum(a[:3] == b[:3] for a,b in twins),
                                  same_first_reply=sum(a[3] == b[3] for a,b in twins),
                                  max_first_action_delta=max(float(np.max(np.abs(np.asarray(a[4])-b[4]))) for a,b in twins)))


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
                assert q['tool']['xyz_m'] == data.site_xpos[site].tolist()
                assert q['tool']['rotation'] == data.site_xmat[site].reshape(3,3).tolist()
                touched = any(g in target_geoms for row in tape['rows'][:i*5] for _,g in row['gripper_pairs'])
                channels = CHANNELS[ROUTES[e['view']][i-2]] if not touched else []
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
                schedule = OrderedViews(env,scene,host=own,narrow=narrow,view=view)
                for i,route in zip(QUERIES,pattern,strict=True):
                    if history and not CHANNELS[route]:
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
