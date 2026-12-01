"""Recount the wrist-cue timing factorial and upper placement from raw geometry."""
from collections import Counter, defaultdict
from itertools import combinations
import json
import math

import numpy as np

from drawer_bowl_position import agreement
from drawer_camera_order_audit import geometry_reader
from drawer_camera_order_score import pair_before_second, rotation_delta
from drawer_camera_order_report import unpack
from drawer_wrist_timing import DESIGN, DESIGN_FILE, INDICES, ROUTES, check_starts, parent, sessions
from drawer_view_duration import behavior_record, numbers, LIMIT, LEVELS, PERIOD, targets
from drawer_width import tape_for
from verify_atomic import CAMERAS, PACKET, read
from verify_middle_aperture import check_donors, check_sessions, contact_geometry, path_outcomes
from verify_stove import sha
from verify_stove_layouts import check_freeze, digest

METRICS = ('top15', 'top30', 'supported15', 'supported30')
SHARED = DESIGN['historical_views']
REFERENCE = 'both'
LATE_PAIRS = dict(without_early=('wrist_none', 'wrist_late'), with_early=('wrist_early', 'both'))


def placement_pairs(pairs, metric):
    counts = Counter((a[metric], b[metric]) for a, b in pairs)
    return dict(pairs=len(pairs), retained=counts[True, True], lost=counts[True, False],
                gained=counts[False, True], neither=counts[False, False])


def rendered_inputs(tape, e, prep, other, geometry, indices=INDICES):
    drawer = e['mode'].split('-')[1]
    pos = LEVELS.index(drawer)
    handoff = prep['handoff']['upper']
    assert not (set(targets(handoff, geometry)) - {'other'})
    rows = [handoff, *tape['rows']]
    sent, exchanged = {}, []
    for i, q in enumerate(tape['queries']):
        if i >= LIMIT:
            assert 'render' not in q and 'sent' not in q
            continue
        r = q['render']
        attempts = r.get('mismatches', [])
        reacquired = r.get('native_reacquisitions', 0)
        assert 0 <= reacquired <= 2 and 4*reacquired <= len(attempts) < 4*(reacquired+1)
        for j, attempt in enumerate(attempts):
            assert attempt['observation'] == j//4 and any(attempt['pixels'].values())
            assert all((attempt['pixels'][c] > 0) == (attempt['native'][c] != attempt['detached'][c]) for c in CAMERAS)
            if attempt['observation'] == reacquired:
                assert attempt['native'] == q['live']
        stopped = any(set(targets(row, geometry)) - {'other'} for row in rows[:i * PERIOD + 1])
        active = i in indices[e['view']] and not stopped
        assert r['exchange'] == active
        assert r['host_after'] == q['physics'] and r['self_rgb'] == q['live']
        assert r['host_qpos'] == rows[i * PERIOD]['joints'][pos]
        assert r['render_qpos'] == (other['handoff']['upper']['joints'][pos] if active else r['host_qpos'])
        assert set(r['sent']) == set(r['changed_pixels']) == set(CAMERAS)
        for c in CAMERAS:
            assert 0 <= r['changed_pixels'][c] <= 224**2
            assert (r['changed_pixels'][c] > 0) == (r['sent'][c] != q['live'][c])
        if active:
            exchanged.append(i)
        else:
            assert r['sent'] == q['live']
        if i == 0:
            selected = parent.CHANNELS[ROUTES[e['view']][0]] if active else []
            expected = {c: (other if c in selected else prep)['first']['live'][c] for c in CAMERAS}
            assert q['live'] == prep['first']['live'] and r['sent'] == expected
        for retry in r.get('reference_retries', []):
            assert i == 0 and len(r['reference_retries']) < 8
            assert all(retry[k] == r[k] for k in ('host_after', 'host_qpos', 'render_qpos'))
            assert (retry['self_rgb'], retry['sent']) != (r['self_rgb'], r['sent'])
        sent[q['tick']] = r['sent']
    return sent, exchanged


