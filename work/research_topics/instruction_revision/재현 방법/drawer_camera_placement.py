"""Compare later camera schedules after a common half-second narrow-drawer observation."""
import argparse
from functools import partial
import json
import os
from pathlib import Path
import subprocess
from zipfile import ZipFile

from drawer_camera_order import CAMERAS, CHANNELS, OrderedViews, check_starts, parent, sessions
from inside import write_json
from verify_atomic import PACKET, read
from verify_stove import sha

SCRIPT = 'drawer_camera_placement.py'
DESIGN_FILE = 'drawer/drawer_camera_placement.json'
DESIGN = read(PACKET / DESIGN_FILE)
ROUTES = {view: ['both', 'both', *later] for view, later in DESIGN['routes'].items()}
INDICES = {view: [i for i, route in enumerate(pattern) if CHANNELS[route]] for view, pattern in ROUTES.items()}
assert DESIGN['common_queries'] == [0, 1] and DESIGN['queries'] == [2, 3]


class PlacementViews(OrderedViews):
    def __init__(self, env, scene, *, host, narrow, view):
        super().__init__(env, scene, host=host, narrow=narrow, view=view)
        self.schedule.indices = frozenset(INDICES[view])

    def apply(self, index, query, sample, rows):
        if index < 2:
            self.schedule.renderer.channels = tuple(CAMERAS)
        super().apply(index, query, sample, rows)


def run_path(out, entry, replaying):
    from drawer_location_sim import run
    arm, mode = entry['arm'], entry['mode']
    bank = read(out / 'camera_inputs.json')['images'][arm]
    factory = partial(PlacementViews, host=bank[mode], narrow=bank[parent.alternate(mode)], view=entry['view'])
    return run(out, entry, replay=replaying, view_factory=factory, cohort=parent.live_study(out, entry['layout']),
               arrangements=read(out / 'clearance.json')['arrangements'][arm], prepare_fn=parent.branch)


def collect(out):
    from run_atomic import SIM_PYTHON, utc
    from run_stove_layouts import initialize_study
    from run_stove_pose import policy_block
    archive = PACKET / DESIGN['parent']
    assert sha(archive) == DESIGN['parent_sha256']
    with ZipFile(archive) as z:
        previous = json.loads(z.read('runtime.json'))
    sources = [*previous['sources'], 'drawer_camera_order.py', 'drawer/drawer_camera_order.json',
               DESIGN_FILE, SCRIPT, 'drawer_camera_placement.sh']
    os.environ['XLA_PYTHON_CLIENT_PREALLOCATE'] = 'false'
    initialize_study(out, DESIGN, sources, key_count=parent.BASE['key_offset'] + parent.TASK['extension'] // parent.PERIOD)
    runtime = read(out / 'runtime.json')
    assert all(runtime[k] == previous[k] for k in ('image', 'gpu', 'checkpoint', 'policy_python', 'jax', 'simulator', 'commits'))
    sim = [SIM_PYTHON, str(PACKET / SCRIPT), str(out)]
    subprocess.run([*sim, 'prepare'], check=True)
    entries = sessions()
    write_json(out / 'sessions.json', entries)
    loads = []
    for block in (1, 2):
        cache = Path('/tmp/camera-placement-jit') / str(block)
        assert not cache.exists()
        os.environ['JAX_COMPILATION_CACHE_DIR'] = str(cache)
        subset = [e for e in entries.values() if e['block'] == block]
        loads.append(dict(block=block, cache=str(cache), empty_before_load=True, started=utc()))
        policy_block(out, sim, subset, f'block-{block}', f'policy-{block}.log', workers=6)
        loads[-1]['closed'] = utc()
        write_json(out / 'loads.json', loads)
        print('Closed model load', block, 'with', len(subset), 'paths', flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('folder', type=Path)
    ap.add_argument('stage', choices=('collect', 'prepare', 'run', 'score', 'verify', 'replay', 'pack'))
    ap.add_argument('item', nargs='?')
    args = ap.parse_args()
    if args.stage == 'collect':
        collect(args.folder)
    elif args.stage == 'prepare':
        parent.prepare(args.folder)
        check_starts(args.folder)
    elif args.stage == 'run' or (args.stage == 'replay' and args.item and not args.item.startswith('/')):
        result = run_path(args.folder, read(args.folder / 'sessions.json')[args.item], args.stage == 'replay')
        if result is not None:
            print(json.dumps(result))
    else:
        from drawer_camera_placement_report import process
        process(args.folder, args.stage, Path(args.item) if args.item else None)
