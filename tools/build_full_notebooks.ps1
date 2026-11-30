# Generate operational notebook JSON without executing Python or starting training.
[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$folder = Join-Path $root 'versions/full_v1/notebooks'
New-Item -ItemType Directory -Path $folder -Force | Out-Null
$bootstrap = @'
from pathlib import Path, PurePosixPath
import csv, hashlib, importlib, json, os, shutil, subprocess, sys, zipfile

# The upload package must have completed PC preparation and verify-package first.
INPUT = Path('/kaggle/input')
WORK = Path('/kaggle/working')
packages = sorted(p.parent for p in INPUT.rglob('UPLOAD_MANIFEST.csv') if (p.parent/'CODE_SNAPSHOT.json').is_file())
if len(packages) != 1:
    raise RuntimeError(f'Attach exactly one verified full_v1 feature package. Found {len(packages)}.')
PACKAGE = packages[0]
def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(1024*1024), b''): h.update(block)
    return h.hexdigest()
def check_transport(root, name):
    with (root/name).open(encoding='utf-8-sig', newline='') as f: rows = list(csv.DictReader(f))
    for r in rows:
        p = PurePosixPath(r['path'])
        if p.is_absolute() or '..' in p.parts or '\\' in r['path'] or ':' in r['path']:
            raise RuntimeError('Unsafe manifest path')
        file = root/r['path']
        if not file.is_file() or file.stat().st_size != int(r['bytes']) or sha(file) != r['sha256']:
            raise RuntimeError(f'Transport hash mismatch: {file.name}')
    return rows
check_transport(PACKAGE, 'UPLOAD_MANIFEST.csv')
RECEIPT = json.loads((PACKAGE/'CODE_SNAPSHOT.json').read_text(encoding='utf-8-sig'))
archive = PACKAGE/'code/source_snapshot.zip'
if sha(archive) != RECEIPT['snapshot_sha256']: raise RuntimeError('Code archive hash differs')
CODE = WORK/'bdsl_source'
CODE.mkdir(exist_ok=True)
with zipfile.ZipFile(archive) as z:
    for member in z.infolist():
        p = PurePosixPath(member.filename)
        if p.is_absolute() or '..' in p.parts or '\\' in member.filename or ':' in member.filename:
            raise RuntimeError('Unsafe code archive path')
    z.extractall(CODE)
sys.path.insert(0, str(CODE/'src'))
os.environ['PYTHONPATH'] = str(CODE/'src')
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
from bdsl.full.foundation import verify_snapshot
verify_snapshot(archive, RECEIPT)
from bdsl.full.packaging import verify_package, verify_return
print(verify_package(PACKAGE))
STATE = WORK/'full_v1'
STATE.mkdir(exist_ok=True)

# For resume/evaluation: Add Input -> Notebook Output for the latest version of each needed
# model notebook. Keep one latest output per lineage; remove stale versions with collisions.
# This restores state only. Features remain in the immutable package.
restores = sorted(p.parent for p in INPUT.rglob('STATE_CONTRACT.json'))
base_contract = json.loads((PACKAGE/'data/DATA_FREEZE.json').read_text(encoding='utf-8-sig'))
for old in restores:
    report = verify_return(old)
    contract = report['contract']
    if contract['fingerprints']['data_hash'] != base_contract['data_hash']:
        raise RuntimeError('Attached notebook output belongs to another dataset')
    if contract['code_content_sha256'] != RECEIPT['code_content_sha256']:
        raise RuntimeError('Attached output uses different pinned source')
    for p in old.rglob('*'):
        if not p.is_file(): continue
        rel = p.relative_to(old)
        if rel.as_posix() in ('STATE.json','STATE_CONTRACT.json','OUTPUT_MANIFEST.csv','registry.csv'): continue
        dest = STATE/rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists() and sha(dest) != sha(p):
            raise RuntimeError(f'Conflicting attached state: {rel}. Keep the newest output for this lineage.')
        if not dest.exists(): shutil.copyfile(p,dest)
    if (old/'registry.csv').exists():
        from bdsl.full.registry import upsert_seed_run
        with (old/'registry.csv').open(encoding='utf-8-sig',newline='') as f:
            for row in csv.DictReader(f): upsert_seed_run(STATE/'registry.csv',row)

