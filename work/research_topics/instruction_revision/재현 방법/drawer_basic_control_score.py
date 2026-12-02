"""Recount native-input placement controls and apply the prospective capability screen."""
from collections import Counter
import hashlib
import json
import numpy as np

from drawer_basic_control import DESIGN, sessions, starts
from drawer_basic_control_sim import validate
from drawer_bowl_position import agreement
from drawer_camera_order_audit import geometry_reader
from drawer_camera_order_report import unpack
from drawer_view_duration import behavior_record
from drawer_wrist_timing_score import independent_path, placement_pairs
from verify_atomic import CAMERAS, PACKET, read
from verify_middle_aperture import check_sessions, contact_geometry, path_outcomes
from verify_stove import sha
from verify_stove_layouts import check_freeze, digest

METRICS=('top15','top30','supported15','supported30')


def independent_native(out,e,geo,keys):
    tape=read(out/'paths'/(e['session']+'.json'));rows=tape['rows']
    assert len(rows)==540 and e['lead']==60
    xyz=np.asarray([r['bowl_xyz'] for r in rows]);inside={}
    for level,center,extent,flag in [('top','target_xyz','site_extent_world','bowl_in'),
        ('middle','middle_xyz','middle_extent','middle_in'),('bottom','bottom_xyz','bottom_extent','bottom_in')]:
        relative=xyz-np.asarray([r[center] for r in rows]);hi=np.asarray(geo[extent]);lo=-hi.copy()
        lo[2]-=geo['lower_z_allowance_m'];inside[level]=((lo<relative)&(relative<hi)).all(axis=1)
        assert np.array_equal(inside[level],[r[flag] for r in rows])
    destination=lambda index:'+'.join(l for l in inside if inside[l][index]) or 'none'
    labels={g:l for l in ('top','middle','bottom','bowl') for g in geo[l]};fingers=set(geo['fingers'])
    events=[sorted({labels[g] for f,g in r['gripper_pairs'] if f in fingers and g in labels}) for r in rows]
    first=next((i for i,v in enumerate(events) if v),None)
    result=dict(contact='none' if first is None else '+'.join(events[first]),contact_tick=None if first is None else first+1,
                at15=destination(239),at30=destination(539))
    for second,stop in ((15,240),(30,540)):
        tail=rows[stop-20:stop]
        support=any(a in geo['bowl'] and b in geo['top'] for a,b in tail[-1]['bowl_top_pairs'])
        released=all(not any(g in geo['bowl'] for _,g in r['gripper_pairs']) for r in tail)
        result['top'+str(second)]=bool(inside['top'][stop-1])
        result['supported'+str(second)]=bool(support and released and inside['top'][stop-20:stop].all())
    result['upper15_first_exit_tick']=next((i+1 for i in range(240,540) if not inside['top'][i]),None) if result['top15'] else None
    result['released15_first_recontact_tick']=next((i+1 for i in range(240,540) if 'bowl' in events[i]),None) if result['supported15'] else None
    wire=[json.loads(v) for v in (out/e['receipts']).read_bytes().splitlines()]
    assert len(wire)==len(tape['queries'])==108
    for i,(q,r) in enumerate(zip(tape['queries'],wire,strict=True)):
        assert not {'render','sent'}.intersection(q) and set(q['live'])==set(CAMERAS)
        assert r['rgb_sha256']==q['live'] and r['proprioception']==q['state'] and r['prompt']==e['source']
        assert q['tick']==60+5*i and keys[str(e['key'])][32+i:34+i]==[r['rng_before'],r['rng_after']]
        assert hashlib.sha256(np.asarray(q['reply'],dtype='<f8').tobytes()).hexdigest()==r['actions_sha256']
        assert q['reply'][:5]==[v['action'] for v in rows[5*i:5*i+5]]
    return result,(wire[0]['rgb_sha256'],wire[0]['proprioception'],wire[0]['rng_before'],wire[0]['rng_after'],wire[0]['actions_sha256'],rows[0]['action'])


def summarize(values):
    return dict(paths=len(values),counts={m:sum(v[m] for v in values) for m in METRICS},
        outcomes={f:dict(Counter(v[f] for v in values)) for f in ('contact','at15','at30')},
        after15=dict(upper15=sum(v['top15'] for v in values),upper15_then_exited=sum(v['upper15_first_exit_tick'] is not None for v in values),
            supported15=sum(v['supported15'] for v in values),released15_then_recontacted=sum(v['released15_first_recontact_tick'] is not None for v in values),
            recontacted_then_released30=sum(v['released15_first_recontact_tick'] is not None and v['supported30'] for v in values)))


def history():
    source=PACKET/DESIGN['parent'];assert sha(source)==DESIGN['parent_sha256']
    assert sha(source.with_name('verification.json'))==DESIGN['parent_verification_sha256']
    previous=read(source.with_name('verification.json'));paths={}
    with unpack(source.parent) as old, geometry_reader() as (raw_path,_):
        entries=read(old/'sessions.json');keys=read(old/'rng.json');geo=read(old/'qualification.json')['geometry']
        for n,e in entries.items():
            if e['view'] not in ('self','wrist_late','both'):continue
            info=previous['paths_by_session'][n];tape=read(old/'paths'/(n+'.json'))
            independent_path(raw_path,old,e,geo[str(e['layout'])],keys,info,tape)
            paths[n]=info
    assert len(paths)==384
    groups={}
    for l in (4,5):
        for view in ('self','wrist_late','both'):
            names=[n for n in paths if entries[n]['layout']==l and entries[n]['view']==view]
            groups[f'{l}/{view}']=summarize([paths[n] for n in names])
    return dict(paths=384,queries=384*108,groups=groups,comparison='Descriptive separate-model rates; no causal matched-pair claim')


