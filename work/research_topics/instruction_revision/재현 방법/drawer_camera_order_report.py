"""Recompute measurements, losslessly bundle the two model loads, and verify both physical replays."""
from collections import defaultdict
from contextlib import contextmanager
import hashlib
from pathlib import Path
import shutil
import tarfile
import tempfile

from archive_aperture import rerender_differences
from drawer_camera_order import ARCHIVE, CAMERAS, CHANNELS, PACKET, QUERIES, ROUTES, SCRIPT, parent, sessions
from drawer_camera_order_audit import recount
from drawer_camera_order_score import score
from inside import write_json
from verify_atomic import read
from verify_stove import sha
from verify_stove_layouts import digest, check_replayed_paths, replay

BLOCKS = ('model-1.tar.xz','model-2.tar.xz')
FIGURE = 'drawer_camera_order.png'
ANALYSIS_SOURCES = ('drawer_camera_order_score.py','drawer_camera_order_audit.py','drawer_camera_order_report.py','plot_drawer_camera_order.py',
                    'archive_aperture.py')


def checksums(folder):
    return {p.name:sha(p) for p in sorted(folder.iterdir()) if p.is_file() and p.name != 'SHA256SUMS'}


@contextmanager
def unpack(folder):
    if not (folder/BLOCKS[0]).exists():
        yield folder
        return
    if (folder/'SHA256SUMS').is_file():
        manifest = {n:h for h,n in (v.split('  ',1) for v in (folder/'SHA256SUMS').read_text().splitlines())}
        assert manifest == checksums(folder)
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)
        for block in BLOCKS:
            with tarfile.open(folder/block,'r|xz') as archive:
                for member in archive:
                    name = Path(member.name)
                    assert member.isfile() and not name.is_absolute() and '..' not in name.parts
                    path = out/name
                    path.parent.mkdir(parents=True, exist_ok=True)
                    with path.open('xb') as dst, archive.extractfile(member) as src:
                        shutil.copyfileobj(src,dst)
        yield out


def source_manifest(out, install=False):
    manifest = {n:sha(PACKET/n) for n in ANALYSIS_SOURCES}
    if install:
        for n in manifest:
            shutil.copyfile(PACKET/n, out/'sources'/n)
        write_json(out/'audit/analysis_sources.json',manifest)
    assert read(out/'audit/analysis_sources.json') == manifest
    assert all(sha(out/'sources'/n) == h for n,h in manifest.items())


def check_samples(out, entries):
    samples = read(out/'audit/pixel_checks.json')
    assert set(samples) == {n for n,e in entries.items() if e['key'] == 0 and e['block'] == 1}
    rows = []
    for n,pair in samples.items():
        e = entries[n]
        tape = read(out/'paths'/(n+'.json'))
        assert [r['query'] for r in pair] == QUERIES
        for r in pair:
            q = tape['queries'][r['query']]
            assert r['physics'] == q['physics'] and r['selected'] == q['render']['selected']
            assert r['selected'] in ([],CHANNELS[ROUTES[e['view']][r['query']-2]])
            assert r['wire_match'] == (r['delivered'] == q['render']['sent'])
            exact = r['wire_match'] and r['native'] == q['live'] and (not r['selected'] or r['narrow'] == q['render']['narrow_rgb'])
            assert r['exact'] == exact and 1 <= r['attempts'] <= 8
            rows.append(r)
    return dict(paths=len(samples), queries=len(rows), matched_wire=sum(r['wire_match'] for r in rows), exact=sum(r['exact'] for r in rows))


def check_restored_schedules(out):
    checks = read(out/'audit/schedule_checks.json')
    bank = read(out/'camera_inputs.json')['images']
    history = read(ARCHIVE.with_name('verification.json'))['paths_by_session']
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
            for i,route in zip(QUERIES,pattern,strict=True):
                label = f'{v}/{i}'
                selected = CHANNELS[route]
                planned[label] = selected
                r = check['at_start'][label]
                assert r['physics'] == check['start_physics'] and r['native'] == bank[arm][mode] and r['selected'] == selected
                assert r['sent'] == {c:bank[arm][parent.alternate(mode) if c in selected else mode][c] for c in CAMERAS}
                start_queries += 1
        assert set(check['at_start']) == set(planned) and set(check['after_contact']) == {n for n,c in planned.items() if c}
        for r in check['after_contact'].values():
            assert r['physics'] == check['contact_physics'] and not r['selected'] and r['sent'] == r['native']
            after_contact += 1
    return dict(starts=len(checks), scheduled_start_queries=start_queries, suppressed_after_real_contact=after_contact)