BASE = ['--project-root',str(CODE),'--input-dir',str(PACKAGE),'--work-dir',str(STATE),'--config',str(PACKAGE/'configs/study.yaml')]
def run(command,*args):
    process = subprocess.run([sys.executable,'-m','bdsl.full',command,*BASE,*map(str,args)], text=True)
    if process.returncode: raise RuntimeError(f'{command} failed (exit {process.returncode}); read its error above')
def collect(): run('collect-outputs')
print('Source:',RECEIPT['code_content_sha256'],'Restored output roots:',len(restores))
'@
$preflight = @'
import importlib.metadata
modules = ['numpy','yaml','torch','sacrebleu','matplotlib','openpyxl','pytest','nbformat']
environment = {'python':sys.version,'imports':{}}
for name in modules:
    m = importlib.import_module(name)
    environment['imports'][name] = str(getattr(m,'__version__','UNKNOWN'))
import torch
environment['cuda_available'] = torch.cuda.is_available()
environment['gpu_names'] = [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())]
(STATE/'KAGGLE_ENVIRONMENT.json').write_text(json.dumps(environment,indent=2),encoding='utf-8')
print(json.dumps(environment,indent=2))
if not torch.cuda.is_available(): raise RuntimeError('Select Settings / Accelerator / GPU before training')
# Actual import/contract checks only; no dependency installation and no final-test scoring.
run('benchmark','--device','cuda','--split','val')
collect()
'@
$textTrain = @'
# ESTIMATE session limit: 2 hours. Seeds are the approved identifiers, not measured results.
# Run notebook 00 first. To resume, attach the latest saved output of THIS notebook.
try:
    run('train-text','--device','cuda','--seeds','42','43','44','--resume','auto','--session-seconds','7200')
finally:
    collect()
