"""Score six matched camera schedules and quantify the state before the next observation."""
from collections import Counter, defaultdict
from itertools import combinations
import math

import numpy as np

from drawer_bowl_position import agreement
from drawer_camera_order import (ARCHIVE, CAMERAS, CANDIDATES, CHANNELS, DESIGN, DESIGN_FILE, INDICES,
                                PACKET, QUERIES, ROUTES, check_starts, parent, sessions)
from drawer_view_duration import behavior_record, numbers, rendered_inputs
from drawer_width import tape_for
from verify_atomic import read
from verify_middle_aperture import check_donors, check_sessions, contact_geometry, path_outcomes
from verify_stove import sha
from verify_stove_layouts import check_freeze, digest

ENDPOINTS = ('contact', 'at15', 'at30')
POSE_PAIRS = (('self','early'), ('self','late'), ('self','both'), ('self','external_wrist'),
              ('self','wrist_external'), ('both','early'), ('both','late'), ('external_wrist','wrist_external'))


def profile(cells):
    eligible = [c['targets'] for c in cells if c['targets']['self'] != c['targets']['both']]
    controls_agree = [c['targets'] for c in cells if c['targets']['self'] == c['targets']['both']]
    matches = {}
    for target in sorted({t['both'] for t in eligible} | {'all'}):
        rows = eligible if target == 'all' else [t for t in eligible if t['both'] == target]
        routes = {}
        for route in CANDIDATES:
            counts = Counter('both' if t[route] == t['both'] else 'self' if t[route] == t['self'] else 'third' for t in rows)
            routes[route] = {k: counts[k] for k in ('both','self','third')}
        masks = Counter('+'.join(v for v in CANDIDATES if t[v] == t['both']) or 'none' for t in rows)
        sync = [any(t[v] == t['both'] for v in ('early','late')) for t in rows]
        split = [any(t[v] == t['both'] for v in ('external_wrist','wrist_external')) for t in rows]
        union = Counter(('both' if a and b else 'synchronous_only' if a else 'staggered_only' if b else 'neither')
                        for a,b in zip(sync, split, strict=True))
        matches[target] = dict(n=len(rows), routes=routes, exact_patterns=dict(masks),
                               timing_families={k:union[k] for k in ('synchronous_only','staggered_only','both','neither')})
    return dict(sextets=len(cells), eligible=len(eligible), reference_targets=matches, controls_agree=len(controls_agree),
                changes_when_controls_agree={v:sum(t[v] != t['self'] for t in controls_agree) for v in CANDIDATES})


def rotation_delta(first, second):
    if first == second:
        return 0.
    cosine = (np.trace(np.asarray(first).T @ np.asarray(second)) - 1.) / 2
    return math.degrees(math.acos(float(np.clip(cosine, -1., 1.))))


def pair_before_second(a, b):
    q2a, q3a = a['window']
    q2b, q3b = b['window']
    ta, tb = q3a['tool'], q3b['tool']
    xyz_delta = 1000 * (np.asarray(tb['xyz_m']) - ta['xyz_m'])
    bowl_distances = [math.dist(q['tool']['xyz_m'],q['bowl_xyz']) for q in (q3a,q3b)]
    return dict(same_q2_inputs=q2a['sent'] == q2b['sent'] and q2a['state'] == q2b['state'],
                same_q2_physics=q2a['physics'] == q2b['physics'],
                q2_action_max_abs=float(np.abs(np.asarray(q2a['actions']) - q2b['actions']).max()),
                same_q3_physics=q3a['physics'] == q3b['physics'], same_q3_proprio=q3a['state'] == q3b['state'],
                q3_xyz_mm=1000 * math.dist(ta['xyz_m'], tb['xyz_m']),
                q3_dx_mm=float(xyz_delta[0]), q3_dy_mm=float(xyz_delta[1]), q3_dz_mm=float(xyz_delta[2]),
                q3_bowl_distance_delta_mm=1000*(bowl_distances[1]-bowl_distances[0]),
                q3_angle_deg=rotation_delta(ta['rotation'], tb['rotation']),
                q3_finger_max_mm=1000 * max(abs(x-y) for x,y in zip(ta['fingers'], tb['fingers'], strict=True)),
                same_q3_external=q3a['native'][CAMERAS[0]] == q3b['native'][CAMERAS[0]],
                same_q3_wrist=q3a['native'][CAMERAS[1]] == q3b['native'][CAMERAS[1]],
                same_q3_delivered=q3a['sent'] == q3b['sent'],
                q3_action_max_abs=float(np.abs(np.asarray(q3a['actions']) - q3b['actions']).max()))


