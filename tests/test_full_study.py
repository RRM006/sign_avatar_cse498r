"""Full-study engineering regressions. Every fixture is synthetic, never the research test set."""
from argparse import Namespace
import copy
import json
import time
from pathlib import Path
import numpy as np
import pytest
import torch
import yaml
from bdsl.io import sha256_file, sha256_text_canonical
from bdsl.full.common import Context, digest, norm, read_csv, read_json, save_json, write_csv
from bdsl.full.data import validate_pairs, make_split
from bdsl.full.features import save_npz, load_feature, fit_scaler, preprocess
from bdsl.full.dataset import Data, batches
from bdsl.full.motion_models import build_motion, Progressive, lengths_from_log
from bdsl.full.metrics import motion_scores, derivative_amount, block_ci, text_scores
from bdsl.full.packaging import safe_relative, allowed_payload, write_manifest, verify_manifest

def tiny_config():
    common = dict(d=8,heads=2,enc_layers=1,dec_layers=1,ff=16,dropout=0.0)
    return dict(seeds=[42,43,44],fps=15,max_gap=5,max_source_tokens=64,max_output_tokens=8,
                max_seconds=2,frame_budget=32,physical_batch=2,effective_batch=2,
                epochs=1,patience=2,learning_rate=.001,weight_decay=0.,clip_grad=1.,
                checkpoint_steps=1,session_seconds=60,teacher_forcing_start=1.,teacher_forcing_end=1.,
                loss=dict(hand_weight=2.,lambda_vel=.5,lambda_len=.1,lambda_counter=1.),
                selection=dict(position=1.,velocity=.5,log_duration=.1),
                model_a=dict(emb=8,enc_hidden=4,dec_hidden=8,attn=4,dropout=0.),
                model_b=common.copy(),progressive=common.copy(),
                attn_bigru=dict(hidden=4,layers=1,dec_hidden=8,attention=4,dropout=0.),
                bootstrap=dict(replicates=20,confidence=95,seed=17))

def context(tmp_path):
    root = tmp_path/'project'; root.mkdir(parents=True)
    (root/'pyproject.toml').write_text('[project]\nname = "bdsl"\n',encoding='utf-8')
    cfg = root/'configs/full_v1/study.yaml'; cfg.parent.mkdir(parents=True)
    cfg.write_text(yaml.safe_dump(tiny_config()),encoding='utf-8')
    ctx = Context(Namespace(project_root=root,work_dir=None,input_dir=None,config=cfg,
                            device='cpu',seeds=[42],resume='auto',session_seconds=60,max_steps=None,overfit=0))
    rows = []
    for i,split in enumerate(('train','train','val','test'),1):
        sha = f'{i:064x}'; n = i+3
        x = np.full((n,208),i/10,dtype=np.float32)
        file = ctx.path(f'features/by_sha/{sha}.npz')
        save_npz(file,x=x,mask=np.ones((n,4),np.uint8),observed=np.ones((n,4),np.uint8),
                 interp=np.zeros((n,2),np.uint8),t_ms=np.arange(n)*1000/15,src_t_ms=np.arange(n)*1000/15,
                 src_frame=np.arange(n),shoulder_width_m=np.array(.4),blend_names=np.array(['f']*52),
                 meta=np.array(json.dumps({'source_sha256':sha,'feature_version':'fixture'})))
        rows.append(dict(index=str(i),canonical_index=str(i),sha256=sha,split=split,block_id=f'b{i}',
                         model_a_rep=True,gloss='আমি যাই',bangla='আমি যাই।',gloss_norm='আমি যাই',bangla_norm='আমি যাই',
                         sentence_type='same_as_gloss',frames=n,feature_sha256=sha256_file(file)))
    files = {}
    for split in ('train','val','test'):
        name=f'data/{split}.csv'; write_csv(ctx.path(name),[r for r in rows if r['split']==split])
        files[name]=sha256_text_canonical(ctx.path(name))
    save_json(ctx.path('data/DATA_FREEZE.json'),dict(status='READY',files=files,data_hash='d'*64,split_hash='b'*64,
              feature_hash='f'*64,annotation_hash='a'*64))
    preprocess(ctx)
    return ctx,rows