def record(out, entry, geometry, preps, keys, seen):
    arm, mode, view = entry['arm'], entry['mode'], entry['view']
    host, other = preps[arm, mode], preps[arm, parent.alternate(mode)]
    tape = read(out / 'paths' / (entry['session'] + '.json'))
    sent, active = rendered_inputs(tape, entry, host, other, geometry, INDICES)
    values, _ = path_outcomes(out, entry, host, geometry, keys, seen, sent_by_tick=sent, tape=tape)
    info = behavior_record(values, tape, active)
    actions = info.pop('controls')
    info.update(first_20_sha256=digest(actions), final_physics=tape['final_physics'])
    for seconds in (15, 30):
        measured = values[str(seconds * 20)]
        info['top' + str(seconds)] = measured['top_in']
        info['support_at' + str(seconds)] = measured['top_supported']
        info['released' + str(seconds)] = measured['top_released']
        info['supported' + str(seconds)] = measured['top_supported'] and measured['top_released']
    follow = tape['rows'][300 - entry['lead']:600 - entry['lead']]
    info['upper15_first_exit_tick'] = next((301 - entry['lead'] + i for i, r in enumerate(follow) if not r['bowl_in']), None) if info['top15'] else None
    info['released15_first_recontact_tick'] = next((301 - entry['lead'] + i for i, r in enumerate(follow) if r['bowl_contact']), None) if info['supported15'] else None
    window, dose, raster = [], [], []
    for i, q in enumerate(tape['queries'][:4]):
        r = q['render']
        selected = parent.CHANNELS[ROUTES[view][i]] if i in active else []
        parent.check_routing(r, q['live'], selected)
        dose.append(dict(selected=selected, changed=r['changed_pixels'], host_mm=-1000 * r['host_qpos']))
        for attempt in [*r.get('reference_retries', []), r]:
            raster.extend(max(m['pixels'].values()) for m in attempt.get('mismatches', []))
        if i >= 2:
            tool = q['tool']
            rotation = np.asarray(tool['rotation'])
            assert rotation.shape == (3, 3) and np.allclose(rotation.T @ rotation, np.eye(3), atol=1e-8)
            assert np.linalg.det(rotation) > .999999 and tool['fingers'] == q['state'][-2:]
            window.append(dict(tool=tool, bowl_xyz=tape['rows'][i * 5 - 1]['bowl_xyz'], physics=q['physics'],
                               native=q['live'], narrow=r['narrow_rgb'], sent=r['sent'], state=q['state'],
                               actions=q['reply'][:5]))
        else:
            assert 'tool' not in q
    info['dose'] = [len(d['selected']) for d in dose]
    prefix = dict(inputs=digest([(q['physics'], q['state'], q['render']['sent']) for q in tape['queries'][:2]]),
                  actions=digest(actions[:10]), window=window,
                  initial={k:tape['queries'][0][k] for k in ('physics','state','live')})
    return info, prefix, dose, raster, tape