def path_record(out, entry, geometry, preps, keys, seen):
    arm, mode, view = entry['arm'], entry['mode'], entry['view']
    host, other = preps[arm,mode], preps[arm,parent.alternate(mode)]
    tape = read(out/'paths'/(entry['session'] + '.json'))
    sent, active = rendered_inputs(tape, entry, host, other, geometry, INDICES)
    values, _ = path_outcomes(out, entry, host, geometry, keys, seen, sent_by_tick=sent, tape=tape)
    info = behavior_record(values, tape, active)
    actions = info.pop('controls')
    info.update(first_20_sha256=digest(actions), final_physics=tape['final_physics'])
    window = []
    dose = []
    raster = []
    for i, q in enumerate(tape['queries'][:parent.LIMIT]):
        r = q['render']
        selected = CHANNELS[ROUTES[view][i-QUERIES[0]]] if i in active else []
        parent.check_routing(r, q['live'], selected)
        for attempt in [*r.get('reference_retries', []), r]:
            raster.extend(max(m['pixels'].values()) for m in attempt.get('mismatches', []))
        if i in QUERIES:
            tool = q['tool']
            mat = np.asarray(tool['rotation'])
            assert mat.shape == (3,3) and np.allclose(mat.T @ mat, np.eye(3), atol=1e-8)
            assert np.linalg.det(mat) > .999999 and len(tool['xyz_m']) == 3 and tool['fingers'] == q['state'][-2:]
            window.append(dict(tool=tool, bowl_xyz=tape['rows'][i*parent.PERIOD-1]['bowl_xyz'],
                               physics=q['physics'], native=q['live'], narrow=r['narrow_rgb'],
                               sent=r['sent'], state=q['state'], actions=q['reply'][:parent.PERIOD]))
            dose.append(dict(selected=selected, changed=r['changed_pixels'], host_mm=-1000*r['host_qpos']))
        else:
            assert 'tool' not in q
    assert len(window) == 2
    info['dose'] = [len(d['selected']) for d in dose]
    prefix = dict(inputs=digest([(q['physics'],q['state'],q['render']['sent']) for q in tape['queries'][:2]]),
                  actions=digest(actions[:10]), window=window)
    return info, prefix, dose, raster


def make_cell(infos, prefixes):
    starts = [p['window'][0] for p in prefixes.values()]
    narrow = [q['narrow'] for q in starts if q['narrow']]
    prefix = dict(first_two_inputs=len({p['inputs'] for p in prefixes.values()}) == 1,
                  first_ten_controls=len({p['actions'] for p in prefixes.values()}) == 1,
                  q2_physics=len({q['physics'] for q in starts}) == 1,
                  q2_proprio=all(q['state'] == starts[0]['state'] for q in starts),
                  q2_native=all(q['native'] == starts[0]['native'] for q in starts),
                  q2_tool=all(q['tool'] == starts[0]['tool'] for q in starts),
                  q2_narrow=bool(narrow) and all(q == narrow[0] for q in narrow))
    return dict(targets={v:d['contact'] for v,d in infos.items()}, prefix=prefix,
                pose_pairs={f'{a}/{b}':pair_before_second(prefixes[a], prefixes[b]) for a,b in POSE_PAIRS})


def second_query_contrast(cells, paths):
    comparisons = {'after_native':('self','late','self/late'), 'after_both':('early','both','both/early')}
    contrasts = {}
    change_flags = defaultdict(dict)
    for context,(baseline,treated,pair) in comparisons.items():
        kept = []
        for i,(cell,conditions) in enumerate(zip(cells,paths,strict=True)):
            delta = cell['pose_pairs'][pair]
            matched = all(cell['prefix'][k] for k in ('first_two_inputs','first_ten_controls'))
            matched &= all(delta[k] for k in ('same_q2_inputs','same_q2_physics','same_q3_physics','same_q3_proprio',
                                              'same_q3_external','same_q3_wrist')) and delta['q2_action_max_abs'] == 0
            if matched:
                a,b = conditions[baseline], conditions[treated]
                kept.append((a,b))
                change_flags[i][context] = a['contact'] != b['contact']
        contrasts[context] = dict(matched=len(kept), changed={f:sum(a[f] != b[f] for a,b in kept) for f in ENDPOINTS},
            transitions={f:dict(Counter(a[f]+'->'+b[f] for a,b in kept)) for f in ENDPOINTS})
    paired = Counter()
    for flags in change_flags.values():
        if len(flags) == 2:
            pattern = '+'.join(k for k in comparisons if flags[k]) or 'neither'
            paired[pattern] += 1
    return dict(contexts=contrasts, paired_starts=sum(paired.values()), conditional_contact_changes=dict(paired))