def test_pair_source_bytes_nonblank_and_copy_type(tmp_path):
    import openpyxl
    source,paired=tmp_path/'source.xlsx',tmp_path/'paired.xlsx'
    for path,rows in ((source,[['Index','Names'],[1,'খালা'],[2,'আমি যাই']]),
                      (paired,[['Index','Gloss (Names)','Bangla_Sentence','Sentence_Type'],
                               [1,'খালা','খালা।','expanded'],[2,'আমি যাই','আমি যাই।','same_as_gloss']])):
        b=openpyxl.Workbook()
        for row in rows:b.active.append(row)
        b.save(path)
    before=sha256_file(source)
    rows=validate_pairs(source,paired)
    assert rows[0]['type_reclassified'] and rows[0]['sentence_type']=='same_as_gloss'
    assert rows[1]['gloss']=='আমি যাই' and sha256_file(source)==before
    b=openpyxl.load_workbook(paired); b.active.cell(2,3).value=None; b.save(paired)
    with pytest.raises(ValueError,match='Empty input'):validate_pairs(source,paired)

def test_connected_duplicate_and_exposure_components():
    rows=[dict(index=str(i),sha256=f'h{i}',gloss_norm=f'g{i}',bangla_norm=f's{i}',draft_block='',
               draft_split='test',prior_exposure=False) for i in range(1,6)]
    rows[0]['sha256']=rows[1]['sha256']
    rows[1]['bangla_norm']=rows[2]['bangla_norm']
    rows[2]['prior_exposure']=True
    result=make_split(rows,[(3,4)])
    assert len({r['block_id'] for r in result[:4]})==1
    assert {r['split'] for r in result[:4]}=={'val'}
    assert result[4]['split']=='test'

def test_context_record_does_not_replace_step_status(tmp_path):
    ctx,_=context(tmp_path)
    ctx.record('unit','PASS',status='READY')
    r=read_json(ctx.path('state/steps/unit.json'))
    assert r['status']=='PASS' and r['artifact_status']=='READY'

def test_test_population_and_feature_bytes_are_guarded(tmp_path):
    ctx,rows=context(tmp_path);data=Data(ctx)
    with pytest.raises(ValueError,match='Test rows'):ctx.rows('test')
    with pytest.raises(ValueError,match='outside'):data.feature(rows[-1]['sha256'])
    with pytest.raises(ValueError,match='consumed'):Data(ctx,allow_test=True)
    file=ctx.path(f"features/by_sha/{rows[0]['sha256']}.npz")
    file.write_bytes(file.read_bytes()+b'tamper')
    with pytest.raises(ValueError,match='bytes differ'):data.feature(rows[0]['sha256'])

def test_scaler_fit_train_only_and_missing_hand_values_excluded(tmp_path):
    ctx,_=context(tmp_path)
    data=Data(ctx)
    assert np.allclose(data.std.mean,(4*.1+5*.2)/9)  # frame-weighted train only; val/test are larger

def test_streaming_scaler_uses_valid_frames_not_missing_zeroes():
    a=dict(x=np.ones((3,208)),mask=np.ones((3,4),bool))
    b=dict(x=np.full((3,208),100.),mask=np.array([[1,0,0,0]]*3,bool))
    mean,sd,count=fit_scaler([a,b])
    assert mean[0]==pytest.approx(50.5) and mean[30]==pytest.approx(1.)
    assert count[0]==6 and count[30]==3

def test_feature_schema_rejects_dense_face_arrays_but_not_478_frames(tmp_path):
    n=478
    p=tmp_path/'f.npz'
    arrays=dict(x=np.zeros((n,208),np.float32),mask=np.ones((n,4),np.uint8),observed=np.ones((n,4),np.uint8),
                interp=np.zeros((n,2),np.uint8),t_ms=np.arange(n,dtype=float),src_t_ms=np.arange(n,dtype=float),
                src_frame=np.arange(n),shoulder_width_m=np.array(.4),blend_names=np.array(['f']*52),meta=np.array('{}'))
    save_npz(p,**arrays); assert len(load_feature(p)['x'])==478
    save_npz(p,**arrays,face_mesh=np.zeros((n,478,3)))
    with pytest.raises(ValueError,match='Unexpected feature keys'):load_feature(p)