def independent_path(raw_path, out, entry, geometry, keys, info, tape):
    measured, prefix = raw_path(lambda n: (out / n).read_bytes(), entry, geometry, keys)
    assert all(info[k] == v for k, v in measured.items()), entry['session']
    for seconds in (15, 30):
        stop = seconds * 20 - entry['lead']
        tail = tape['rows'][stop - parent.TASK['release_window']:stop]
        last = tail[-1]
        grip_free = all(not any(g in geometry['bowl'] for _, g in row['gripper_pairs']) for row in tail)
        support = any(a in geometry['bowl'] and b in geometry['top'] for a, b in last['bowl_top_pairs'])
        assert info['supported' + str(seconds)] == (support and grip_free and all(r['bowl_in'] for r in tail))
        assert info['support_at' + str(seconds)] == (support and last['bowl_in'])
        assert info['released' + str(seconds)] == (grip_free and all(r['bowl_in'] for r in tail))
        assert info['top' + str(seconds)] == last['bowl_in']
    first = 300 - entry['lead']
    later = list(enumerate(tape['rows'][first:600 - entry['lead']], first + 1))
    exits = [tick for tick, row in later if not row['bowl_in']]
    touches = [tick for tick, row in later if any(g in geometry['bowl'] for _, g in row['gripper_pairs'])]
    assert info['upper15_first_exit_tick'] == (exits[0] if info['top15'] and exits else None)
    assert info['released15_first_recontact_tick'] == (touches[0] if info['supported15'] and touches else None)
    wire = [json.loads(r) for r in (out / entry['receipts']).read_bytes().splitlines()]
    for i, (q, receipt) in enumerate(zip(tape['queries'], wire, strict=True)):
        touched = info['contact_tick'] is not None and info['contact_tick'] <= i * 5
        selected = parent.CHANNELS[ROUTES[entry['view']][i]] if i < 4 and not touched else []
        actual = [c for c in CAMERAS if q['live'][c] != receipt['rgb_sha256'][c]]
        assert actual == selected
        if i < 4:
            assert selected == q['render']['selected']
            assert all(receipt['rgb_sha256'][c] == (q['render']['narrow_rgb'] if c in selected else q['live'])[c] for c in CAMERAS)
        if i in (2, 3):
            assert np.allclose(q['tool']['xyz_m'], receipt['proprioception'][:3], rtol=0, atol=1e-12)
    first = wire[0]
    state = (first['rgb_sha256'], first['proprioception'], first['rng_before'], first['rng_after'],
             first['actions_sha256'], tape['rows'][0]['action'])
    return prefix, state


def make_cell(infos, prefixes):
    starts = [p['initial'] for p in prefixes.values()]
    initial = {field: all(q[key] == starts[0][key] for q in starts)
               for field, key in [('physics', 'physics'), ('proprioception', 'state'), ('native_images', 'live')]}
    poses = {}
    for a, b in combinations(ROUTES, 2):
        pa, pb = prefixes[a], prefixes[b]
        qa, qb = pa['window'][0], pb['window'][0]
        ta, tb = qa['tool'], qb['tool']
        delta = 1000 * (np.asarray(tb['xyz_m']) - ta['xyz_m'])
        poses[a + '/' + b] = dict(pair_before_second(pa, pb),
            same_early_inputs=pa['inputs'] == pb['inputs'], same_early_controls=pa['actions'] == pb['actions'],
            same_q2_proprio=qa['state'] == qb['state'], same_q2_native=qa['native'] == qb['native'],
            same_q2_narrow=bool(qa['narrow']) and qa['narrow'] == qb['narrow'],
            q2_xyz_mm=1000 * math.dist(ta['xyz_m'], tb['xyz_m']),
            q2_dx_mm=float(delta[0]), q2_dy_mm=float(delta[1]), q2_dz_mm=float(delta[2]),
            q2_angle_deg=rotation_delta(ta['rotation'], tb['rotation']),
            q2_finger_max_mm=1000 * max(abs(x-y) for x,y in zip(ta['fingers'],tb['fingers'],strict=True)),
            q2_bowl_distance_delta_mm=1000 * (math.dist(tb['xyz_m'],qb['bowl_xyz'])-math.dist(ta['xyz_m'],qa['bowl_xyz'])))
    return dict(initial=initial, pose_pairs=poses, targets={v:d['contact'] for v,d in infos.items()})


