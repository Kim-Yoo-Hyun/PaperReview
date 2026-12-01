"""Recount the complete held-out cohort with the frozen placement and timing estimands."""
from collections import Counter, defaultdict
import json
import numpy as np

from drawer_bowl_position import agreement
from drawer_camera_order_audit import geometry_reader
from drawer_camera_order import ARCHIVE as GEOMETRY_ARCHIVE, DESIGN as GEOMETRY_DESIGN
from drawer_heldout_gate_verify import score as donor_score
from drawer_heldout_starts import HOSTS, LAYOUT, MODES, PAIR, alternate, validate
from drawer_heldout_timing import DESIGN, sessions
from drawer_wrist_timing import CAMERAS, CHANNELS, INDICES, ROUTES
from drawer_wrist_timing_score import (LATE_PAIRS, METRICS, REFERENCE, record, independent_path,
                                      make_cell, summarize, placement_pairs)
from drawer_view_duration import numbers
from verify_atomic import PACKET, read
from verify_middle_aperture import check_sessions, contact_geometry
from verify_stove import sha
from verify_stove_layouts import check_freeze, digest
from verify_stove_pose import angle


def check_starts(out):
    q, bank = validate(out)
    assert q == read(out/'qualification.json') and bank == read(out/'camera_inputs.json')
    assert q['status'] == 'QUALIFIED' and q['eligible'] == 16
    arrangements=read(out/'clearance.json')['arrangements']
    originals={a:read(out/'donors/preparation'/(a+'.json')) for a in LAYOUT}
    object_poses={}
    checks=read(out/'start_checks.json')
    assert set(checks) == {f'{a}/{m}' for a in LAYOUT for m in HOSTS}
    for arm in LAYOUT:
        object_poses[arm]={}
        for label,setting in arrangements[arm].items():
            tape=read(out/'preparation'/f'{arm}-{label}-bottom-60.json')
            expected=json.loads(json.dumps(originals[arm]['handoff']['objects']))
            for name in ('akita_black_bowl_1_main','plate_1_main'):
                shift=setting['shift_xy_m']
                delta=shift[name] if isinstance(shift,dict) else shift
                expected[name][0]+=delta[0]
                expected[name][1]+=delta[1]
            actual=tape['handoff']['objects']
            errors={name:dict(position_mm=1000*float(np.linalg.norm(np.subtract(v[:3],actual[name][:3]))),
                             angle_deg=angle(v[3:],actual[name][3:]),
                             quaternion_component_max=max(abs(a-b) for a,b in zip(v[3:],actual[name][3:])))
                    for name,v in expected.items()}
            # Match the existing gripper-position scene limits, including rotation.
            assert all(v['position_mm'] <= .01 and v['angle_deg'] < 1e-4 for v in errors.values())
            object_poses[arm][label]=errors
        for pos in ('native','crossed'):
            target=originals[arm if pos=='native' else PAIR[arm]]['handoff']['tool']['xyz']
            for suffix in ('','76'):
                setting=arrangements[arm][pos+suffix]
                assert setting['target_xyz'] == target
                if pos == 'native':
                    assert setting['joint_target'] == originals[arm]['common']['joints']
        for mode in HOSTS:
            ref=read(out/'preparation'/f'{arm}-{mode}-60.json')
            rows=checks[f'{arm}/{mode}']
            assert set(rows) == {f'{v}/{i}' for v in ROUTES for i in range(4)}
            for view,routes in ROUTES.items():
                for i,route in enumerate(routes):
                    r=rows[f'{view}/{i}']
                    selected=CHANNELS[route]
                    assert 1 <= r['attempts'] <= 8 and r['physics'] == ref['first']['physics']
                    assert r['native'] == bank['images'][arm][mode] and r['selected'] == selected
                    assert r['sent'] == {c:bank['images'][arm][alternate(mode) if c in selected else mode][c] for c in CAMERAS}
    return dict(q,object_pose_comparison=object_poses)


