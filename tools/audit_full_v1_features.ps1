# Read-only NPZ/NPY integrity/provenance audit using the existing Node runtime, not Python.
# Does not extract new features, modify existing files or calculate research model metrics.
[CmdletBinding()]
param([string]$NodePath='')
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
if(-not $NodePath){$NodePath=(Get-Command node -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source}
$stamp=Get-Date -Format 'yyyyMMddTHHmmssfff'
$out=Join-Path $root ('work/full_v1/recovery/audit_'+$stamp)
New-Item -ItemType Directory -Path $out -Force | Out-Null
$script=@'
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import crypto from 'node:crypto';
const root=path.resolve(process.argv[2]), output=path.resolve(process.argv[3]);
const folder=path.join(root,'versions/full_v1/features/by_sha');
const readJSON=p=>JSON.parse(fs.readFileSync(p,'utf8').replace(/^\uFEFF/,''));
const stage=readJSON(path.join(root,'versions/full_v1/state/steps/P04_extract.json'));
const names=fs.readdirSync(folder).filter(n=>/^[0-9a-f]{64}\.npz$/.test(n)).sort();
const extras=fs.readdirSync(folder).filter(n=>!names.includes(n));
const keys=['x','mask','observed','interp','t_ms','src_t_ms','src_frame','shoulder_width_m','blend_names','meta'];
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const canonical=b=>Buffer.from(b.toString('utf8').replace(/^\uFEFF/,'').replace(/\r\n?/g,'\n'),'utf8');
const crcTable=new Uint32Array(256);
for(let i=0;i<256;i++){let c=i;for(let j=0;j<8;j++)c=(c&1)?0xedb88320^(c>>>1):c>>>1;crcTable[i]=c>>>0;}
function crc32(b){let c=0xffffffff;for(const value of b)c=crcTable[(c^value)&255]^(c>>>8);return (c^0xffffffff)>>>0;}
function unzip(buffer){
  let end=-1;
  for(let i=buffer.length-22;i>=Math.max(0,buffer.length-65557);i--){
    if(buffer.readUInt32LE(i)===0x06054b50 && i+22+buffer.readUInt16LE(i+20)===buffer.length){end=i;break;}
  }
  if(end<0)throw Error('ZIP end record unavailable');
  const n=buffer.readUInt16LE(end+10); let offset=buffer.readUInt32LE(end+16);
  const entries={};
  for(let k=0;k<n;k++){
    if(buffer.readUInt32LE(offset)!==0x02014b50)throw Error('Invalid ZIP directory');
    const method=buffer.readUInt16LE(offset+10), crc=buffer.readUInt32LE(offset+16), packed=buffer.readUInt32LE(offset+20), size=buffer.readUInt32LE(offset+24);
    const nl=buffer.readUInt16LE(offset+28),el=buffer.readUInt16LE(offset+30),cl=buffer.readUInt16LE(offset+32);
    const name=buffer.toString('utf8',offset+46,offset+46+nl), loc=buffer.readUInt32LE(offset+42);
    if(Object.hasOwn(entries,name)||size>128*1024*1024)throw Error('Duplicate/oversized NPZ member');
    if(buffer.readUInt32LE(loc)!==0x04034b50)throw Error('Invalid local ZIP header');
    const start=loc+30+buffer.readUInt16LE(loc+26)+buffer.readUInt16LE(loc+28);
    const payload=buffer.subarray(start,start+packed);
    entries[name]=method===8?zlib.inflateRawSync(payload,{maxOutputLength:128*1024*1024}):method===0?payload:null;
    if(!entries[name]||entries[name].length!==size)throw Error('Invalid decompressed size/method');
    if(crc32(entries[name])!==crc)throw Error('ZIP CRC mismatch');
    offset+=46+nl+el+cl;
  }
  return entries;
}
function npy(b){
  if(b.subarray(0,6).toString('latin1')!=='\x93NUMPY')throw Error('Not an NPY array');
  const major=b[6],prefix=major===1?10:12;
  if(![1,2,3].includes(major))throw Error('Unknown NPY format');
  const length=major===1?b.readUInt16LE(8):b.readUInt32LE(8);
  const header=b.toString('utf8',prefix,prefix+length);
  const dtype=header.match(/['"]descr['"]\s*:\s*['"]([^'"]+)['"]/)?.[1];
  const shapeText=header.match(/['"]shape['"]\s*:\s*\(([^)]*)\)/)?.[1];
  if(!dtype||shapeText===undefined||!header.match(/['"]fortran_order['"]\s*:\s*False/))throw Error('Unsupported NPY header');
  const shape=shapeText.split(',').map(s=>s.trim()).filter(Boolean).map(Number);
  if(shape.some(v=>!Number.isSafeInteger(v)||v<0))throw Error('Invalid shape');
  const type=dtype.match(/^([<|=])([fiuUb])(\d+)$/);
  if(!type)throw Error('Object/unsupported dtype');
  const width=Number(type[3])*(type[2]==='U'?4:1), count=shape.reduce((a,b)=>a*b,1);
  const data=b.subarray(prefix+length);
  if(!Number.isSafeInteger(count)||data.length!==width*count)throw Error('NPY byte/shape disagreement');
  return {dtype,kind:type[2],width,count,shape,data};
}
function numeric(a,i){
  const p=i*a.width;
  if(a.kind==='f'&&a.width===4)return a.data.readFloatLE(p);
  if(a.kind==='f'&&a.width===8)return a.data.readDoubleLE(p);
  if(a.kind==='i'&&a.width===4)return a.data.readInt32LE(p);
  if(a.kind==='i'&&a.width===8)return Number(a.data.readBigInt64LE(p));
  if((a.kind==='u'||a.kind==='b')&&a.width===1)return a.data[p];
  throw Error('Unsupported numeric dtype');
}
function unicode(a,index=0){
  if(a.kind!=='U')throw Error('Expected Unicode metadata');
  let text='';
  for(let p=index*a.width;p<(index+1)*a.width;p+=4){const c=a.data.readUInt32LE(p);if(c)text+=String.fromCodePoint(c);}
  return text;
}
const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const implementation=new Map(), valid=[], errors=[];
let totalFrames=0, firstTime=null,lastTime=null;
for(const name of names){
  try{
    const file=path.join(folder,name),bytes=fs.readFileSync(file), zipped=unzip(bytes);
    if(!same(Object.keys(zipped).sort(),keys.map(k=>k+'.npy').sort()))throw Error('Unexpected feature keys/pixel/mesh payload');
    const arrays=Object.fromEntries(keys.map(k=>[k,npy(zipped[k+'.npy'])]));
    const n=arrays.x.shape[0];
    if(n<2||!same(arrays.x.shape,[n,208]))throw Error('Invalid feature dimensions');
    for(const key of ['mask','observed'])if(!same(arrays[key].shape,[n,4]))throw Error('Invalid part-mask shape');
    if(!same(arrays.interp.shape,[n,2]))throw Error('Invalid interpolation shape');
    for(const key of ['t_ms','src_t_ms','src_frame'])if(!same(arrays[key].shape,[n]))throw Error('Invalid timing shape');
    if(arrays.shoulder_width_m.count!==1||!(numeric(arrays.shoulder_width_m,0)>0))throw Error('Invalid shoulder scale');
    if(!same(arrays.blend_names.shape,[52])||arrays.meta.count!==1)throw Error('Invalid expression/metadata shape');
    for(let i=0;i<arrays.x.count;i++)if(!Number.isFinite(numeric(arrays.x,i)))throw Error('Nonfinite points');
    for(const key of ['mask','observed','interp'])for(let i=0;i<arrays[key].count;i++)if(![0,1].includes(numeric(arrays[key],i)))throw Error('Invalid mask flag');
    for(const key of ['t_ms','src_t_ms','src_frame']){
      let previous=-Infinity;
      for(let i=0;i<n;i++){const v=numeric(arrays[key],i);if(!Number.isFinite(v)||(i&&(key==='t_ms'?v<=previous:v<previous)))throw Error('Invalid timestamps');previous=v;}
    }
    const meta=JSON.parse(unicode(arrays.meta));
    if(meta.feature_version!==stage.feature_version||meta.source_sha256!==name.slice(0,64))throw Error('Feature/source identity differs');
    for(const [rel,wanted] of Object.entries(meta.implementation||{})){
      if(!implementation.has(rel))implementation.set(rel,hash(canonical(fs.readFileSync(path.join(root,'src/bdsl',rel)))));
      if(implementation.get(rel)!==wanted)throw Error('Extraction source changed: '+rel);
    }
    if(Object.keys(meta.implementation||{}).length!==4)throw Error('Missing extraction source fingerprints');
    const stat=fs.statSync(file);firstTime=firstTime===null?stat.mtimeMs:Math.min(firstTime,stat.mtimeMs);lastTime=lastTime===null?stat.mtimeMs:Math.max(lastTime,stat.mtimeMs);
    valid.push({sha256:name.slice(0,64),index:String(meta.index),frames:n,feature_sha256:hash(bytes),bytes:bytes.length});totalFrames+=n;
  }catch(e){errors.push({file:name,error:String(e.message||e)});}
}
const report={schema:'bdsl-full-feature-recovery-audit-v1',at:new Date().toISOString(),
  status:errors.length?'FAIL':'PASS',expected_unique:stage.expected_unique,files_seen:names.length,
  valid_files:valid.length,remaining:stage.expected_unique-valid.length,total_frames:totalFrames,
  feature_version:stage.feature_version,extraction_source_files_verified:implementation.size,
  first_saved_utc:firstTime===null?null:new Date(firstTime).toISOString(),last_saved_utc:lastTime===null?null:new Date(lastTime).toISOString(),
  leftover_generated_files:extras,errors,files:valid,
  scope:'Independent archive/NPY finite/mask/time/source checks only; not research model scoring or full semantic QC'};
fs.writeFileSync(output,JSON.stringify(report,null,2),'utf8');
console.log(JSON.stringify({...report,files:undefined,report:output},null,2));
if(errors.length)process.exitCode=2;
'@
$scriptPath=Join-Path $out 'audit.mjs'
$reportPath=Join-Path $out 'feature_audit.json'
[IO.File]::WriteAllText($scriptPath,$script,[Text.UTF8Encoding]::new($false))
. (Join-Path $PSScriptRoot 'p01_native.ps1')
$result=Invoke-P01Native -FilePath $NodePath -ArgumentList @($scriptPath,$root,$reportPath) -LogPath (Join-Path $out 'audit.log')
$result.Output | ForEach-Object {Write-Output $_}
if($result.ExitCode -ne 0){throw ('Feature audit failed: '+$reportPath)}
$report=Get-Content -Raw -LiteralPath $reportPath | ConvertFrom-Json
if($report.status -ne 'PASS'){throw 'Feature audit did not pass'}
Write-Output ('Recovery audit report: '+$reportPath)
