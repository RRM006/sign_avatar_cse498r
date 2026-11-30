import * as THREE from 'three';
import {Panel, loadVRM} from './viewer.js';
const params = new URLSearchParams(location.search);
const folder = (params.get('comparison') || '').replace(/\/?$/, '/');
const out = document.getElementById('out'), ctx = out.getContext('2d');
const status = document.getElementById('status'), video = document.getElementById('reference');
const state = {t: 0, playing: false, error: null, roundtrip: {}, saved: null};
window.bdslComparison = state;
async function get(name) { const r = await fetch(folder + name); if (!r.ok) throw Error(`${name}: ${r.status}`); return r.json(); }
async function main() {
  if (!folder.startsWith('/')) throw Error('Provide ?comparison=/versions/full_v1/render/query_folder/');
  const manifest = await get('RENDER_CONFIG.json');
  const motions = await Promise.all(manifest.models.map(m => get(m.motion)));
  const panels = [];
  for (const motion of motions) panels.push(new Panel(await loadVRM(), motion));
  panels.forEach(p => { state.roundtrip[p.motion.label] = p.roundtrip(); });
  const W = 480, H = 540, HEAD = 78, FOOT = 50;
  const renderer = new THREE.WebGLRenderer({canvas: document.getElementById('gl'), antialias: true});
  renderer.setPixelRatio(1); renderer.setSize(W * panels.length, H, false);
  out.width = W * (panels.length + 1); out.height = HEAD + H + FOOT;
  let referenceReady = false;
  if (manifest.reference.video_url) {
    video.src = manifest.reference.video_url;
    try { await new Promise((resolve, reject) => { video.onloadeddata = resolve; video.onerror = reject; video.load(); }); referenceReady = true; }
    catch { status.textContent = 'Reference video unavailable; model panels remain available.'; }
  }
  let last = performance.now(), recorder = null;
  const duration = Math.max(...motions.map(m => m.n_frames / m.fps), referenceReady ? video.duration : 0) + 1;
  async function restart() {
    state.playing = false; state.t = 0;
    if (referenceReady) { video.currentTime = 0; await video.play(); }
    last = performance.now(); state.playing = true;
  }
  function frame(now) {
    const dt = Math.min(Math.max((now - last) / 1000, 0), .25); last = now;
    if (state.playing) state.t += dt;
    if (state.t >= duration) { state.playing = false; video.pause(); if (recorder?.state === 'recording') recorder.stop(); }
    renderer.setScissorTest(true);
    panels.forEach((p, i) => {
      p.pose(Math.min(Math.floor(state.t * p.motion.fps), p.motion.n_frames - 1), false); p.vrm.update(dt);
      renderer.setViewport(i * W, 0, W, H); renderer.setScissor(i * W, 0, W, H); renderer.render(p.scene, p.camera);
    });
    ctx.fillStyle = 'white'; ctx.fillRect(0, 0, out.width, out.height);
    ctx.drawImage(renderer.domElement, W, HEAD);
    if (referenceReady) {
      const scale = Math.min(W / video.videoWidth, H / video.videoHeight);
      const w = video.videoWidth * scale, h = video.videoHeight * scale;
      ctx.drawImage(video, (W - w) / 2, HEAD + (H - h) / 2, w, h);
    }
    ctx.fillStyle = '#18232b'; ctx.font = '18px system-ui,"Nirmala UI",sans-serif';
    ctx.fillText(manifest.query, 12, 24); ctx.font = '13px system-ui,"Nirmala UI",sans-serif';
    ctx.fillText(`Predicted gloss: ${manifest.predicted_gloss}`, 12, 48);
    const refLabel = manifest.reference.status === 'exact_paired_sentence' ? 'Real: exact paired sentence' : 'Real: nearest reference (not ground truth)';
    ctx.fillText(referenceReady ? `${refLabel} — Index ${manifest.reference.index}` : 'Real reference unavailable', 10, HEAD + 22);
    panels.forEach((p, i) => {
      const ended = state.t >= p.motion.n_frames / p.motion.fps;
      ctx.fillText(`${p.motion.label}${ended ? ' — ENDED, holding final pose' : ''}`, (i + 1) * W + 10, HEAD + 22);
    });
    ctx.fillText('Same avatar / camera / light / smoothing. Native durations. Meaning not human-reviewed.', 12, HEAD + H + 25);
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
  document.getElementById('restart').onclick = () => restart().catch(fail);
  document.getElementById('record').onclick = async () => {
    if (recorder?.state === 'recording') return;
    if (!window.MediaRecorder) throw Error('This browser does not support MediaRecorder');
    const mimeType = ['video/webm;codecs=vp9', 'video/webm;codecs=vp8', 'video/webm'].find(t => MediaRecorder.isTypeSupported(t));
    if (!mimeType) throw Error('No browser WebM encoder available');
    const parts = []; recorder = new MediaRecorder(out.captureStream(manifest.render.fps), {mimeType});
    recorder.ondataavailable = e => { if (e.data.size) parts.push(e.data); };
    recorder.onstop = async () => {
      try {
        const blob = new Blob(parts, {type: mimeType});
        const response = await fetch(`/api/full-v1/save?folder=${encodeURIComponent(folder)}`, {method: 'POST', headers: {'X-Render-Token': manifest.save_token}, body: blob});
        if (!response.ok) throw Error(await response.text());
        state.saved = await response.json(); status.textContent = `Saved comparison.webm: ${state.saved.bytes} bytes. Playback/meaning review remains pending.`;
      } catch (e) { fail(e); }
    };
    await restart(); recorder.start(); status.textContent = 'Recording one native-duration pass…';
  };
  status.textContent = 'Ready. Restart to play; Record saves a WebM to this query folder. CDN access and a local VRM asset are required.';
  if (params.get('record') === '1') document.getElementById('record').click();
}
function fail(e) { state.error = String(e); status.textContent = String(e); console.error(e); }
main().catch(fail);
