"""Recount preparation eligibility from primitive geometry, wire receipts and fixed limits."""
import argparse
import json
import math
from pathlib import Path
import shutil

from drawer_heldout_gate import DESIGN, DESIGN_FILE, sessions
from inside import write_json
from verify_atomic import PACKET, read
from verify_middle_aperture import check_destinations
from verify_stove import sha
from verify_stove_layouts import digest
from verify_stove_pose import PLAN, angle, check_receipts, pose_error, preparation_metrics

ANALYSIS = ('drawer_heldout_gate_verify.py',)


def hold_metrics(tape):
    start, samples = tape['handoff'], tape['stationary']
    assert len(samples) == 20
    poses = [pose_error(s['tool'], start['tool']) for s in samples]
    maxima = {k: max(p[k] for p in poses) for k in poses[0]}
    maxima['object_mm'] = 1000 * max(math.dist(v[:3], s['objects'][n][:3])
                                     for s in samples for n, v in start['objects'].items())
    maxima['object_deg'] = max(angle(v[3:], s['objects'][n][3:])
                              for s in samples for n, v in start['objects'].items())
    maxima['drawer_mm'] = 1000 * max(abs(a-b) for s in samples for a, b in zip(s['joints'], start['upper']['joints']))
    middle_drift = max(abs(s['joints'][1] - start['upper']['joints'][1]) for s in samples)
    clear = all(not s['robot_contacts'] and not s['slide_contacts'] for s in samples)
    return dict(maximum=maxima, middle_drift_m=middle_drift, clear=clear,
                passed=clear and middle_drift <= .001 and all(v <= PLAN['limits'][k] for k, v in maxima.items()))