def score(out):
    runtime=read(out/'runtime.json');assert read(out/'design.json')==DESIGN
    assert all(sha(out/'sources'/n)==sha(PACKET/n)==v for n,v in runtime['sources'].items())
    check_freeze(out/'sources');assert digest(runtime['checkpoint'])=='3f7c1e54c7ddcac70682ab9a98470f4e2fb76cb8a9ee2c972500b0faf99cab19'
    q=validate(out);assert q==read(out/'qualification.json') and q['eligible']==10
    entries=sessions();check_sessions(out,entries,[1,2]);keys=read(out/'rng.json');assert digest(keys)==DESIGN['rng_sha256']
    loads=read(out/'loads.json');assert [v['block'] for v in loads]==[1,2] and all(v['empty_before_load'] for v in loads)
    assert loads[0]['cache']!=loads[1]['cache'] and loads[0]['started']<loads[0]['closed']<=loads[1]['started']<loads[1]['closed']
    order=lambda e:(e['arm'],e['mode'],e['key'])
    assert [order(e) for e in read(out/'block-1.json')]==[order(e) for e in reversed(read(out/'block-2.json'))]
    paths,first,seen={},{},set()
    for n,e in entries.items():
        prep=read(out/'preparation'/f"{e['arm']}-{e['mode']}-60.json");geo=q['geometry'][str(e['layout'])]
        values,_=path_outcomes(out,e,prep,contact_geometry(geo),keys,seen)
        tape=read(out/'paths'/(n+'.json'));info=behavior_record(values,tape,[])
        info['first_20_sha256']=digest(info.pop('controls'));info['final_physics']=tape['final_physics']
        for second in (15,30):
            v=values[str(second*20)];info['top'+str(second)]=v['top_in'];info['supported'+str(second)]=v['top_supported'] and v['top_released']
        later=tape['rows'][240:]
        info['upper15_first_exit_tick']=next((241+i for i,r in enumerate(later) if not r['bowl_in']),None) if info['top15'] else None
        info['released15_first_recontact_tick']=next((241+i for i,r in enumerate(later) if r['bowl_contact']),None) if info['supported15'] else None
        measured,initial=independent_native(out,e,geo,keys)
        assert all(info[k]==v for k,v in measured.items()),n
        paths[n],first[n]=info,initial
    groups={}
    def add(name,predicate):groups[name]=summarize([paths[n] for n,e in entries.items() if predicate(e)])
    for group in ('original','prepared'):add(group,lambda e,g=group:e['group']==g)
    for layout in (4,5):
        for group in ('original','prepared','native','crossed'):
            match=lambda e,l=layout,g=group:e['layout']==l and (e['group']==g or e['position']==g)
            add(f'{layout}/{group}',match)
            for block in (1,2):add(f'{layout}/b{block}/{group}',lambda e,b=block,m=match:m(e) and e['block']==b)
    for name,s in starts().items():
        for block in (1,2):add(f"start/{name}/b{block}",lambda e,s=s,b=block:e['arm']==s['arm'] and e['mode']==s['mode'] and e['block']==b)
    gates={}
    for layout in (4,5):
        for block in (1,2):
            original=groups[f'{layout}/b{block}/original'];a=original['counts']['supported30'];assert original['paths']==8
            positions={}
            for position in ('native','crossed'):
                prepared=groups[f'{layout}/b{block}/{position}'];b=prepared['counts']['supported30'];assert prepared['paths']==16
                positions[position]=dict(successes=b,paths=16,loss_percentage_points=100*(a/8-b/16),
                    floor_pass=b>=DESIGN['prepared_min_successes_per_layout_position_load'],
                    loss_pass=2*a-b<=DESIGN['max_prepared_loss_against_twice_neutral'])
            gates[f'{layout}/b{block}']=dict(original_successes=a,original_paths=8,original_pass=a>=DESIGN['neutral_min_successes_per_layout_load'],
                positions=positions,prepared_pass=all(v['floor_pass'] and v['loss_pass'] for v in positions.values()))
    twins=[(n,n.replace('-b1-s','-b2-s')) for n in entries if '-b1-s' in n]
    reloads=dict(outcomes=agreement([(paths[a],paths[b]) for a,b in twins]),same_first_input_rng=sum(first[a][:4]==first[b][:4] for a,b in twins),
        same_first_reply=sum(first[a][4]==first[b][4] for a,b in twins),max_first_action_delta=max(float(np.abs(np.subtract(first[a][5],first[b][5])).max()) for a,b in twins),
        by_group={g:{m:placement_pairs([(paths[a],paths[b]) for a,b in twins if entries[a]['group']==g],m) for m in METRICS} for g in ('original','prepared')})
    return dict(paths=160,queries=17280,preparation=q,groups=groups,gates=gates,
        original_screen_pass=all(v['original_pass'] for v in gates.values()),
        prepared_screen_pass=all(v['prepared_pass'] for v in gates.values()),
        reloads=reloads,history=history(),paths_by_session=paths)
