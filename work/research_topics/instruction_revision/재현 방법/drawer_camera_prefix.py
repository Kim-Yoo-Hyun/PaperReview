"""Compare early camera cues while keeping later external-camera swaps fixed."""
import argparse
from functools import partial
import json
import os
from pathlib import Path
import subprocess
from zipfile import ZipFile

from drawer_camera_order import CAMERAS, CHANNELS, check_starts, parent
from inside import write_json
from verify_atomic import PACKET, read
from verify_stove import sha

SCRIPT = 'drawer_camera_prefix.py'
DESIGN_FILE = 'drawer/drawer_camera_prefix.json'
DESIGN = read(PACKET / DESIGN_FILE)
ROUTES = DESIGN['routes']
INDICES = {view: [i for i, route in enumerate(pattern) if CHANNELS[route]] for view, pattern in ROUTES.items()}
CANDIDATES = ('prefix_self', 'prefix_external', 'prefix_wrist', 'prefix_both')
assert DESIGN['queries'] == [0, 1, 2, 3]
assert set(ROUTES) == {'self', 'both', *CANDIDATES}
assert all(ROUTES[v][2:] == ['external', 'external'] for v in CANDIDATES)
assert ROUTES['prefix_external'][:2] == ['external'] * 2 and ROUTES['prefix_wrist'][:2] == ['wrist'] * 2


def sessions():
    modes = [mode + '.' + view for view in ROUTES for mode in parent.HOSTS]
    entries = parent.planned({**parent.STUDIES[2], 'arms': list(parent.LAYOUT)}, modes=modes)
    for entry in entries.values():
        entry['mode'], entry['view'] = entry['mode'].split('.')
        entry['layout'] = parent.LAYOUT[entry['arm']]
    assert len(entries) == 768
    return entries


class PrefixViews:
    def __init__(self, env, scene, *, host, narrow, view):
        from drawer_camera_routing import schedule
        self.view, self.env = view, env
        self.site = env.robots[0].eef_site_id
        self.schedule = schedule(env, scene, host=host, narrow=narrow, channels=CAMERAS,
                                 indices=INDICES[view], width=DESIGN['camera_width_m'])
        first = CHANNELS[ROUTES[view][0]]
        self.schedule.opposite_bank = {c: (narrow if c in first else host)[c] for c in CAMERAS}

    def apply(self, index, query, sample, rows):
        if index < 4:
            self.schedule.renderer.channels = tuple(CHANNELS[ROUTES[self.view][index]])
        if index in (2, 3):
            data = self.env.sim.data._data
            sample['tool'] = dict(xyz_m=data.site_xpos[self.site].tolist(),
                                  rotation=data.site_xmat[self.site].reshape(3, 3).tolist(),
                                  fingers=query['observation/state'][-2:].tolist())
        self.schedule.apply(index, query, sample, rows)

    def compare_replay(self, sample, original):
        assert sample.get('tool') == original.get('tool')
        return self.schedule.compare_replay(sample, original)


def run_path(out, entry, replaying):
    from drawer_location_sim import run
    arm, mode = entry['arm'], entry['mode']
    bank = read(out / 'camera_inputs.json')['images'][arm]
    factory = partial(PrefixViews, host=bank[mode], narrow=bank[parent.alternate(mode)], view=entry['view'])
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
               DESIGN_FILE, SCRIPT, 'drawer_camera_prefix.sh', 'drawer_camera_prefix_audit.py']
    os.environ['XLA_PYTHON_CLIENT_PREALLOCATE'] = 'false'
    initialize_study(out, DESIGN, sources, key_count=parent.BASE['key_offset'] + parent.TASK['extension'] // parent.PERIOD)
    runtime = read(out / 'runtime.json')
    assert all(runtime[k] == previous[k] for k in ('image', 'gpu', 'checkpoint', 'policy_python', 'jax', 'simulator', 'commits'))
    sim = [SIM_PYTHON, str(PACKET / SCRIPT), str(out)]
    subprocess.run([*sim, 'prepare'], check=True)
    entries = sessions()
    write_json(out / 'sessions.json', entries)
    subprocess.run([SIM_PYTHON, str(PACKET / 'drawer_camera_prefix_audit.py'), str(out), '--starts'], check=True)
    loads = []
    for block in (1, 2):
        cache = Path('/tmp/camera-prefix-jit') / str(block)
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
        from drawer_camera_prefix_report import process
        process(args.folder, args.stage, Path(args.item) if args.item else None)