def summarize(cases, cells):
    upper = {v: {m: sum(p[v][m] for p in cases)
                 for m in (*METRICS, 'support_at15', 'support_at30', 'released15', 'released30')} for v in ROUTES}
    paired = lambda reference: {v: {m: placement_pairs([(p[reference], p[v]) for p in cases], m) for m in METRICS} for v in ROUTES}
    conditional = {}
    for label, (a, b) in LATE_PAIRS.items():
        matched = []
        key = a + '/' + b if a + '/' + b in cells[0]['pose_pairs'] else b + '/' + a
        for paths, cell in zip(cases, cells, strict=True):
            d = cell['pose_pairs'][key]
            if cell['common_early_receipts'][label] and all(d[k] for k in (
                    'same_early_inputs', 'same_early_controls', 'same_q2_physics',
                    'same_q2_proprio', 'same_q2_native', 'same_q2_narrow')):
                matched.append((paths[a], paths[b]))
        conditional[label] = dict(reference=a, candidate=b, matched=len(matched),
                                  metrics={m: placement_pairs(matched, m) for m in METRICS})
    factorial = {}
    for metric in METRICS:
        absent = [int(p['wrist_late'][metric]) - int(p['wrist_none'][metric]) for p in cases]
        present = [int(p['both'][metric]) - int(p['wrist_early'][metric]) for p in cases]
        interaction = [b - a for a, b in zip(absent, present, strict=True)]
        factorial[metric] = dict(late_effect_without_early=sum(absent), late_effect_with_early=sum(present),
                                 interaction_sum=sum(interaction),
                                 interaction_counts=dict(sorted(Counter(map(str, interaction)).items())),
                                 interaction_mean=sum(interaction) / len(cases))
        assert sum(interaction) == upper['both'][metric] - upper['wrist_early'][metric] - upper['wrist_late'][metric] + upper['wrist_none'][metric]
    follow = {v: dict(upper15=sum(p[v]['top15'] for p in cases),
                     upper15_then_exited=sum(p[v]['upper15_first_exit_tick'] is not None for p in cases),
                     supported15=sum(p[v]['supported15'] for p in cases),
                     released15_then_recontacted=sum(p[v]['released15_first_recontact_tick'] is not None for p in cases),
                     recontacted_then_released30=sum(p[v]['released15_first_recontact_tick'] is not None and p[v]['supported30'] for p in cases)) for v in ROUTES}
    poses = {k: {f: sum(c['pose_pairs'][k][f] for c in cells) if f.startswith('same_') else numbers([c['pose_pairs'][k][f] for c in cells])
                 for f in cells[0]['pose_pairs'][k]} for k in cells[0]['pose_pairs']}
    return dict(quintets=len(cases), upper=upper, paired_to_full=paired(REFERENCE),
                comparisons={a+'/'+b: {m: placement_pairs([(p[a],p[b]) for p in cases],m) for m in METRICS} for a,b in combinations(ROUTES,2)},
                outcomes={v: {f: dict(Counter(p[v][f] for p in cases)) for f in ('contact','at15','at30')} for v in ROUTES},
                initial={k:sum(c['initial'][k] for c in cells) for k in cells[0]['initial']},
                common_early_receipts={label:sum(c['common_early_receipts'][label] for c in cells) for label in LATE_PAIRS},
                pose_pairs=poses, conditional_late_wrist=conditional, factorial=factorial, after15=follow,
                destinations_15_to_30={v:dict(Counter(p[v]['at15']+'->'+p[v]['at30'] for p in cases)) for v in ROUTES},
                supported_15_to_30={v:dict(Counter(str(int(p[v]['supported15']))+'->'+str(int(p[v]['supported30'])) for p in cases)) for v in ROUTES})