def test_buckets_keep_every_item_and_full_long_clip():
    rows=[dict(frames=n,bangla_norm='a') for n in (4,100,3,7,5)]
    groups=batches(rows,dict(frame_budget=12,physical_batch=3),torch.Generator().manual_seed(4))
    assert sorted(i for group in groups for i in group)==list(range(5))
    assert [1] in groups

@pytest.mark.parametrize('name',['model_b','attn_bigru','progressive'])
def test_motion_families_backward_and_native_inference(name):
    torch.manual_seed(42)
    model=build_motion(name,10,tiny_config())
    tokens=torch.tensor([[4,5],[6,0]])
    lengths=torch.tensor([4,3]);target=torch.randn(2,4,208)
    output,log_length,extra=model.training_output(tokens,lengths,target)
    loss=output.square().mean()+log_length.square().mean()+extra.get('counter_loss',0)
    loss.backward()
    assert output.shape==target.shape and all(torch.isfinite(p.grad).all() for p in model.parameters() if p.grad is not None)
    result=model.infer(tokens,8)
    assert len(result)==2 and all(2<=len(r['z'])<=8 for r in result)
    if name=='progressive': assert all(np.all(np.diff(r['counter'])>=0) for r in result)

def test_progressive_decoder_cannot_read_future_pose():
    model=Progressive(10,**tiny_config()['progressive']);model.eval()
    memory,pad,length=model.encode(torch.tensor([[4,5]]))
    a=torch.randn(1,5,208);b=a.clone();b[:,3:]+=100
    counters=torch.arange(5)[None].float()/5
    with torch.no_grad():
        x,_=model.decode(a,counters,memory,pad,length)
        y,_=model.decode(b,counters,memory,pad,length)
    assert torch.allclose(x[:,:3],y[:,:3],atol=1e-5)

def test_duration_guard_does_not_use_a_reference_length():
    lengths,hits=lengths_from_log(torch.tensor([0.,100.]),12)
    assert lengths.tolist()==[2,12] and hits.tolist()==[False,True]
    with pytest.raises(ValueError,match='Nonfinite'):lengths_from_log(torch.tensor([float('nan')]),12)

def test_metric_masks_native_derivatives_and_units():
    x=np.zeros((6,208));x[:,0]=np.arange(6)/15
    m=np.ones((6,4),bool);m[:,1]=False
    result=motion_scores(x.copy(),x,m,15)
    assert result['mpjpe_body_sw']==0 and result['mpjpe_lhand_mm'] is None
    assert result['velocity_body_ratio']==pytest.approx(1) and result['duration_error_s']==0
    assert derivative_amount(np.zeros((4,2,3)),np.zeros(4,bool),1,15) is None
    ci=block_ci([1,1,8],['same','same','other'],replicates=50,seed=4)
    assert ci['blocks']==2 and ci['items']==3 and ci['estimate']==pytest.approx(10/3)

def test_copy_baseline_is_separate_and_identical_corpus_scores_are_actual():
    rows=[dict(index='1',gloss_norm='আমি যাই')]
    result=text_scores(rows,{'1':'আমি যাই।'})
    assert result['wer']==0 and result['chrf']==pytest.approx(100)

def test_once_only_marker_and_final_preflight(tmp_path):
    from bdsl.full.protocol import exclusive_json,evaluate_final
    p=tmp_path/'attempt.json';exclusive_json(p,{'state':'CONSUMED'})
    with pytest.raises(FileExistsError):exclusive_json(p,{'state':'RESET'})
    class NoRead:
        args=Namespace(confirm_final=False)
        def source(self,*a):raise AssertionError('No heldout/preflight data should be read')
    with pytest.raises(ValueError,match='explicit'):evaluate_final(NoRead())

