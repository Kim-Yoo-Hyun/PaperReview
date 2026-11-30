"""Verify observations and geometry, then compare upper placements within matched starts."""
from collections import Counter, defaultdict
from itertools import combinations
import json
from zipfile import ZipFile

import numpy as np

from drawer_bowl_position import agreement
from drawer_camera_order_audit import geometry_reader
from drawer_camera_order_score import make_cell
from drawer_camera_placement import DESIGN, DESIGN_FILE, INDICES, ROUTES, check_starts, parent, sessions
from drawer_view_duration import behavior_record, numbers, rendered_inputs
from drawer_width import tape_for
from verify_atomic import CAMERAS, PACKET, read
from verify_middle_aperture import check_donors, check_sessions, contact_geometry, path_outcomes
from verify_stove import sha
from verify_stove_layouts import check_freeze, digest

METRICS = ('top15', 'top30', 'supported15', 'supported30')


def placement_pairs(pairs, metric):
    counts = Counter((a[metric], b[metric]) for a, b in pairs)
    return dict(pairs=len(pairs), retained=counts[True, True], lost=counts[True, False],
                gained=counts[False, True], neither=counts[False, False])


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
                  actions=digest(actions[:10]), window=window)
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


def summarize(cases, cells):
    outcomes = {v: {f: dict(Counter(p[v][f] for p in cases)) for f in ('contact', 'at15', 'at30')} for v in ROUTES}
    upper = {v: {f: sum(p[v][f] for p in cases)
                 for f in (*METRICS, 'support_at15', 'support_at30', 'released15', 'released30')} for v in ROUTES}
    pairs = {v: {f: placement_pairs([(p['both'], p[v]) for p in cases], f) for f in METRICS} for v in ROUTES}
    comparisons = {a + '/' + b: {f: placement_pairs([(p[a], p[b]) for p in cases], f) for f in METRICS}
                   for a, b in combinations(ROUTES, 2)}
    poses = {k: {f: sum(c['pose_pairs'][k][f] for c in cells) if f.startswith('same_')
                else numbers([c['pose_pairs'][k][f] for c in cells]) for f in cells[0]['pose_pairs'][k]}
             for k in cells[0]['pose_pairs']}
    return dict(sextets=len(cases), upper=upper, paired_to_full=pairs, comparisons=comparisons, outcomes=outcomes,
                prefixes={k: sum(c['prefix'][k] for c in cells) for k in cells[0]['prefix']}, pose_pairs=poses,
                destinations_15_to_30={v: dict(Counter(p[v]['at15'] + '->' + p[v]['at30'] for p in cases)) for v in ROUTES},
                supported_15_to_30={v: dict(Counter(str(int(p[v]['supported15'])) + '->' +
                                                 str(int(p[v]['supported30'])) for p in cases)) for v in ROUTES})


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
    historical = (PACKET / DESIGN['historical']).with_name('verification.json')
    assert sha(historical) == DESIGN['historical_verification_sha256']
    previous = read(historical)['paths_by_session']
    historical_paths = {}
    paths, prefixes, wire_prefixes, first_states, index = {}, {}, {}, {}, defaultdict(dict)
    seen, raster, widths = set(), [], []
    doses, pixels, history = defaultdict(Counter), defaultdict(list), defaultdict(list)
    with geometry_reader() as (raw_path, archive):
        assert json.loads(archive.read('rng.json')) == keys
        historical_upper = Counter()
        with ZipFile(PACKET / DESIGN['historical']) as prior_archive:
            prior_entries = json.loads(prior_archive.read('sessions.json'))
            for name, entry in prior_entries.items():
                if entry['view'] != 'four':
                    continue
                measured, _ = raw_path(prior_archive.read, entry, geometry[str(entry['layout'])], keys)
                assert all(previous[name][k] == v for k, v in measured.items())
                rows = json.loads(prior_archive.read('paths/' + name + '.json'))['rows']
                historical_upper['paths'] += 1
                for seconds in (15, 30):
                    end = seconds * 20 - entry['lead']
                    tail = rows[end - parent.TASK['release_window']:end]
                    historical_upper['top' + str(seconds)] += measured['at' + str(seconds)] == 'top'
                    supported = bool(tail[-1]['bowl_top_pairs']) and all(r['bowl_in'] and not r['bowl_contact'] for r in tail)
                    historical_upper['supported' + str(seconds)] += supported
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
            if view == 'both':
                prior_name = name.replace('.both-', '.four-')
                prior = previous[prior_name]
                history[layout, mode].append((info, prior))
                historical_paths[name] = dict(session=prior_name, previous={f: prior[f] for f in ('contact', 'at15', 'at30')})
    assert len(index) == 128 and all(set(v) == set(ROUTES) for v in index.values())
    cases = {k: {v: paths[n] for v, n in names.items()} for k, names in index.items()}
    cells = {k: make_cell(cases[k], {v: prefixes[n] for v, n in names.items()}) for k, names in index.items()}
    for k, names in index.items():
        ps = [wire_prefixes[n] for n in names.values()]
        # This includes both complete server receipts, their random keys, and ten executed controls.
        cells[k]['same_prefix_receipts'] = all(p == ps[0] for p in ps)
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
    groups['all'] = summarize(list(cases.values()), list(cells.values()))
    for label, members in [('matched_prefix', [k for k, c in cells.items() if c['same_prefix_receipts'] and
                            all(c['prefix'][f] for f in ('q2_physics', 'q2_proprio', 'q2_tool', 'q2_native'))]),
                           ('full_dose', [k for k, names in index.items() if all(paths[n]['exchanged'] == INDICES[v] for v, n in names.items())])]:
        groups[label] = summarize([cases[k] for k in members], [cells[k] for k in members]) if members else dict(sextets=0)
    twins = [(n, n.replace('-b1-s', '-b2-s')) for n in entries if '-b1-s' in n]
    states = [(first_states[a], first_states[b]) for a, b in twins]
    reloads = dict(outcomes=agreement([(paths[a], paths[b]) for a, b in twins]),
                   same_first_input_rng=sum(a[:4] == b[:4] for a, b in states),
                   same_first_reply=sum(a[4] == b[4] for a, b in states),
                   max_first_action_delta=max(float(np.abs(np.asarray(a[5]) - b[5]).max()) for a, b in states),
                   upper_by_view={v: placement_pairs([(paths[a], paths[b]) for a, b in twins if entries[a]['view'] == v], 'top30') for v in ROUTES})
    # Rebuild the published primary table from the independently checked path labels.
    for view in ROUTES:
        direct = Counter((paths[names['both']]['at30'] == 'top', paths[names[view]]['at30'] == 'top') for names in index.values())
        reported = groups['all']['paired_to_full'][view]['top30']
        assert [direct[a, b] for a, b in ((True, True), (True, False), (False, True), (False, False))] == [reported[k] for k in ('retained', 'lost', 'gained', 'neither')]
    return dict(paths=len(entries), queries=sum(e['queries'] for e in entries.values()), sextets=len(cases),
                groups=groups, posture_load=detail, historical_full={'/'.join(map(str, k)): agreement(v) for k, v in history.items()},
                historical_paths=historical_paths, historical_upper=dict(historical_upper),
                reloads=reloads, actual_doses=dict(doses), actual_frames=sum(sum(p['dose']) for p in paths.values()),
                actual_swapped_queries=sum(len(p['exchanged']) for p in paths.values()),
                shortened_paths=sum(paths[n]['exchanged'] != INDICES[e['view']] for n, e in entries.items()),
                host_width_mm=numbers(widths), changed_pixels={k: numbers(v) for k, v in pixels.items()},
                raster_retries=len(raster), max_retry_pixels=max(raster, default=0),
                sextets_by_start={'/'.join(map(str, k)): c for k, c in cells.items()}, paths_by_session=paths)