def write_blocks(raw, stage, entries):
    by_path = {}
    logs = defaultdict(list)
    for name,e in entries.items():
        for filename in ('paths/'+name+'.json',e['receipts']):
            by_path[filename] = e['block']
    members = [dict(),dict()]
    excluded = {'verification.json','raw_replay.json',FIGURE}
    for path in sorted(raw.rglob('*')):
        if not path.is_file():
            continue
        n = path.relative_to(raw).as_posix()
        if n in excluded:
            continue
        if path.parent.name == 'logs' and not path.name.startswith('policy-'):
            logs[sha(path)].append(n)
            continue
        block = by_path.get(n, 2 if n in ('block-2.json','logs/policy-2.log') else 1)
        members[block-1][n] = path
    with tempfile.TemporaryDirectory(dir=stage.parent) as tmp:
        mapping = Path(tmp)/'log-index.json'
        write_json(mapping,dict(logs))
        members[0]['audit/log-index.json'] = mapping
        for h,names in logs.items():
            members[0]['logs/simulator-'+h+'.log'] = raw/names[0]
        for filename,files in zip(BLOCKS,members,strict=True):
            with tarfile.open(stage/filename,'w:xz',preset=4) as archive:
                for n,p in sorted(files.items()):
                    item = tarfile.TarInfo(n)
                    item.size = p.stat().st_size
                    with p.open('rb') as src:
                        archive.addfile(item,src)
            with tarfile.open(stage/filename,'r|xz') as archive:
                names = set()
                for member in archive:
                    assert member.name not in names
                    with archive.extractfile(member) as content:
                        assert hashlib.sha256(content.read()).hexdigest() == sha(files[member.name])
                    names.add(member.name)
                assert names == set(files)


def replay_paths(out, entries):
    report = replay(out,script=SCRIPT,entries=entries,workers=6)
    check_replayed_paths(out,report,entries,{})
    return report


def combine(first, second, folder):
    assert {k:v for k,v in first.items() if k != 'runs'} == {k:v for k,v in second.items() if k != 'runs'}
    changes = rerender_differences(first['runs'],second['runs'])
    return dict(first, archive_repeat=dict(block_sha256={n:sha(folder/n) for n in BLOCKS},
                repeat_report_digest=digest(second), rerender_overrides=changes))


def check_proof(folder, out, entries):
    proof = read(folder/'physical_replay.json')
    repeat = dict(proof)
    meta = repeat.pop('archive_repeat')
    assert meta['block_sha256'] == {n:sha(folder/n) for n in BLOCKS}
    assert set(meta['rerender_overrides']) <= set(entries)
    check_replayed_paths(out,repeat,entries,{})
    repeat['runs'] = [dict(r, changed_rgb_ticks=meta['rerender_overrides'].get(r['session'],r['changed_rgb_ticks'])) for r in repeat['runs']]
    assert digest(repeat) == meta['repeat_report_digest']
    check_replayed_paths(out,repeat,entries,{})


def evaluate(out, install=False):
    source_manifest(out,install)
    result = score(out)
    audit = recount(out,result)
    if (out/'audit/pixel_checks.json').is_file():
        audit['sampled_renders'] = check_samples(out,sessions())
    if (out/'audit/schedule_checks.json').is_file():
        audit['restored_schedules'] = check_restored_schedules(out)
    if install:
        write_json(out/'audit/recount.json',audit)
    else:
        assert read(out/'audit/recount.json') == audit
    return result


def pack(raw, destination):
    assert destination is not None and not destination.exists()
    entries = sessions()
    result = read(raw/'verification.json')
    assert evaluate(raw) == result
    with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
        stage = Path(tmp)/'archive'
        stage.mkdir()
        write_blocks(raw,stage,entries)
        shutil.copyfile(raw/'verification.json',stage/'verification.json')
        if (raw/FIGURE).is_file():
            shutil.copyfile(raw/FIGURE,stage/FIGURE)
        first = read(raw/'raw_replay.json') if (raw/'raw_replay.json').is_file() else replay_paths(raw,entries)
        check_replayed_paths(raw,first,entries,{})
        with unpack(stage) as restored:
            assert evaluate(restored) == result
            print('Recounted both archived policy blocks. Replaying the archived commands.',flush=True)
            second = replay_paths(restored,entries)
            write_json(stage/'physical_replay.json',combine(first,second,stage))
            check_proof(stage,restored,entries)
        (stage/'SHA256SUMS').write_text(''.join(f'{h}  {n}\n' for n,h in checksums(stage).items()))
        stage.rename(destination)


def process(folder, stage, output):
    if stage == 'pack':
        pack(folder,output)
        return
    with unpack(folder) as out:
        if stage == 'score':
            assert out == folder
            result = evaluate(out,install=True)
            write_json(out/'verification.json',result)
        else:
            result = evaluate(out)
            assert result == read(folder/'verification.json')
            if (folder/'physical_replay.json').is_file():
                check_proof(folder,out,sessions())
            if stage == 'replay':
                assert output is not None and not output.exists()
                write_json(output,replay_paths(out,sessions()))
    print('Verified',result['paths'],'trajectories,',result['queries'],'policy receipts and',result['sextets'],'matched starts',flush=True)