def score(out):
    runtime=read(out/'runtime.json')
    assert read(out/'design.json') == DESIGN
    assert all(sha(out/'sources'/n) == sha(PACKET/n) == h for n,h in runtime['sources'].items())
    assert digest(runtime['checkpoint']) == '3f7c1e54c7ddcac70682ab9a98470f4e2fb76cb8a9ee2c972500b0faf99cab19'
    check_freeze(out/'sources')
    donors=donor_score(out/'donors')
    assert donors == read(out/'donors/verification.json') and donors['eligible'] == 4
    entries=sessions()
    check_sessions(out,entries,[1,2])
    order=lambda e:(e['arm'],e['mode'],e['view'],e['key'])
    assert [order(e) for e in read(out/'block-1.json')] == [order(e) for e in reversed(read(out/'block-2.json'))]
    loads=read(out/'loads.json')
    assert [v['block'] for v in loads] == [1,2] and all(v['empty_before_load'] for v in loads)
    assert loads[0]['cache'] != loads[1]['cache']
    assert loads[0]['started'] < loads[0]['closed'] <= loads[1]['started'] < loads[1]['closed']
    keys=read(out/'rng.json')
    assert digest(keys) == DESIGN['rng_sha256']
    q=check_starts(out)
    geometry=q['geometry']
    geo={l:contact_geometry(geometry[str(l)]) for l in DESIGN['layouts']}
    preps={(a,m):read(out/'preparation'/f'{a}-{m}-60.json') for a in LAYOUT for m in MODES}
    paths,prefixes,wire_prefixes,first_states,index={},{},{},{},defaultdict(dict)
    seen,raster,widths=set(),[],[]
    doses,pixels=defaultdict(Counter),defaultdict(list)
    assert sha(GEOMETRY_ARCHIVE) == GEOMETRY_DESIGN['parent_sha256']
    with geometry_reader() as (raw_path,archive):
        assert json.loads(archive.read('rng.json')) == keys
        for name,e in entries.items():
            layout,mode,arm,view=e['layout'],e['mode'],e['arm'],e['view']
            info,pre,exposure,retries,tape=record(out,e,geo[layout],preps,keys,seen)
            wire_prefixes[name],first_states[name]=independent_path(raw_path,out,e,geometry[str(layout)],keys,info,tape)
            paths[name],prefixes[name]=info,pre
            index[layout,mode,arm,e['block'],e['key']][view]=name
            raster.extend(retries)
            doses[view]['/'.join(map(str,info['dose']))] += 1
            for i,d in enumerate(exposure):
                widths.append(d['host_mm'])
                for camera in d['selected']:
                    pixels[str(i)+'/'+camera].append(d['changed'][camera])
    assert len(index) == 128 and all(set(v) == set(ROUTES) for v in index.values())
    cases={k:{v:paths[n] for v,n in names.items()} for k,names in index.items()}
    cells={k:make_cell(cases[k],{v:prefixes[n] for v,n in names.items()}) for k,names in index.items()}
    for k,names in index.items():
        states=[first_states[n] for n in names.values()]
        cells[k]['initial']['rng']=all(s[2:4] == states[0][2:4] for s in states)
        cells[k]['common_early_receipts']={label:wire_prefixes[names[a]] == wire_prefixes[names[b]]
                                          for label,(a,b) in LATE_PAIRS.items()}
        cells[k]['upper30']={v:p['top30'] for v,p in cases[k].items()}
    groups,detail={},{}
    def group(members):
        return summarize([cases[k] for k in members],[cells[k] for k in members]) if members else dict(quintets=0)
    for layout in DESIGN['layouts']:
        groups[f'layout_{layout}']=group([k for k in cases if k[0] == layout])
        for block in (1,2):
            groups[f'layout_{layout}/model_{block}']=group([k for k in cases if k[0] == layout and k[3] == block])
        for mode in HOSTS:
            members=[k for k in cases if k[:2] == (layout,mode)]
            groups[f'{layout}/{mode}']=group(members)
            for arm in LAYOUT:
                if LAYOUT[arm] == layout:
                    for block in (1,2):
                        detail[f'{layout}/{mode}/{arm}/b{block}']=group([k for k in members if k[2:4] == (arm,block)])
    for block in (1,2):
        groups[f'model_{block}']=group([k for k in cases if k[3] == block])
    groups['all']=group(list(cases))
    groups['matched_initial']=group([k for k,c in cells.items() if all(c['initial'].values())])
    groups['full_dose']=group([k for k,names in index.items() if all(paths[n]['exchanged'] == INDICES[v] for v,n in names.items())])
    twins=[(n,n.replace('-b1-s','-b2-s')) for n in entries if '-b1-s' in n]
    states=[(first_states[a],first_states[b]) for a,b in twins]
    reloads=dict(outcomes=agreement([(paths[a],paths[b]) for a,b in twins]),
        same_first_input_rng=sum(a[:4] == b[:4] for a,b in states),same_first_reply=sum(a[4] == b[4] for a,b in states),
        max_first_action_delta=max(float(np.abs(np.asarray(a[5])-b[5]).max()) for a,b in states),
        upper_by_view={v:placement_pairs([(paths[a],paths[b]) for a,b in twins if entries[a]['view']==v],'top30') for v in ROUTES},
        supported_by_view={v:placement_pairs([(paths[a],paths[b]) for a,b in twins if entries[a]['view']==v],'supported30') for v in ROUTES})
    for view in ROUTES:
        direct=Counter((paths[names[REFERENCE]]['at30']=='top',paths[names[view]]['at30']=='top') for names in index.values())
        reported=groups['all']['paired_to_full'][view]['top30']
        assert [direct[a,b] for a,b in ((True,True),(True,False),(False,True),(False,False))] == [reported[k] for k in ('retained','lost','gained','neither')]
    transfer={f'{l}/model_{b}':{m:groups[f'layout_{l}/model_{b}']['upper']['wrist_late'][m]-groups[f'layout_{l}/model_{b}']['upper']['self'][m]
                                for m in METRICS} for l in DESIGN['layouts'] for b in (1,2)}
    return dict(paths=len(entries),queries=sum(e['queries'] for e in entries.values()),quintets=len(cases),
        groups=groups,posture_load=detail,reloads=reloads,transfer_vs_actual=transfer,
        positive_support_in_each_layout_model=all(v['supported30']>0 for v in transfer.values()),
        loses_full_view_success=groups['all']['paired_to_full']['wrist_late']['top30']['lost']>0,
        actual_doses=dict(doses),actual_frames=sum(sum(p['dose']) for p in paths.values()),
        actual_swapped_queries=sum(len(p['exchanged']) for p in paths.values()),
        shortened_paths=sum(paths[n]['exchanged'] != INDICES[e['view']] for n,e in entries.items()),
        host_width_mm=numbers(widths),changed_pixels={k:numbers(v) for k,v in pixels.items()},
        raster_retries=len(raster),max_retry_pixels=max(raster,default=0),
        preparation=dict(donors=donors,assigned_starts=16,qualified_starts=16,start_queries=160,
                         object_pose_comparison=q['object_pose_comparison'],
                         shifts={l:v['shift'] for l,v in read(out/'clearance.json')['choices'].items()}),
        quintets_by_start={'/'.join(map(str,k)):c for k,c in cells.items()},paths_by_session=paths)
