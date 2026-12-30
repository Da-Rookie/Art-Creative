"""Supervise M4 environment review from the committed .blend; Linux only.
No authoring rebuild, paid service, runtime admission, deployment or gate approval.
"""
import argparse
import ctypes
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts/blender'))
from m4_review_receipts import read_entries,atomic_json
BASE=ROOT/'production/generated/m4-production'
OUT=BASE/'review'
NATIVE=BASE/'deddrop-M4-high-fidelity-review.blend'
STAGES=('clearance','export','render','roundtrip','engineering','webgl','package')

def digest(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as file:
        for block in iter(lambda:file.read(65536),b''):h.update(block)
    return h.hexdigest()

def stop_group(process):
    """Stop only this command's owned process group, even if its wrapper exited."""
    try:os.killpg(process.pid,signal.SIGTERM)
    except ProcessLookupError:
        process.wait();return
    try:process.wait(timeout=5)
    except subprocess.TimeoutExpired:pass
    try:os.killpg(process.pid,signal.SIGKILL)
    except ProcessLookupError:pass
    process.wait()

def run_command(command,log,timeout,env=None):
    Path(log).parent.mkdir(parents=True,exist_ok=True)
    with Path(log).open('wb',buffering=0) as output:
        child=subprocess.Popen(command,cwd=ROOT,env=env,stdout=output,
                               stderr=subprocess.STDOUT,start_new_session=True)
        try:
            code=child.wait(timeout=timeout)
            if code:raise subprocess.CalledProcessError(code,command)
        finally:stop_group(child)

def exports_valid(native_hash,recipe_hash):
    entries=read_entries(OUT/'glb-receipt.json')
    expected={(a,t) for a in ('hq','bookstore','stairs','facade','shelf')
              for t in ('high','medium','low')}
    if len(entries)!=15 or {(r.get('asset'),r.get('tier')) for r in entries}!=expected:return False
    try:
        for entry in entries:
            path=(ROOT/entry['file']).resolve();path.relative_to(ROOT.resolve())
            if (entry.get('nativeSha256')!=native_hash or entry.get('exportRecipeSha256')!=recipe_hash
                or not path.is_file() or digest(path)!=entry['sha256']):return False
    except (OSError,KeyError,TypeError,ValueError):return False
    return True

def parent_death_signal():
    """Linux requests interruption if the outer execution wrapper disappears."""
    parent=os.getppid()
    libc=ctypes.CDLL(None,use_errno=True)
    if libc.prctl(1,signal.SIGTERM,0,0,0)!=0:
        raise OSError(ctypes.get_errno(),'Could not set supervisor parent-death signal')
    if os.getppid()!=parent:raise InterruptedError('Supervisor parent disappeared')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--blender',default=os.environ.get('BLENDER_EXECUTABLE_PATH') or shutil.which('blender'))
    parser.add_argument('--browser',default=os.environ.get('BROWSER_EXECUTABLE_PATH'))
    parser.add_argument('--through',choices=STAGES,default='package')
    parser.add_argument('--threads',type=int,default=4)
    parser.add_argument('--width',type=int,default=800)
    parser.add_argument('--samples',type=int,default=8)
    parser.add_argument('--timeout',type=float,default=3600)
    options=parser.parse_args()
    if sys.platform!='linux':parser.error('This supervisor targets the Linux headless production environment.')
    if min(options.threads,options.width,options.samples,options.timeout)<=0:parser.error('Numeric options must be positive.')
    blender=shutil.which(options.blender) if options.blender else None
    if not blender:parser.error('Provide the installed Blender 4.5 LTS executable with --blender.')
    browser=shutil.which(options.browser) if options.browser else None
    if STAGES.index(options.through)>=STAGES.index('webgl') and not browser:
        parser.error('Provide an installed Chromium executable with --browser for the WebGL/package stages.')
    OUT.mkdir(parents=True,exist_ok=True)
    logs=OUT/'logs';logs.mkdir(exist_ok=True)
    with (OUT/'pipeline.lock').open('a+') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:parser.error('Another M4 supervisor holds this output lock.')
        state={'schema':'deddrop.m4.supervised-review.v1','status':'PREFLIGHT',
               'formGate':'PENDING','runtimeGate':'NOT_ATTEMPTED','stages':{}}
        state_path=OUT/'pipeline-state.json'
        current='preflight'
        atomic_json(state_path,state)
        env=os.environ.copy();env['BLENDER_EXECUTABLE_PATH']=str(Path(blender).resolve())
        if browser:env['BROWSER_EXECUTABLE_PATH']=str(Path(browser).resolve())
        bpy=[blender,'-b','-t',str(options.threads),'--python-exit-code','1','--python']
        def execute(name,command,timeout=None):
            nonlocal current
            current=name
            state['stages'][name]={'status':'RUNNING','log':str((logs/(name+'.log')).relative_to(ROOT))}
            atomic_json(state_path,state)
            print(name,'running; log:',state['stages'][name]['log'],flush=True)
            run_command(command,logs/(name+'.log'),timeout or options.timeout,env)
            state['stages'][name]['status']='PASS_EXIT_CODE'
            atomic_json(state_path,state)
        try:
            branch=subprocess.check_output(['git','branch','--show-current'],cwd=ROOT,text=True).strip()
            if branch!='feat/engine-foundation':raise RuntimeError('Use only feat/engine-foundation.')
            if not NATIVE.is_file():raise RuntimeError('Committed native checkpoint is missing; no layout substitution allowed.')
            native_hash=digest(NATIVE)
            author=json.loads((BASE/'authoring-receipt.json').read_text())
            for path,expected in author['authoringSourceHashes'].items():
                if digest(ROOT/path)!=expected:raise RuntimeError('Native authoring recipe changed: '+path)
            execute('source-authority',['node','scripts/verify-m4-source-authority.mjs'],60)
            execute('blender-version',[blender,'--version'],30)
            version=(logs/'blender-version.log').read_text(errors='replace')
            if not re.search(r'^Blender 4\.5\.\d+',version,re.MULTILINE):raise RuntimeError('Observed executable is not Blender 4.5.x.')
            state.update(nativeSha256=native_hash,blenderVersionObserved=version.splitlines()[0],status='RUNNING')
            for stage in STAGES[:STAGES.index(options.through)+1]:
                if digest(NATIVE)!=native_hash:raise RuntimeError('Native scene changed during the review run.')
                if stage=='export' and exports_valid(native_hash,digest(ROOT/'scripts/blender/m4_review.py')):
                    state['stages']['export']={'status':'REUSED_VERIFIED_EXPORT_BYTES'}
                    atomic_json(state_path,state);print('export reused verified files',flush=True);continue
                if stage=='render':
                    cameras=author['reviewCameras']
                    # Produce HQ evidence first; each batch releases native render memory.
                    cameras=sorted(cameras,key=lambda n:(0 if n.startswith('HQ') or n in ('command-close','rack-close') else 1,cameras.index(n)))
                    for offset in range(0,len(cameras),4):
                        execute('render-'+str(offset//4+1).zfill(2),
                                bpy+['scripts/blender/m4_review.py','--','--render',
                                     '--cameras',','.join(cameras[offset:offset+4]),
                                     '--width',str(options.width),'--samples',str(options.samples)])
                    state['stages']['render']={'status':'COMMAND_BATCHES_COMPLETE_NOT_FORM_APPROVAL'}
                    atomic_json(state_path,state);continue
                commands={
                    'clearance':bpy+['scripts/blender/m4_detail_clearance.py'],
                    'export':bpy+['scripts/blender/m4_review.py','--','--export'],
                    'roundtrip':bpy+['scripts/blender/m4_glb_roundtrip.py'],
                    'engineering':['node','scripts/m4-validate.mjs'],
                    'webgl':['node','scripts/m4-asset-smoke.mjs'],
                    'package':[sys.executable,'scripts/m4-package-review.py'],
                }
                execute(stage,commands[stage])
            state['status']='REVIEW_COMMANDS_COMPLETE_FORM_PENDING' if options.through=='package' else 'PARTIAL_REVIEW_COMMANDS_COMPLETE'
            atomic_json(state_path,state)
        except BaseException as error:
            state.update(status='INTERRUPTED' if isinstance(error,(KeyboardInterrupt,InterruptedError)) else 'FAILED',
                         stoppedStage=current,error=str(error))
            atomic_json(state_path,state)
            raise

if __name__=='__main__':
    def interrupted(signum,frame):raise InterruptedError('Supervisor received signal '+str(signum))
    signal.signal(signal.SIGTERM,interrupted)
    if sys.platform=='linux':parent_death_signal()
    main()