def score(out, install=False):
    assert read(out / 'design.json') == DESIGN
    assert sha(PACKET / DESIGN['starts_file']) == DESIGN['starts_sha256']
    source = read(out / 'sources' / DESIGN['source_file'])
    assert source == read(PACKET / DESIGN['source_file'])
    assert source['selected'] == DESIGN['layouts'] == [4, 5]
    assert source['previous_rows_verified'] == [0, 1, 2, 3]
    assert source['rows'] == 50 and source['shape'] == [50, 79]
    runtime = read(out / 'runtime.json')
    assert all(sha(out / 'sources' / n) == sha(PACKET / n) == h for n, h in runtime['sources'].items())
    assert digest(runtime['checkpoint']) == '3f7c1e54c7ddcac70682ab9a98470f4e2fb76cb8a9ee2c972500b0faf99cab19'
    assert len(runtime['checkpoint']) == 17
    if install:
        for n in ANALYSIS:
            shutil.copyfile(PACKET / n, out / 'sources' / n)
        write_json(out / 'analysis_sources.json', {n: sha(PACKET / n) for n in ANALYSIS})
    assert read(out / 'analysis_sources.json') == {n: sha(PACKET / n) for n in ANALYSIS}
    assert all(sha(out / 'sources' / n) == sha(PACKET / n) for n in ANALYSIS)
    entries = sessions()
    assert read(out / 'sessions.json') == entries
    assert read(out / 'opening-plan.json') == list(entries.values())
    assert set(entries) == {p.stem for p in (out / 'paths').glob('*.json')}
    assert set(entries) == {p.stem for p in (out / 'receipts').glob('*.jsonl')}
    assert set(entries) == {p.stem for p in (out / 'preparation').glob('*.json')}
    rng = read(out / 'rng.json')
    assert digest(rng) == DESIGN['rng_sha256']
    seen, values = set(), {}
    for name, entry in entries.items():
        path = read(out / 'paths' / (name + '.json'))
        prep = read(out / 'preparation' / (name + '.json'))
        assert path['session'] == prep['arm'] == name
        assert path['layout'] == prep['layout'] == entry['layout']
        assert path['seed'] == prep['seed'] == entry['key']
        assert prep['geometry'] == path['geometry'] and prep['common'] == path['common']
        assert prep['donor_physics'] == path['final_physics']
        assert prep['start'] == {k:v for k,v in path['rows'][-1].items() if k != 'action'}
        assert len(path['rows']) == 160 and len(prep['rows']) == len(prep['actions']) == 60
        assert [len(a) for a in prep['actions']] == [7]*8 + [8]*52
        assert all(a[-1] == -1. and all(math.isfinite(v) and abs(v) <= 1 for v in a) for a in prep['actions'])
        check_receipts(out, entry, path, rng, seen, path['queries'][0])
        assert path['queries'][0]['physics'] == path['initial_physics']
        assert prep['first']['state'][:3] == prep['handoff']['tool']['xyz']
        assert prep['first']['state'][-2:] == prep['handoff']['tool']['fingers']
        geometry = path['geometry']
        all_scenes = [path['initial'], *path['rows'], *prep['rows'], prep['handoff']]
        check_destinations([r['upper'] for r in all_scenes], geometry)
        for r in all_scenes:
            u, s = r['upper'], r['stove']
            touch = any(g in geometry['middle'] for _,g in u['gripper_pairs'])
            assert s['drawer_joints'] == u['joints'] and s['drawer_contact'] == touch
            assert s['drawer_open'] == u['middle_open'] == (u['joints'][1] < geometry['open_below_m'])
        opening = [r['upper']['joints'][1] for r in [path['initial'], *path['rows']]]
        contact_ticks = [i+1 for i,r in enumerate(path['rows'])
                         if any(g in geometry['middle'] for _,g in r['upper']['gripper_pairs'])]
        native_open = path['rows'][-1]['upper']['middle_open']
        first_open = next((i for i,x in enumerate(opening) if x < geometry['open_below_m']), None)
        measured = geometry['slides']['middle']['closed'] - prep['handoff']['upper']['joints'][1]
        assert measured == prep['width_m']
        original = preparation_metrics(prep)
        stationary = hold_metrics(prep)
        checks = dict(moving_drawer_contact=bool(contact_ticks), endpoint_middle_open=native_open,
                      original_return=original['passed'],
                      full_width=abs(measured - DESIGN['full_width_m']) <= DESIGN['full_width_tolerance_m'],
                      native_controller=prep['native_controller_restored'], stationary=stationary['passed'])
        values[name] = dict(layout=entry['layout'], seed=entry['key'],
                           initial_physics=path['initial_physics'], donor_physics=path['final_physics'],
                           returned_physics=prep['first']['physics'],
                           initial_opening_mm=1000*opening[0], donor_opening_mm=-1000*opening[-1],
                           max_opening_mm=-1000*min(opening), return_opening_mm=1000*measured,
                           first_contact_control=contact_ticks[0] if contact_ticks else None,
                           contact_controls=len(contact_ticks), first_open_control=first_open,
                           opening_at_8s=native_open, original_return=original, stationary=stationary,
                           checks=checks, failures=[k for k,v in checks.items() if not v], eligible=all(checks.values()))
    passed = sum(v['eligible'] for v in values.values())
    return dict(status='READY_FOR_SCENE_QUALIFICATION' if passed == 4 else 'PREPARATION_FAILED',
                source=source, assigned=4, eligible=passed, eligible_by_layout={str(l):sum(v['eligible'] for v in values.values() if v['layout']==l) for l in DESIGN['layouts']},
                upper_task_inferences=0, planned_upper_paths=640, receipts=128, executed_opening_controls=640,
                return_controls=240, stationary_controls=80, source_files=len(runtime['sources']),
                analysis_sources=read(out / 'analysis_sources.json'), checkpoint_files=17,
                renderer=next(iter(read(out / 'preparation' / (n + '.json'))['renderer'] for n in entries)),
                loads=read(out / 'load.json'), paths=values)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('folder', type=Path)
    ap.add_argument('--install', action='store_true')
    args = ap.parse_args()
    result = score(args.folder, args.install)
    if args.install:
        write_json(args.folder / 'verification.json', result)
    else:
        assert result == read(args.folder / 'verification.json')
    print(json.dumps(result, indent=2))