def aggregate(cells, paths):
    groups = dict(primary=profile(cells), matched_prefix=profile([c for c in cells if all(v for k,v in c['prefix'].items() if k != 'q2_narrow')]),
                  matched_images=profile([c for c in cells if all(c['prefix'].values())]))
    groups['full_exposure'] = profile([c for c,p in zip(cells,paths,strict=True)
                                       if all(p[v]['exchanged'] == INDICES[v] for v in ROUTES)])
    groups['outcomes'] = {v:{k:dict(Counter(p[v][k] for p in paths)) for k in (*ENDPOINTS,'first_destination')} for v in ROUTES}
    groups['ever_occupied'] = {v:{level:sum(p[v]['per_drawer_first_tick'][level] is not None for p in paths)
                                  for level in ('top','middle','bottom')} for v in ROUTES}
    groups['transitions_from_self'] = {v:{k:dict(Counter(p['self'][k]+'->'+p[v][k] for p in paths)) for k in ENDPOINTS} for v in ROUTES}
    groups['paired_candidates'] = {f'{a}/{b}':dict(Counter(p[a]['contact']+'->'+p[b]['contact'] for p in paths))
                                   for a,b in combinations(CANDIDATES, 2)}
    pose = {}
    for a,b in POSE_PAIRS:
        key = f'{a}/{b}'
        comparisons = [c['pose_pairs'][key] for c in cells]
        pose[key] = {k:sum(d[k] for d in comparisons) if k.startswith('same_') else numbers([d[k] for d in comparisons])
                     for k in comparisons[0]}
    groups['q2_actions_and_q3_pose'] = pose
    groups['prefix'] = {k:sum(c['prefix'][k] for c in cells) for k in cells[0]['prefix']}
    groups['second_query'] = second_query_contrast(cells,paths)
    return groups


def repeat_by_target(twins, cells):
    stable = defaultdict(list)
    eligibility = Counter()
    for first,second in twins:
        a,b = cells[first]['targets'], cells[second]['targets']
        eligibility[f"{int(a['self'] != a['both'])}->{int(b['self'] != b['both'])}"] += 1
        if a['self'] == b['self'] and a['both'] == b['both'] and a['self'] != a['both']:
            stable[a['both']].append((a,b))
    targets = {}
    for target, rows in stable.items():
        routes = {}
        for v in CANDIDATES:
            counts = Counter(f'{int(a[v] == target)}->{int(b[v] == target)}' for a,b in rows)
            routes[v] = {k:counts[k] for k in ('1->1','1->0','0->1','0->0')}
        targets[target] = dict(unique_starts=len(rows), routes=routes)
    return dict(unique_starts=len(twins), eligible_in_each_load=dict(eligibility), same_changed_reference=targets)


