"""Apply frozen wrist timing schedules to physically qualified official layouts 4 and 5."""
import argparse
from functools import partial
import json
import os
from pathlib import Path
import shutil
import subprocess

from drawer_heldout_gate import DESIGN as GATE, DESIGN_FILE as GATE_FILE
from drawer_heldout_starts import HOSTS, LAYOUT, MODES, alternate, branch, environment, restore, validate
from drawer_wrist_timing import DESIGN as TIMING, DESIGN_FILE as TIMING_FILE, TimingViews, ROUTES
from inside import write_json
from verify_atomic import PACKET, read
from verify_middle_aperture import planned
from verify_stove import sha

SCRIPT = 'drawer_heldout_timing.py'
DESIGN = dict(GATE, question='Do fixed late-only wrist cues transfer to unused official layouts 4 and 5?',
              routes=ROUTES, queries=TIMING['queries'], timing_source=TIMING_FILE,
              timing_source_sha256=sha(PACKET/TIMING_FILE), models=2, upper_paths=640)


def sessions():
    modes = [mode + '.' + view for view in ROUTES for mode in HOSTS]
    entries = planned(dict(arms=list(LAYOUT), blocks=[1,2]), modes=modes)
    for e in entries.values():
        e['mode'],e['view'] = e['mode'].split('.')
        e['layout'] = LAYOUT[e['arm']]
    assert len(entries) == 640
    return entries


def run_path(out, entry, replay=False):
    from drawer_location_sim import LocationCabinet
    from stove_pose_sim import trajectory
    arm,mode = entry['arm'],entry['mode']
    bank = read(out/'camera_inputs.json')['images'][arm]
    return trajectory(out, entry, replay=replay, open_env=environment, restore_prefix=restore,
        prepare_fn=partial(branch,corrections=read(out/'clearance.json')['arrangements'][arm]),
        scene_type=LocationCabinet,
        view_factory=partial(TimingViews,host=bank[mode],narrow=bank[alternate(mode)],view=entry['view']))


def collect(out, prepared):
    from run_atomic import SIM_PYTHON, utc
    from run_stove_layouts import initialize_study
    from run_stove_pose import policy_block
    assert read(prepared/'qualification.json')['status'] == 'QUALIFIED'
    assert read(prepared/'source_manifest.json') == {n:sha(PACKET/n) for n in read(prepared/'source_manifest.json')}
    previous = read(prepared/'donors/runtime.json')
    sources = [*previous['sources'], *read(prepared/'source_manifest.json'), SCRIPT,
               'drawer_heldout_timing.sh', 'drawer_heldout_timing_audit.py']
    os.environ['XLA_PYTHON_CLIENT_PREALLOCATE'] = 'false'
    initialize_study(out, DESIGN, sources, key_count=152)
    for n in ('image','gpu','checkpoint','policy_python','jax','simulator','commits'):
        assert read(out/'runtime.json')[n] == previous[n]
    for directory in ('preparation','frames','donors'):
        shutil.copytree(prepared/directory,out/directory,dirs_exist_ok=True)
    for n in ('source_manifest.json','clearance.json','qualification.json','camera_inputs.json'):
        shutil.copyfile(prepared/n,out/n)
    sim = [SIM_PYTHON,str(PACKET/SCRIPT),str(out)]
    subprocess.run([SIM_PYTHON,str(PACKET/'drawer_heldout_starts.py'),str(out),'verify'],check=True)
    subprocess.run([SIM_PYTHON,str(PACKET/'drawer_heldout_timing_audit.py'),str(out),'starts'],check=True)
    entries = sessions()
    write_json(out/'sessions.json',entries)
    loads=[]
    for block in (1,2):
        cache=Path('/tmp/drawer-heldout-timing-jit')/str(block)
        assert not cache.exists()
        os.environ['JAX_COMPILATION_CACHE_DIR']=str(cache)
        loads.append(dict(block=block,cache=str(cache),empty_before_load=True,started=utc()))
        subset=[e for e in entries.values() if e['block']==block]
        policy_block(out,sim,subset,f'block-{block}',f'policy-{block}.log',workers=6)
        loads[-1]['closed']=utc()
        write_json(out/'loads.json',loads)
        print('Closed model load',block,'paths',len(subset),flush=True)


if __name__ == '__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path)
    ap.add_argument('stage',choices=('collect','run','replay'))
    ap.add_argument('item')
    a=ap.parse_args()
    if a.stage=='collect':
        collect(a.folder,Path(a.item))
    else:
        result=run_path(a.folder,read(a.folder/'sessions.json')[a.item],a.stage=='replay')
        if result is not None:
            print(json.dumps(result),flush=True)
