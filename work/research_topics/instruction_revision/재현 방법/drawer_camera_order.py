"""Compare simultaneous and staggered camera changes across two closed-loop decisions."""
import argparse
from functools import partial
import json
import os
from pathlib import Path
import subprocess
from zipfile import ZipFile

import drawer_camera_window as parent
from inside import write_json
from verify_atomic import CAMERAS, PACKET, read
from verify_stove import sha

SCRIPT = 'drawer_camera_order.py'
DESIGN_FILE = 'drawer/drawer_camera_order.json'
DESIGN = read(PACKET / DESIGN_FILE)
ARCHIVE = PACKET / DESIGN['parent']
ROUTES = DESIGN['routes']
QUERIES = DESIGN['queries']
CHANNELS = parent.CHANNELS
CANDIDATES = ('early', 'late', 'external_wrist', 'wrist_external')
INDICES = {view: [i for i, route in zip(QUERIES, pattern, strict=True) if CHANNELS[route]]
           for view, pattern in ROUTES.items()}
assert QUERIES == [2, 3] and set(ROUTES) == {'self', 'both', *CANDIDATES}
assert all(sum(len(CHANNELS[r]) for r in ROUTES[v]) == 2 for v in CANDIDATES)


def sessions():
    modes = [mode + '.' + view for view in ROUTES for mode in parent.HOSTS]
    entries = parent.planned({**parent.STUDIES[2], 'arms': list(parent.LAYOUT)}, modes=modes)
    for entry in entries.values():
        entry['mode'], entry['view'] = entry['mode'].split('.')
        entry['layout'] = parent.LAYOUT[entry['arm']]
    return entries


class OrderedViews:
    def __init__(self, env, scene, *, host, narrow, view):
        from drawer_camera_routing import schedule
        self.view = view
        self.env = env
        self.site = env.robots[0].eef_site_id
        self.schedule = schedule(env, scene, host=host, narrow=narrow, channels=CAMERAS,
                                 indices=INDICES[view], width=DESIGN['camera_width_m'])

    def apply(self, index, query, sample, rows):
        if index in QUERIES:
            route = ROUTES[self.view][QUERIES.index(index)]
            self.schedule.renderer.channels = tuple(CHANNELS[route])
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
    factory = partial(OrderedViews, host=bank[mode], narrow=bank[parent.alternate(mode)], view=entry['view'])
    return run(out, entry, replay=replaying, view_factory=factory, cohort=parent.live_study(out, entry['layout']),
               arrangements=read(out / 'clearance.json')['arrangements'][arm], prepare_fn=parent.branch)


def check_starts(out):
    qual, bank, proofs = parent.check_preflight(out)
    assert sha(ARCHIVE) == DESIGN['parent_sha256']
    with ZipFile(ARCHIVE) as z:
        for name in z.namelist():
            if name.startswith(('frames/', 'preparation/')) or name in ('qualification.json', 'camera_inputs.json', 'clearance.json'):
                assert (out / name).read_bytes() == z.read(name)
        previous = json.loads(z.read('channel_preflight.json'))
    for arm, modes in proofs.items():
        for mode, now in modes.items():
            old = previous[arm][mode]
            assert all(now[k] == old[k] for k in ('physics', 'state', 'renderer'))
            for route, record in now['views'].items():
                assert all(record[k] == old['views'][route][k] for k in
                           ('selected', 'self_rgb', 'sent', 'host_after', 'host_qpos', 'render_qpos'))
    return qual, bank


def collect(out):
    from run_atomic import SIM_PYTHON, utc
    from run_stove_layouts import initialize_study
    from run_stove_pose import policy_block
    with ZipFile(ARCHIVE) as z:
        previous = json.loads(z.read('runtime.json'))
    os.environ['XLA_PYTHON_CLIENT_PREALLOCATE'] = 'false'
    sources = [*previous['sources'], DESIGN_FILE, SCRIPT, 'drawer_camera_order.sh']
    initialize_study(out, DESIGN, sources, key_count=parent.BASE['key_offset'] + parent.TASK['extension'] // parent.PERIOD)
    runtime = read(out / 'runtime.json')
    assert all(runtime[k] == previous[k] for k in ('image','gpu','checkpoint','policy_python','jax','simulator','commits'))
    sim = [SIM_PYTHON, str(PACKET / SCRIPT), str(out)]
    subprocess.run([*sim, 'prepare'], check=True)
    entries = sessions()
    write_json(out / 'sessions.json', entries)
    loads = []
    for block in parent.STUDIES[2]['blocks']:
        cache = Path('/tmp/camera-order-jit') / str(block)
        assert not cache.exists()
        os.environ['JAX_COMPILATION_CACHE_DIR'] = str(cache)
        subset = [e for e in entries.values() if e['block'] == block]
        loads.append(dict(block=block, cache=str(cache), empty_before_load=True, started=utc()))
        policy_block(out, sim, subset, f'block-{block}', f'policy-{block}.log', workers=6)
        loads[-1]['closed'] = utc()
        write_json(out / 'loads.json', loads)
        print('Closed model load', block, 'with', len(subset), 'paths', flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('folder', type=Path)
    ap.add_argument('stage', choices=('collect','prepare','run','verify','score','replay','pack'))
    ap.add_argument('item', nargs='?')
    args = ap.parse_args()
    if args.stage == 'prepare':
        parent.prepare(args.folder)
        check_starts(args.folder)
    elif args.stage == 'collect':
        collect(args.folder)
    elif args.stage == 'run' or (args.stage == 'replay' and args.item and not args.item.startswith('/')):
        result = run_path(args.folder, read(args.folder / 'sessions.json')[args.item], args.stage == 'replay')
        if result is not None:
            print(json.dumps(result))
    else:
        from drawer_camera_order_report import process
        process(args.folder, args.stage, Path(args.item) if args.item else None)


if __name__ == '__main__':
    main()
