"""Replay completed immutable paths while collection continues; bind caches to exact evidence."""
import argparse
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
import json
from pathlib import Path
import subprocess
import sys
import time

from drawer_heldout_timing import SCRIPT,sessions
from inside import write_json
from verify_atomic import PACKET,read
from verify_stove import sha
from verify_stove_layouts import check_replayed_paths,digest


def follow(out,cache):
    assert Path('/.dockerenv').exists()
    entries=sessions()
    assert read(out/'sessions.json') == entries
    runtime=read(out/'runtime.json')
    assert all(sha(PACKET/n)==h for n,h in runtime['sources'].items())
    source_digest=digest(runtime['sources'])
    cache.mkdir(exist_ok=True)
    completed={}
    pending=set(entries)
    def one(name):
        path=out/'paths'/(name+'.json')
        binding=dict(path=sha(path),receipts=sha(out/entries[name]['receipts']),entry=digest(entries[name]),sources=source_digest)
        stored=cache/(name+'.json')
        if stored.exists():
            value=read(stored)
            assert value['binding']==binding
            return value['report']
        cmd=[sys.executable,str(PACKET/SCRIPT),str(out),'replay',name]
        p=subprocess.run(cmd,capture_output=True,text=True,timeout=360)
        if p.returncode:
            raise RuntimeError(name+'\n'+p.stderr[-2500:])
        report=json.loads(p.stdout.strip().splitlines()[-1])
        assert binding['path']==sha(path) and binding['receipts']==sha(out/entries[name]['receipts'])
        assert report['final_physics']==read(path)['final_physics']
        write_json(stored,dict(binding=binding,report=report))
        return report
    with ThreadPoolExecutor(max_workers=3) as pool:
        active={}
        while pending or active:
            for name in sorted(pending):
                if len(active)==3:
                    break
                if (out/'paths'/(name+'.json')).exists():
                    active[pool.submit(one,name)]=name
                    pending.remove(name)
            if active:
                ready,_=wait(active,timeout=5,return_when=FIRST_COMPLETED)
                for future in ready:
                    name=active.pop(future)
                    completed[name]=future.result()
                    if len(completed)%32==0:
                        print('Replayed',len(completed),'of',len(entries),'completed paths',flush=True)
            else:
                time.sleep(5)
    runs=[completed[n] for n in sorted(entries)]
    result=dict(paths=len(runs),total_controls=sum(v['lead']+v['policy_controls'] for v in runs),
                prefix_controls=sum(v['prefix_controls'] for v in runs),runs=runs)
    check_replayed_paths(out,result,entries,{})
    write_json(out/'raw_replay.json',result)
    print('Verified all',len(runs),'raw command replays',flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path)
    ap.add_argument('cache',type=Path)
    a=ap.parse_args()
    follow(a.folder,a.cache)