def score(out):
    src, runtime = out / 'sources', read(out / 'runtime.json')
    assert read(src / DESIGN_FILE) == DESIGN == read(out / 'design.json')
    assert all(sha(src / n) == h == sha(PACKET / n) for n, h in runtime['sources'].items())
    assert digest(runtime['checkpoint']) == parent.BASE['checkpoint_manifest_sha256']
    check_freeze(src)
    for study in parent.STUDIES.values():
        assert read(src / study['task_design']) == parent.TASK and sha(src / parent.TASK['bddl']) == parent.TASK['bddl_sha256']
        check_donors(src, study)
    entries = sessions()
    check_sessions(out, entries, [1, 2])
    order = lambda e: (e['arm'], e['mode'], e['view'], e['key'])
    assert [order(e) for e in read(out / 'block-1.json')] == [order(e) for e in reversed(read(out / 'block-2.json'))]
    loads = read(out / 'loads.json')
    assert [r['block'] for r in loads] == [1, 2] and all(r['empty_before_load'] for r in loads)
    assert loads[0]['cache'] != loads[1]['cache'] and loads[0]['started'] < loads[0]['closed'] <= loads[1]['started'] < loads[1]['closed']
    keys = read(out / 'rng.json')
    assert digest(keys) == DESIGN['rng_sha256']
    qualification, _ = check_starts(out)
    geometry = qualification['geometry']
    geo = {i: contact_geometry(geometry[str(i)]) for i in parent.STUDIES}
    preps = {(a, m): tape_for(out, a, m) for a in parent.LAYOUT for m in parent.MODES}
    historical = PACKET / DESIGN['historical']
    assert sha(historical / 'verification.json') == DESIGN['historical_verification_sha256']
    assert sha(historical / 'SHA256SUMS') == DESIGN['historical_manifest_sha256']
    previous = read(historical / 'verification.json')['paths_by_session']
    historical_paths = {}
    paths, prefixes, wire_prefixes, first_states, index = {}, {}, {}, {}, defaultdict(dict)
    seen, raster, widths = set(), [], []
    doses, pixels, history = defaultdict(Counter), defaultdict(list), defaultdict(list)
    with geometry_reader() as (raw_path, archive):
        assert json.loads(archive.read('rng.json')) == keys
        historical_upper = defaultdict(Counter)
        with unpack(historical) as prior:
            assert read(prior / 'rng.json') == keys
            for name, entry in read(prior / 'sessions.json').items():
                view = entry['view']
                if view not in SHARED.values():
                    continue
                new_view = next(v for v,old in SHARED.items() if old == view)
                new_name = name.replace('.'+view+'-', '.'+new_view+'-')
                renamed = dict(entry, view=new_view, session=new_name, receipts=entry['receipts'].replace(name,new_name))
                assert renamed == entries[new_name]
                measured, _ = raw_path(lambda n: (prior / n).read_bytes(), entry, geometry[str(entry['layout'])], keys)
                assert all(previous[name][k] == v for k, v in measured.items())
                rows = read(prior / 'paths' / (name + '.json'))['rows']
                historical_upper[view]['paths'] += 1
                for seconds in (15, 30):
                    end = seconds * 20 - entry['lead']
                    tail = rows[end - parent.TASK['release_window']:end]
                    upper = tail[-1]['bowl_in']
                    supported = bool(tail[-1]['bowl_top_pairs']) and all(r['bowl_in'] and not r['bowl_contact'] for r in tail)
                    assert upper == previous[name]['top' + str(seconds)] and supported == previous[name]['supported' + str(seconds)]
                    historical_upper[view]['top' + str(seconds)] += upper
                    historical_upper[view]['supported' + str(seconds)] += supported
        for name, entry in entries.items():
            layout, mode, arm, view = entry['layout'], entry['mode'], entry['arm'], entry['view']
            info, pre, exposure, retries, tape = record(out, entry, geo[layout], preps, keys, seen)
            wire_prefixes[name], first_states[name] = independent_path(raw_path, out, entry, geometry[str(layout)], keys, info, tape)
            paths[name], prefixes[name] = info, pre
            index[layout, mode, arm, entry['block'], entry['key']][view] = name
            raster.extend(retries)
            doses[view]['/'.join(map(str, info['dose']))] += 1
            for i, d in enumerate(exposure):
                widths.append(d['host_mm'])
                for camera in d['selected']:
                    pixels[str(i) + '/' + camera].append(d['changed'][camera])
            if view in SHARED:
                prior_name = name.replace('.'+view+'-', '.'+SHARED[view]+'-')
                prior = previous[prior_name]
                history[layout, mode, view].append((info, prior))
                historical_paths[name] = dict(session=prior_name, previous={f: prior[f] for f in ('contact', 'at15', 'at30')})
    assert len(index) == 128 and all(set(v) == set(ROUTES) for v in index.values())
    cases = {k: {v: paths[n] for v, n in names.items()} for k, names in index.items()}
    cells = {k: make_cell(cases[k], {v: prefixes[n] for v, n in names.items()}) for k, names in index.items()}
    for k, names in index.items():
        states = [first_states[n] for n in names.values()]
        cells[k]['initial']['rng'] = all(state[2:4] == states[0][2:4] for state in states)
        cells[k]['common_early_receipts'] = {label: wire_prefixes[names[a]] == wire_prefixes[names[b]] for label, (a, b) in LATE_PAIRS.items()}
        cells[k]['upper30'] = {v: p['top30'] for v, p in cases[k].items()}
    groups, detail = {}, {}
    for layout in parent.STUDIES:
        for mode in parent.HOSTS:
            members = [k for k in cases if k[:2] == (layout, mode)]
            groups[f'{layout}/{mode}'] = summarize([cases[k] for k in members], [cells[k] for k in members])
            for arm in parent.STUDIES[layout]['arms']:
                for block in (1, 2):
                    selected = [k for k in members if k[2:4] == (arm, block)]
                    detail[f'{layout}/{mode}/{arm}/b{block}'] = summarize([cases[k] for k in selected], [cells[k] for k in selected])
    for block in (1, 2):
        members = [k for k in cases if k[3] == block]
        groups[f'model_{block}'] = summarize([cases[k] for k in members], [cells[k] for k in members])
    groups['all'] = summarize(list(cases.values()), list(cells.values()))
    for label, members in [('matched_initial', [k for k,c in cells.items() if all(c['initial'].values())]),
                           ('full_dose', [k for k,names in index.items() if all(paths[n]['exchanged'] == INDICES[v] for v,n in names.items())])]:
        groups[label] = summarize([cases[k] for k in members],[cells[k] for k in members]) if members else dict(quintets=0)
    twins = [(n, n.replace('-b1-s', '-b2-s')) for n in entries if '-b1-s' in n]
    states = [(first_states[a], first_states[b]) for a, b in twins]
    reloads = dict(outcomes=agreement([(paths[a], paths[b]) for a, b in twins]),
                   same_first_input_rng=sum(a[:4] == b[:4] for a, b in states),
                   same_first_reply=sum(a[4] == b[4] for a, b in states),
                   max_first_action_delta=max(float(np.abs(np.asarray(a[5]) - b[5]).max()) for a, b in states),
                   upper_by_view={v: placement_pairs([(paths[a], paths[b]) for a, b in twins if entries[a]['view'] == v], 'top30') for v in ROUTES},
                   supported_by_view={v: placement_pairs([(paths[a], paths[b]) for a, b in twins if entries[a]['view'] == v], 'supported30') for v in ROUTES})
    # Rebuild the published primary table from the independently checked path labels.
    for view in ROUTES:
        direct = Counter((paths[names[REFERENCE]]['at30'] == 'top', paths[names[view]]['at30'] == 'top') for names in index.values())
        reported = groups['all']['paired_to_full'][view]['top30']
        assert [direct[a, b] for a, b in ((True, True), (True, False), (False, True), (False, False))] == [reported[k] for k in ('retained', 'lost', 'gained', 'neither')]
    return dict(paths=len(entries), queries=sum(e['queries'] for e in entries.values()), quintets=len(cases),
                groups=groups, posture_load=detail, historical_agreement={'/'.join(map(str, k)): agreement(v) for k, v in history.items()},
                historical_paths=historical_paths, historical_upper={v: dict(c) for v, c in historical_upper.items()},
                reloads=reloads, actual_doses=dict(doses), actual_frames=sum(sum(p['dose']) for p in paths.values()),
                actual_swapped_queries=sum(len(p['exchanged']) for p in paths.values()),
                shortened_paths=sum(paths[n]['exchanged'] != INDICES[e['view']] for n, e in entries.items()),
                host_width_mm=numbers(widths), changed_pixels={k: numbers(v) for k, v in pixels.items()},
                raster_retries=len(raster), max_retry_pixels=max(raster, default=0),
                quintets_by_start={'/'.join(map(str, k)): c for k, c in cells.items()}, paths_by_session=paths)