def score(out):
    src = out/'sources'
    runtime = read(out/'runtime.json')
    assert read(src/DESIGN_FILE) == DESIGN == read(out/'design.json')
    assert all(sha(src/n) == h == sha(PACKET/n) for n,h in runtime['sources'].items())
    assert digest(runtime['checkpoint']) == parent.BASE['checkpoint_manifest_sha256']
    check_freeze(src)
    for study in parent.STUDIES.values():
        assert read(src/study['task_design']) == parent.TASK and sha(src/parent.TASK['bddl']) == parent.TASK['bddl_sha256']
        check_donors(src, study)
    entries = sessions()
    check_sessions(out, entries, [1,2])
    def order(e):
        return e['arm'], e['mode'], e['view'], e['key']
    assert [order(e) for e in read(out/'block-1.json')] == [order(e) for e in reversed(read(out/'block-2.json'))]
    loads = read(out/'loads.json')
    assert [r['block'] for r in loads] == [1,2] and all(r['empty_before_load'] for r in loads) and loads[0]['cache'] != loads[1]['cache']
    assert loads[0]['started'] < loads[0]['closed'] <= loads[1]['started'] < loads[1]['closed']
    keys = read(out/'rng.json')
    assert digest(keys) == DESIGN['rng_sha256']
    qual, _ = check_starts(out)
    geo = {l:contact_geometry(qual['geometry'][str(l)]) for l in parent.STUDIES}
    preps = {(a,m):tape_for(out,a,m) for a in parent.LAYOUT for m in parent.MODES}
    historical = ARCHIVE.with_name('verification.json')
    assert sha(historical) == DESIGN['parent_verification_sha256']
    previous = read(historical)['paths_by_session']
    paths, prefixes, index = {}, {}, defaultdict(dict)
    seen, raster = set(), []
    doses, swapped, pixels = defaultdict(Counter), defaultdict(Counter), defaultdict(list)
    host_widths = []
    history = defaultdict(list)
    for name, e in entries.items():
        arm, mode, view = e['arm'], e['mode'], e['view']
        info, pre, exposure, retries = path_record(out, e, geo[e['layout']], preps, keys, seen)
        paths[name], prefixes[name] = info, pre
        index[e['layout'],mode,arm,e['block'],e['key']][view] = name
        raster.extend(retries)
        doses[view]['/'.join(map(str, info['dose']))] += 1
        for i,d in zip(QUERIES, exposure, strict=True):
            host_widths.append(d['host_mm'])
            for cam in d['selected']:
                swapped[view][str(i)+'/'+cam] += 1
                pixels[str(i)+'/'+cam].append(d['changed'][cam])
        if view in ('self','both'):
            history[(e['layout'],mode,view)].append((info,previous[name]))
    assert len(index) == 128 and all(set(v) == set(ROUTES) for v in index.values())
    six = {k:{v:paths[n] for v,n in names.items()} for k,names in index.items()}
    cells = {k:make_cell(six[k], {v:prefixes[n] for v,n in names.items()}) for k,names in index.items()}
    groups, postures, parent_controls = {}, {}, {}
    for layout in parent.STUDIES:
        for mode in parent.HOSTS:
            label = f'{layout}/{mode}'
            members = [k for k in cells if k[:2] == (layout,mode)]
            groups[label] = aggregate([cells[k] for k in members], [six[k] for k in members])
            for arm in parent.STUDIES[layout]['arms']:
                for block in (1,2):
                    postures[f'{label}/{arm}/b{block}'] = profile([cells[k] for k in members if k[2:4] == (arm,block)])
            parent_controls[label] = {v:agreement(history[layout,mode,v]) for v in ('self','both')}
    groups['all'] = aggregate(list(cells.values()), list(six.values()))
    twins = [(k, (*k[:3],2,k[-1])) for k in index if k[3] == 1]
    def signature(t):
        return ('controls_agree',) if t['self'] == t['both'] else tuple(v for v in CANDIDATES if t[v] == t['both'])
    reloads = dict(paths=agreement([(six[k][v],six[l][v]) for k,l in twins for v in ROUTES]),
                   sextets=len(twins), same_eligibility=sum((cells[k]['targets']['both'] != cells[k]['targets']['self']) ==
                   (cells[l]['targets']['both'] != cells[l]['targets']['self']) for k,l in twins),
                   same_match_pattern=sum(signature(cells[k]['targets']) == signature(cells[l]['targets']) for k,l in twins),
                   paired_targets=repeat_by_target(twins,cells))
    return dict(paths=len(entries), queries=sum(e['queries'] for e in entries.values()), sextets=len(cells),
                groups=groups, posture_load=postures, parent_controls=parent_controls, reloads=reloads,
                actual_doses=dict(doses), delivered_frames=dict(swapped), changed_pixels={k:numbers(v) for k,v in pixels.items()},
                unchanged_host_width_mm=numbers(host_widths), raster_retries=len(raster), max_retry_pixels=max(raster,default=0),
                actual_swapped_queries=sum(len(p['exchanged']) for p in paths.values()),
                shortened_paths=sum(paths[n]['exchanged'] != INDICES[e['view']] for n,e in entries.items()),
                sextets_by_start={'/'.join(map(str,k)):c for k,c in cells.items()}, paths_by_session=paths)
