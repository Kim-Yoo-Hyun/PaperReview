"""Recount and bundle the common-prefix placement experiment with two physical replays."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from drawer_camera_order_audit import rerender_path
from drawer_camera_order_report import check_proof, check_samples, checksums, combine, unpack, write_blocks
from drawer_camera_placement import PACKET, SCRIPT, sessions
from drawer_camera_placement_score import score
from inside import write_json
from verify_atomic import read
from verify_stove import sha
from verify_stove_layouts import check_replayed_paths, replay

SOURCES = ('drawer_camera_placement_score.py', 'drawer_camera_placement_report.py', 'plot_drawer_camera_placement.py',
           'drawer_camera_order_score.py', 'drawer_camera_order_audit.py', 'drawer_camera_order_report.py', 'archive_aperture.py')


def source_manifest(out, install):
    manifest = {n: sha(PACKET / n) for n in SOURCES}
    if install:
        (out / 'audit').mkdir(exist_ok=True)
        for n in manifest:
            shutil.copyfile(PACKET / n, out / 'sources' / n)
        write_json(out / 'audit/analysis_sources.json', manifest)
    assert read(out / 'audit/analysis_sources.json') == manifest
    assert all(sha(out / 'sources' / n) == h for n, h in manifest.items())


def pixel_checks(out):
    selected = {n: e for n, e in sessions().items() if e['key'] == 0 and e['block'] == 1}
    with ThreadPoolExecutor(max_workers=3) as pool:
        def one(name):
            command = [sys.executable, str(PACKET / 'drawer_camera_placement_report.py'), str(out), name]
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
    with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
        stage = Path(tmp) / 'archive'
        stage.mkdir()
        write_blocks(raw, stage, sessions())
        shutil.copyfile(raw / 'verification.json', stage / 'verification.json')
        first = read(raw / 'raw_replay.json') if (raw / 'raw_replay.json').is_file() else physical_replay(raw)
        check_replayed_paths(raw, first, sessions(), {})
        # Streaming collection can store completed replays in assignment order.
        # The archive replay enumerates sorted session names; align identities before comparing.
        first['runs'].sort(key=lambda run: run['session'])
        assert [run['session'] for run in first['runs']] == sorted(sessions())
        with unpack(stage) as restored:
            assert evaluate(restored) == result
            print('Recounted archived placement data. Replaying all stored commands.', flush=True)
            second = physical_replay(restored)
            write_json(stage / 'physical_replay.json', combine(first, second, stage))
            check_proof(stage, restored, sessions())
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
