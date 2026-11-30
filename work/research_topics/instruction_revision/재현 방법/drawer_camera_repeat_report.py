"""Recount and archive camera repetition versus alternation with resumable physical evidence."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil
import subprocess
import sys

from drawer_camera_repeat_audit import rerender_path
from drawer_camera_order_report import check_proof, checksums, combine, unpack, write_blocks
from drawer_camera_repeat import CAMERAS, CHANNELS, DESIGN, PACKET, ROUTES, SCRIPT, parent, sessions
from drawer_camera_repeat_score import score
from inside import write_json
from verify_atomic import read
from verify_stove import sha
from verify_stove_layouts import check_replayed_paths, replay

SOURCES = ('drawer_camera_repeat_score.py', 'drawer_camera_repeat_report.py', 'plot_drawer_camera_repeat.py',
           'drawer_camera_repeat_audit.py', 'drawer_camera_order_score.py', 'drawer_camera_order_audit.py', 'drawer_camera_order_report.py', 'archive_aperture.py')


def source_manifest(out, install):
    manifest = {n: sha(PACKET / n) for n in SOURCES}
    if install:
        (out / 'audit').mkdir(exist_ok=True)
        for n in manifest:
            shutil.copyfile(PACKET / n, out / 'sources' / n)
        write_json(out / 'audit/analysis_sources.json', manifest)
    assert read(out / 'audit/analysis_sources.json') == manifest
    assert all(sha(out / 'sources' / n) == h for n, h in manifest.items())


def check_samples(out, entries):
    samples = read(out/'audit/pixel_checks.json')
    assert set(samples) == {n for n,e in entries.items() if e['key'] == 0 and e['block'] == 1}
    rows = []
    for n,pair in samples.items():
        e = entries[n]
        tape = read(out/'paths'/(n+'.json'))
        assert [r['query'] for r in pair] == [0, 1, 2, 3]
        for r in pair:
            q = tape['queries'][r['query']]
            assert r['physics'] == q['physics'] and r['selected'] == q['render']['selected']
            assert r['selected'] in ([],CHANNELS[ROUTES[e['view']][r['query']]])
            assert r['wire_match'] == (r['delivered'] == q['render']['sent'])
            exact = r['wire_match'] and r['native'] == q['live'] and (not r['selected'] or r['narrow'] == q['render']['narrow_rgb'])
            assert r['exact'] == exact and 1 <= r['attempts'] <= 8
            rows.append(r)
    return dict(paths=len(samples), queries=len(rows), matched_wire=sum(r['wire_match'] for r in rows), exact=sum(r['exact'] for r in rows))


def check_restored_schedules(out):
    checks = read(out/'audit/schedule_checks.json')
    bank = read(out/'camera_inputs.json')['images']
    history = read((PACKET / DESIGN['parent']).with_name('verification.json'))['paths_by_session']
    assert set(checks) == {f'{a}/{m}' for a in parent.LAYOUT for m in parent.HOSTS}
    start_queries = after_contact = 0
    for key, check in checks.items():
        arm,mode = key.split('/')
        start = parent.tape_for(out,arm,mode)
        assert check['start_physics'] == start['first']['physics'] and check['parent_path'] == f'{arm}-{mode}.self-b1-s0'
        donor = history[check['parent_path']]
        assert check['contact_tick'] == donor['contact_tick'] and '+'.join(check['contact_targets']) == donor['contact']
        planned = {}
        for v,pattern in ROUTES.items():
            for i,route in enumerate(pattern):
                label = f'{v}/{i}'
                selected = CHANNELS[route]
                planned[label] = selected
                r = check['at_start'][label]
                assert r['physics'] == check['start_physics'] and r['native'] == bank[arm][mode] and r['selected'] == selected
                assert r['sent'] == {c:bank[arm][parent.alternate(mode) if c in selected else mode][c] for c in CAMERAS}
                start_queries += 1
        assert set(check['at_start']) == set(planned) and set(check['after_contact']) == {n for n,c in planned.items() if c and int(n.rsplit('/',1)[1]) >= 2}
        for r in check['after_contact'].values():
            assert r['physics'] == check['contact_physics'] and not r['selected'] and r['sent'] == r['native']
            after_contact += 1
    return dict(starts=len(checks), scheduled_start_queries=start_queries, suppressed_after_real_contact=after_contact)


def pixel_checks(out):
    selected = {n: e for n, e in sessions().items() if e['key'] == 0 and e['block'] == 1}
    with ThreadPoolExecutor(max_workers=3) as pool:
        def one(name):
            command = [sys.executable, str(PACKET / 'drawer_camera_repeat_report.py'), str(out), name]
            result = subprocess.run(command, capture_output=True, text=True, check=True, timeout=180)
            import json
            return name, json.loads(result.stdout.strip().splitlines()[-1])
        samples = dict(pool.map(one, selected))
    write_json(out / 'audit/pixel_checks.json', samples)
    return check_samples(out, sessions())


def evaluate(out, install=False):
    source_manifest(out, install)
    result = score(out)
    result['sampled_renders'] = check_samples(out, sessions())
    result['schedule_checks'] = check_restored_schedules(out)
    return result


def physical_replay(out):
    entries = sessions()
    result = replay(out, script=SCRIPT, entries=entries, workers=6)
    check_replayed_paths(out, result, entries, {})
    return result


def pack(raw, destination):
    assert destination is not None and not destination.exists()
    result = read(raw / 'verification.json')
    assert evaluate(raw) == result
    stage = destination.with_name('.' + destination.name + '.partial')
    if not stage.exists():
        stage.mkdir()
        write_blocks(raw, stage, sessions())
        shutil.copyfile(raw / 'verification.json', stage / 'verification.json')
    assert read(stage / 'verification.json') == result
    first = read(raw / 'raw_replay.json') if (raw / 'raw_replay.json').is_file() else physical_replay(raw)
    check_replayed_paths(raw, first, sessions(), {})
    first['runs'].sort(key=lambda run: run['session'])
    assert [run['session'] for run in first['runs']] == sorted(sessions())
    checkpoint = stage / 'archive_replay.pending.json'
    # This checkpoint survives a reporting error and is bound to the exact source archives.
    # It is removed only after the equivalent combined proof has been checked.
    with unpack(stage) as restored:
        assert evaluate(restored) == result
        block_hashes = {name: sha(stage / name) for name in ('model-1.tar.xz', 'model-2.tar.xz')}
        if checkpoint.exists():
            saved = read(checkpoint)
            assert saved['blocks'] == block_hashes
            second = saved['report']
            check_replayed_paths(restored, second, sessions(), {})
        else:
            print('Recounted archived camera-repeat data. Replaying all stored commands.', flush=True)
            second = physical_replay(restored)
            write_json(checkpoint, dict(blocks=block_hashes, report=second))
        second['runs'].sort(key=lambda run: run['session'])
        write_json(stage / 'physical_replay.json', combine(first, second, stage))
        check_proof(stage, restored, sessions())
    checkpoint.unlink()
    (stage / 'SHA256SUMS').write_text(''.join(f'{h}  {n}\n' for n, h in checksums(stage).items()))
    stage.rename(destination)


def process(folder, stage, output):
    if stage == 'pack':
        pack(folder, output)
        return
    with unpack(folder) as out:
        if stage == 'score':
            assert out == folder
            (out / 'audit').mkdir(exist_ok=True)
            result = evaluate(out, install=True)
            write_json(out / 'verification.json', result)
        else:
            result = evaluate(out)
            assert result == read(folder / 'verification.json')
            if (folder / 'physical_replay.json').is_file():
                check_proof(folder, out, sessions())
            if stage == 'replay':
                assert output is not None and not output.exists()
                write_json(output, physical_replay(out))
    print('Verified', result['paths'], 'paths and', result['queries'], 'policy receipts', flush=True)


if __name__ == '__main__':
    import json
    out, name = Path(sys.argv[1]), sys.argv[2]
    if name == '--pixels':
        (out / 'audit').mkdir(exist_ok=True)
        print(json.dumps(pixel_checks(out)))
    else:
        print(json.dumps(rerender_path(out, sessions()[name])))
