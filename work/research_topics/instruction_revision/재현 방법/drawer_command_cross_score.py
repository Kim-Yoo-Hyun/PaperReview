"""Independently recount fixed-command counterfactuals and source-to-target retention."""
from collections import Counter
import json
import numpy as np

from drawer_command_cross import DESIGN,inputs,matched_starts,preparation,sessions,source_files
from drawer_wrist_timing_score import placement_pairs
from verify_atomic import PACKET,read
from verify_middle_aperture import check_destinations,contact_geometry,outcome,path_outcomes,targets
from verify_stove import sha
from verify_stove_layouts import check_freeze,digest

METRICS=('top15','top30','supported15','supported30','middle30','bottom30','bottom_supported30')


def measure(rows,initial,geo):
    """Compare legacy endpoint scoring with independent coordinates/contact-pair scoring."""
    assert len(rows)==540
    raw=[initial,*rows];geometry=contact_geometry(geo);check_destinations(raw,geometry)
    contacts=[targets(r,geometry) for r in raw]
    primary={s:outcome(raw,contacts,20*s-60) for s in (15,30)}
    labels={g:l for l in ('top','middle','bottom','bowl') for g in geo[l]};fingers=set(geo['fingers'])
    events=[sorted({labels[g] for f,g in r['gripper_pairs'] if f in fingers and g in labels}) for r in rows]
    first=next((i for i,v in enumerate(events) if v),None)
    result=dict(contact='none' if first is None else '+'.join(events[first]),contact_tick=None if first is None else first+1)
    assert result['contact']==primary[30]['first_task_contact']['target'] and result['contact_tick']==primary[30]['first_task_contact']['tick']
    xyz=np.asarray([r['bowl_xyz'] for r in rows]);inside={}
    for level,center,extent,flag,pairs in (
        ('top','target_xyz','site_extent_world','bowl_in','bowl_top_pairs'),
        ('middle','middle_xyz','middle_extent','middle_in','middle_pairs'),
        ('bottom','bottom_xyz','bottom_extent','bottom_in','bottom_pairs')):
        relative=xyz-np.asarray([r[center] for r in rows]);hi=np.asarray(geo[extent]);lo=-hi.copy();lo[2]-=geo['lower_z_allowance_m']
        membership=((lo<relative)&(relative<hi)).all(axis=1);inside[level]=membership
        assert np.array_equal(membership,[r[flag] for r in rows])
        for s,stop in ((15,240),(30,540)):
            support=any(a in geo['bowl'] and b in geo[level] for a,b in rows[stop-1][pairs])
            release=all(not any(g in geo['bowl'] for _,g in r['gripper_pairs']) for r in rows[stop-20:stop])
            success=bool(support and release and membership[stop-20:stop].all())
            key=('supported' if level=='top' else level+'_supported')+str(s)
            result[level+str(s)],result[key]=bool(membership[stop-1]),success
            assert primary[s][level+'_in']==result[level+str(s)]
            assert (primary[s][level+'_supported'] and primary[s][level+'_released'])==success
    for s,index in ((15,239),(30,539)):
        result['at'+str(s)]='+'.join(l for l in inside if inside[l][index]) or 'none'
    result['upper15_first_exit_tick']=next((i+1 for i in range(240,540) if not inside['top'][i]),None) if result['top15'] else None
    result['released15_first_recontact_tick']=next((i+1 for i in range(240,540) if 'bowl' in events[i]),None) if result['supported15'] else None
    assert result['upper15_first_exit_tick']==(next((i+241 for i,r in enumerate(rows[240:]) if not r['bowl_in']),None) if result['top15'] else None)
    assert result['released15_first_recontact_tick']==(next((i+241 for i,r in enumerate(rows[240:]) if r['bowl_contact']),None) if result['supported15'] else None)
    return result


def summarize(values):
    return dict(paths=len(values),counts={m:sum(v[m] for v in values) for m in METRICS},
        outcomes={k:dict(Counter(v[k] for v in values)) for k in ('contact','at15','at30')},
        after15=dict(upper15=sum(v['top15'] for v in values),upper15_then_exited=sum(v['upper15_first_exit_tick'] is not None for v in values),
            supported15=sum(v['supported15'] for v in values),released15_then_recontacted=sum(v['released15_first_recontact_tick'] is not None for v in values),
            recontacted_then_released30=sum(v['released15_first_recontact_tick'] is not None and v['supported30'] for v in values)))