'@
$bodies = [ordered]@{
    '00_preflight' = $preflight
    '01_train_model_a' = $textTrain
    '02_train_model_b' = ($textTrain.Replace("'train-text'","'train-motion','--model','model_b'"))
    '03_train_attn_bigru' = ($textTrain.Replace("'train-text'","'train-motion','--model','attn_bigru'"))
    '04_train_progressive' = ($textTrain.Replace("'train-text'","'train-motion','--model','progressive'"))
    '05_validation_report' = @'
# Attach the latest saved outputs from ALL FOUR training notebooks (three completed seeds each).
try:
    run('validate-study','--device','cuda')
finally:
    collect()
'@
    '06_freeze' = @'
# Attach notebook 05 output. Freeze rejects missing seeds, changed code or incomplete validation.
run('freeze','--device','cuda')
collect()
# Download this output and verify it on the PC. Do not run notebook 07 yet.
'@
    '07_final_evaluation' = @'
# DO NOT enable until the owner reviewed the concrete freeze and intentionally consumed a PC ticket.
FINAL_EVALUATION_AUTHORIZED = False
TICKET_FILE = None  # Set to the attached PC-issued FINAL_ATTEMPT_TICKET.json path.
if not FINAL_EVALUATION_AUTHORIZED or not TICKET_FILE:
    raise RuntimeError('Final evaluation is disabled. Obtain a deliberate PC ticket after freeze review.')
# Attach notebook 06 output AND the PC ticket. Never retry after a crash or reset a consumed ledger.
try:
    run('evaluate-final','--device','cuda','--confirm-final','--ticket',TICKET_FILE)
finally:
    collect()
'@
    '08_render_export' = @'
# Kaggle stays feature-only. Export points here; render the actual VRM + real reference on the PC.
QUERY = 'আমি স্কুল যাই'
from bdsl.full.common import Context
from bdsl.full.dataset import Data
from bdsl.full.training import load_run,predict_text,predict_motion
from bdsl.full.evaluation import choose_runs
from bdsl.full.features import save_npz
from argparse import Namespace
ctx = Context(Namespace(project_root=CODE,input_dir=PACKAGE,work_dir=STATE,config=PACKAGE/'configs/study.yaml'))
data = Data(ctx); runs = choose_runs(ctx); device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
seed = 42
front,_ = load_run(ctx,ctx.source(runs[f'model_a:{seed}']['path']),data,device)
from bdsl.full.common import norm
gloss = ' '.join(predict_text(front,data,{'bangla_norm':norm(QUERY)},device)['tokens'])
if not gloss.strip(): raise RuntimeError('Empty predicted gloss; no target substitution')
folder = STATE/'render'/'kaggle_points'
folder.mkdir(parents=True,exist_ok=True)
info = {'query':QUERY,'predicted_gloss':gloss,'seed':seed,'models':[],'status':'POINTS_EXPORTED_VRM_NOT_RENDERED'}
for name in ('model_b','attn_bigru','progressive'):
    model,meta = load_run(ctx,ctx.source(runs[f'{name}:{seed}']['path']),data,device)
    p = predict_motion(model,data,{'gloss_norm':gloss},device)
    file = folder/f'points_{name}.npz'; save_npz(file,x=p['x'])
    info['models'].append({'name':name,'points':file.name,'points_sha256':sha(file),'frames':len(p['x']),'run_id':meta['run_id'],'guard_hit':p['guard_hit']})
(folder/'INFERENCE.json').write_text(json.dumps(info,ensure_ascii=False,indent=2),encoding='utf-8')
print('Predicted gloss:',gloss,'VRM and raw reference rendering: run render + serve on PC after return verification.')
collect()
'@
    '09_return_outputs' = @'
# Attach the latest saved outputs you want to return. No training or test scoring occurs here.
collect()
from IPython.display import FileLink,display
for file in sorted(WORK.glob('full_v1_results_*.zip')):
    print(file.name,'SHA-256:',sha(file)); display(FileLink(str(file)))
'@
}
$created = @()
foreach ($name in $bodies.Keys) {
    $body = $bodies[$name]
    if ($name -eq '08_render_export') { $body = "import torch`n" + $body }
    $cells = @(
        [ordered]@{id='overview';cell_type='markdown';metadata=@{};source=@("# BdSL full_v1 - $name`n","Private owner-only research workflow. Synthetic Bangla input -> original Names gloss. No raw videos/face mesh uploads. Current notebook execution: NOT_RUN until actually executed. See README_KAGGLE.md.`n")},
        [ordered]@{id='bootstrap';cell_type='code';metadata=@{};execution_count=$null;outputs=@();source=@($bootstrap)},
        [ordered]@{id='operation';cell_type='code';metadata=@{};execution_count=$null;outputs=@();source=@($body)}
    )
    $nb = [ordered]@{cells=$cells;metadata=@{kernelspec=@{display_name='Python 3';language='python';name='python3'};language_info=@{name='python'}};nbformat=4;nbformat_minor=5}
    $path = Join-Path $folder ($name + '.ipynb')
    [IO.File]::WriteAllText($path, ($nb | ConvertTo-Json -Depth 30), [Text.UTF8Encoding]::new($false))
    $check = Get-Content -Raw -LiteralPath $path | ConvertFrom-Json
    if ($check.cells.Count -ne 3 -or $check.nbformat -ne 4) { throw "Notebook JSON verification failed: $name" }
    $created += @{name=$name;sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash;status='JSON_VALIDATED_PYTHON_NOT_RUN'}
}
$created | ConvertTo-Json -Depth 5
