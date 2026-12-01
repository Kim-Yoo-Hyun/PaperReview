"""Collect the preregistered four opening/return preparations on official rows 4 and 5."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tarfile

from inside import write_json
from verify_atomic import PACKET, read
from verify_stove import sha

SCRIPT = 'drawer_heldout_gate.py'
DESIGN_FILE = 'drawer/drawer_heldout_gate.json'
DESIGN = read(PACKET / DESIGN_FILE)


def sessions():
    DRAWER = read(PACKET / 'drawer/protocol.json')
    return {name: dict(session=name, layout=layout, key=seed, block=1, lead=0,
                       key_offset=0, source=DRAWER['prompt'], queries=32,
                       receipts=f'receipts/{name}.jsonl')
            for layout in DESIGN['layouts'] for seed in DESIGN['donor_seeds']
            for name in [f'drawer-heldout-{layout}-k{seed}']}


def environment(layout):
    from drawer_sim import reset
    from verify_middle_aperture import TASK
    assert sha(PACKET / DESIGN['starts_file']) == DESIGN['starts_sha256']
    return reset(layout, starts_file=PACKET / DESIGN['starts_file'],
                 task_file=PACKET / TASK['bddl'], goal=TASK['goal'])


def direct(out, entry, replay=False):
    import numpy as np
    from atomic_control import capture_state
    from drawer_location_sim import LocationCabinet
    from drawer_sim import client_for, observe, save, state_hash
    from stove_pose_sim import posture
    env = environment(entry['layout'])
    client = None
    try:
        scene = LocationCabinet(env)
        path = out / 'paths' / (entry['session'] + '.json')
        old = read(path) if replay else None
        data = dict(session=entry['session'], layout=entry['layout'], seed=entry['key'],
                    geometry=scene.geometry, common=posture(env), initial=scene.read(),
                    initial_physics=state_hash(capture_state(env)), queries=[], rows=[])
        if replay:
            assert all(data[k] == old[k] for k in data if k not in ('queries', 'rows'))
        else:
            client = client_for(entry['session'])
        changed = []
        for tick in range(0, DESIGN['donor_controls'], DESIGN['period']):
            query, sample = observe(env, out, tick == 0 and not replay, entry['source'])
            if replay:
                previous = old['queries'][tick // DESIGN['period']]
                assert (sample['physics'], sample['state']) == (previous['physics'], previous['state'])
                if sample['live'] != previous['live']:
                    changed.append(tick)
                commands = [r['action'] for r in old['rows'][tick:tick + DESIGN['period']]]
            else:
                reply = np.asarray(client.infer(query)['actions'], dtype='<f8')
                assert reply.shape == (10, 7) and np.isfinite(reply).all()
                data['queries'].append(dict(tick=tick, reply=reply.tolist(), **sample))
                commands = reply[:DESIGN['period']].tolist()
            for action in commands:
                env.step(action)
                row = dict(action=action, **scene.read())
                if replay:
                    assert row == old['rows'][len(data['rows'])]
                data['rows'].append(row)
        final = state_hash(capture_state(env))
        if replay:
            assert final == old['final_physics']
            return dict(session=entry['session'], controls=len(data['rows']), queries=entry['queries'],
                        changed_rgb_ticks=changed, final_physics=final)
        save(path, dict(data, final_physics=final))
    finally:
        if client is not None:
            client.close()
        env.close()


def returned(out, entry):
    from atomic_control import capture_state
    from drawer_location_sim import LocationCabinet
    from drawer_sim import observe, state_hash
    from middle_aperture_sim import stationary_probe
    from stove_pose_sim import PLAN, posture, prepare
    from verify_middle_aperture import TASK
    from OpenGL import GL
    import mujoco
    env = environment(entry['layout'])
    try:
        scene = LocationCabinet(env)
        donor = read(out / 'paths' / (entry['session'] + '.json'))
        common = posture(env)
        assert common == donor['common'] and scene.read() == donor['initial']
        assert state_hash(capture_state(env)) == donor['initial_physics']
        for row in donor['rows']:
            env.step(row['action'])
            assert dict(action=row['action'], **scene.read()) == row
        assert state_hash(capture_state(env)) == donor['final_physics']
        native = env.robots[0].controller
        config = env.robots[0].controller_config
        action_dim = env.env.action_dim
        tape = prepare(env, scene, common, 'pose', DESIGN['return_controls'])
        native_restored = (env.robots[0].controller is native
                           and env.robots[0].controller_config == config
                           and env.env.action_dim == action_dim)
        _, first = observe(env, out, False, TASK['prompt'])
        handoff = scene.read()
        middle = scene.slides['middle']
        width = middle['closed'] - env.sim.data.qpos[middle['qpos']]
        renderer = GL.glGetString(GL.GL_RENDERER).decode()
        assert 'NVIDIA' in renderer
        return dict(arm=entry['session'], layout=entry['layout'], seed=entry['key'], mode='pose',
                    length=DESIGN['return_controls'], common=common, donor_physics=donor['final_physics'],
                    geometry=scene.geometry, handoff=handoff, first=first,
                    width_m=float(width), native_controller_restored=native_restored,
                    renderer=renderer, mujoco=mujoco.__version__,
                    stationary=stationary_probe(env, scene), **tape)
    finally:
        env.close()


def collect(out):
    from run_atomic import SIM_PYTHON, utc
    from run_stove_layouts import initialize_study
    from run_stove_pose import policy_block
    assert sha(PACKET / DESIGN['parent']) == DESIGN['parent_sha256']
    with tarfile.open(PACKET / DESIGN['parent']) as archive:
        previous = json.load(archive.extractfile('runtime.json'))
    names = [*previous['sources'], DESIGN_FILE, DESIGN['starts_file'], DESIGN['source_file'],
             SCRIPT, 'drawer_heldout_gate.sh']
    os.environ.update(XLA_PYTHON_CLIENT_PREALLOCATE='false',
                      JAX_COMPILATION_CACHE_DIR='/tmp/drawer-heldout-opening-jit')
    assert not Path(os.environ['JAX_COMPILATION_CACHE_DIR']).exists()
    initialize_study(out, DESIGN, names, key_count=152)
    runtime = read(out / 'runtime.json')
    assert all(runtime[k] == previous[k] for k in ('image', 'gpu', 'checkpoint', 'policy_python', 'jax', 'simulator', 'commits'))
    entries = sessions()
    write_json(out / 'sessions.json', entries)
    sim = [SIM_PYTHON, str(PACKET / SCRIPT), str(out)]
    started = utc()
    policy_block(out, sim, list(entries.values()), 'opening-plan', 'opening-policy.log', workers=4)
    write_json(out / 'load.json', dict(started=started, closed=utc(), empty_cache_before=True, paths=len(entries)))
    for name in entries:
        subprocess.run([*sim, 'return', name], check=True)
    print('All four assigned donors and returns recorded', utc(), flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('folder', type=Path)
    ap.add_argument('stage', choices=('collect', 'run', 'return', 'replay', 'replay-return'))
    ap.add_argument('session', nargs='?')
    args = ap.parse_args()
    if args.stage == 'collect':
        collect(args.folder)
    else:
        e = read(args.folder / 'sessions.json')[args.session]
        if args.stage in ('run', 'replay'):
            result = direct(args.folder, e, replay=args.stage == 'replay')
        else:
            result = returned(args.folder, e)
            path = args.folder / 'preparation' / (args.session + '.json')
            if args.stage == 'return':
                write_json(path, result)
                print('Returned', args.session, 'opening_mm', 1000 * result['width_m'], flush=True)
                result = None
            else:
                prior = read(path)
                changed = result['first']['live'] != prior['first']['live']
                result['first']['live'] = prior['first']['live']
                assert result == prior
                result = dict(session=args.session, controls=DESIGN['return_controls'],
                              stationary_controls=len(result['stationary']), changed_first_rgb=changed,
                              final_physics=result['first']['physics'])
        if result is not None:
            print(json.dumps(result), flush=True)