def score(out):
    inputs(out);runtime=read(out/'runtime.json');assert read(out/'design.json')==DESIGN
    assert source_files(out)==runtime['sources'] and all(sha(out/'sources'/n)==h for n,h in runtime['sources'].items())
    check_freeze(out/'sources');assert digest(runtime['checkpoint']['files'])==DESIGN['checkpoint_manifest_sha256']
    assert runtime['image']==DESIGN['image'] and runtime['endpoint']=='unix:///var/run/docker.sock'
    assert {p.relative_to(out/'inputs').as_posix():sha(p) for p in (out/'inputs').rglob('*') if p.is_file()}==read(out/'input_files.json')
    pairs=matched_starts(out);assert pairs==read(out/'matched_starts.json')
    prep=read(out/'preparation.json')
    expected_starts={k+'/'+n for k in ('closed','open') for n in pairs};assert set(prep)==expected_starts
    for key,v in prep.items():
        kind,arm,position=key.split('/');p=preparation(out,kind,arm,position)
        assert v['physics']==p['first']['physics'] and v['native_controller'] and v['stationary_controls']==20 and 'NVIDIA' in v['renderer']
    entries=sessions();assert read(out/'sessions.json')==entries
    assert {p.stem for p in (out/'paths').glob('*.json')}==set(entries)
    historical={k:read(out/'inputs'/k/'verification.json')['paths_by_session'] for k in ('closed','open')}
    seen=set();paths={};command_hashes={}
    for n,e in entries.items():
        src=out/'inputs'/e['source_scene'];old=read(src/'paths'/(e['source_session']+'.json'));v=read(out/'paths'/(n+'.json'))
        own=preparation(out,e['source_scene'],e['arm'],e['position']);other=preparation(out,e['target_scene'],e['arm'],e['position']);geo=own['geometry']
        assert v['entry']==e and v['policy_calls']==0
        assert v['commands_sha256']==digest([r['action'] for r in old['rows']])==digest([r['action'] for r in v['cross']['rows']])
        assert v['native']['rows_sha256']==digest(old['rows']) and v['cross']['rows_sha256']==digest(v['cross']['rows'])
        assert v['native']['final_physics']==old['final_physics']
        assert v['native']['query_physics']==[q['physics'] for q in old['queries']]
        for tag,p in (('native',own),('cross',other)):
            assert v[tag]['handoff']==p['first']['physics']==v[tag]['query_physics'][0]
            assert v[tag]['controls']==540 and len(v[tag]['query_physics'])==108 and len(v[tag]['final_physics'])==64
        if e['source_scene']=='open':
            for q in old['queries']:
                if 'render' in q:assert not q['render']['exchange'] and q['render']['sent']==q['live']
        entry=read(src/'sessions.json')[e['source_session']]
        path_outcomes(src,entry,own,contact_geometry(geo),read(src/'rng.json'),seen,tape=old)
        before=measure(old['rows'],own['handoff']['upper'],geo);after=measure(v['cross']['rows'],other['handoff']['upper'],geo)
        past=historical[e['source_scene']][e['source_session']]
        assert all(before[k]==past[k] for k in ('contact','contact_tick','top15','top30','supported15','supported30','at15','at30','upper15_first_exit_tick','released15_first_recontact_tick'))
        paths[n]=dict(source=before,target=after);command_hashes[n]=v['commands_sha256']
    groups={}
    def add(label,names):
        a,b=([paths[n][side] for n in names] for side in ('source','target'))
        groups[label]=dict(paths=len(names),source=summarize(a),target=summarize(b),
            paired={m:placement_pairs(list(zip(a,b)),m) for m in METRICS},
            contacts=dict(Counter(x['contact']+' -> '+y['contact'] for x,y in zip(a,b))),
            destinations=dict(Counter(x['at30']+' -> '+y['at30'] for x,y in zip(a,b))),
            unique_command_streams=len({command_hashes[n] for n in names}))
    for kind in ('closed','open'):
        names=[n for n,e in entries.items() if e['source_scene']==kind];add(kind,names)
        for layout in (4,5):
            ns=[n for n in names if entries[n]['layout']==layout];add(f'{kind}/{layout}',ns)
            for pos in ('native','crossed'):
                ps=[n for n in ns if entries[n]['position']==pos];add(f'{kind}/{layout}/{pos}',ps)
                for block in (1,2):add(f'{kind}/{layout}/{pos}/b{block}',[n for n in ps if entries[n]['block']==block])
    raw=read(out/'raw_run.json');assert raw['order']==list(entries) and set(raw['runs'])==set(entries) and raw['policy_calls']==0
    for n,v in raw['runs'].items():
        data=read(out/'paths'/(n+'.json'));assert v['file_sha256']==sha(out/'paths'/(n+'.json'))
        assert v['native_rgb_changed']==data['native']['first_rgb_changed'] and v['cross_rgb_changed']==data['cross']['first_rgb_changed']
    return dict(cross_paths=256,same_scene_reconstructions=256,source_receipts=27648,new_policy_calls=0,
        matched_physical_pairs=pairs,restored_starts=16,groups=groups,paths_by_session=paths,
        scope='Paired physical replay within each saved command stream; separate source-policy cohorts are not paired inference trials.')