@pytest.mark.parametrize('name',['../data.csv','/root/x','a\\b','C:/video.mp4'])
def test_package_transport_rejects_traversal(name):
    with pytest.raises(ValueError):safe_relative(name)

def test_package_allowlist_and_transport_tamper(tmp_path):
    assert allowed_payload('features/by_sha/'+'a'*64+'.npz')
    assert not allowed_payload('features/raw_video.mp4')
    assert not allowed_payload('data/PRIVATE_REVIEWER.csv')
    (tmp_path/'x.csv').write_text('value\n1\n',encoding='utf-8')
    write_manifest(tmp_path,'OUTPUT_MANIFEST.csv')
    assert len(verify_manifest(tmp_path,'OUTPUT_MANIFEST.csv'))==1
    (tmp_path/'x.csv').write_text('value\n2\n',encoding='utf-8')
    with pytest.raises(ValueError,match='hash mismatch'):verify_manifest(tmp_path,'OUTPUT_MANIFEST.csv')

def test_exact_and_unavailable_reference_paths_do_not_download(tmp_path):
    from bdsl.full.reference import retrieve
    ctx,_=context(tmp_path);ctx.args.pool='train'
    result=retrieve(ctx,'আমি যাই।')
    assert result['status']=='exact_paired_sentence' and result['index']=='1'
    result=retrieve(ctx,'unseen sentence')
    assert result['status']=='semantic_unavailable' and result['index'] is None

def test_continuous_checkpoint_resume_matches_uninterrupted(tmp_path,monkeypatch):
    from bdsl.full import training
    # Tiny train/validation fixture, one epoch, dropout off; no research/test population is scored.
    left,_=context(tmp_path/'left')
    right,_=context(tmp_path/'right')
    left.args.max_steps=1
    interrupted=training.train_seed(left,'model_b',42,time.monotonic()+60,'auto')
    assert interrupted['status']=='interrupted'
    left.args.max_steps=None
    resumed=training.train_seed(left,'model_b',42,time.monotonic()+60,'auto')
    continuous=training.train_seed(right,'model_b',42,time.monotonic()+60,'auto')
    a=torch.load(Path(resumed['run_dir'])/'last.pt',weights_only=True)
    b=torch.load(Path(continuous['run_dir'])/'last.pt',weights_only=True)
    assert a['state']['steps']==b['state']['steps']
    assert all(torch.equal(a['model'][k],b['model'][k]) for k in a['model'])

def test_manifest_cache_checkpoints_in_batches_and_reuses_valid_records(tmp_path,monkeypatch):
    from bdsl.full import data as module
    import bdsl.data.video as videos
    raw=tmp_path/'videos';raw.mkdir()
    out=tmp_path/'derived'
    class Stub:
        root=tmp_path
        args=Namespace(video_root=raw,refresh_hashes=False)
        def path(self,name):return out/name
        def source(self,name):return out/name
        def record(self,*a,**k):pass
    ctx=Stub()
    pairs=[]
    for i in range(26):
        (raw/f'{i}.mp4').write_bytes(b'synthetic fixture')
        pairs.append(dict(index=str(i),gloss_norm=f'g{i}',bangla_norm=f'b{i}'))
    write_csv(ctx.path('data/paired_manifest.csv'),pairs)
    probes=[]
    def probe(path):
        probes.append(path.name)
        stat=path.stat()
        return dict(bytes=stat.st_size,mtime_ns=stat.st_mtime_ns,opened=True,decode_ok=True,
                    sha256=f'{int(path.stem):064x}',duration_s=1.)
    checkpoints=[]
    real_save=module.save_json
    def save(path,value):
        if path.name=='manifest_cache.json':checkpoints.append(len(value))
        return real_save(path,value)
    monkeypatch.setattr(videos,'probe_video',probe)
    monkeypatch.setattr(module,'save_json',save)
    result=module.manifest(ctx)
    assert result['rows']==26 and checkpoints==[25,26] and len(probes)==26
    probes.clear();checkpoints.clear()
    assert module.manifest(ctx)['rows']==26
    assert probes==[] and checkpoints==[]
