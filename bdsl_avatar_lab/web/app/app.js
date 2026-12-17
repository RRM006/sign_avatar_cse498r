// Avatar app: input -> /api/generate -> one avatar panel per motion model + the dataset reference.
// Every panel carries a chip that says what it is: Model output, Reference, Original video, Demo,
// and "Test model" when the app runs on an engineering subset.
import { Panel, parseVRM } from '/avatar/vrm_panel.js';

const $ = (id) => document.getElementById(id);
const els = { text: $('text'), generate: $('generate'), demo: $('demo'), clear: $('clear'), examples: $('examples'),
  status: $('status'), error: $('error'), notices: $('notices'), play: $('play'), replay: $('replay'),
  speed: $('speed'), mirror: $('mirror'), clock: $('clock'), panels: $('panels'), info: $('info'), mode: $('mode'),
  system: $('system') };
const state = { panels: [], video: null, t: 0, playing: false, speed: 1, mirror: false, last: performance.now(),
  vrmBuffer: null, busy: false, status: null, result: null, error: null, roundtrip: {}, results: null, resultsTab: 'val' };
window.labApp = state;   // for automated checks

const CHIP = { model: 'Model output', reference: 'Reference', video: 'Original video', demo: 'Demo', test: 'Test model' };
const PLACEHOLDER = `<div class="placeholder"><div class="placeholder-icon" aria-hidden="true">◎</div>
  <p>Enter a Bangla sentence and press <strong>Generate</strong>.</p><p class="muted">Or press <strong>Play demo</strong> to preview the avatar.</p></div>`;

const LOADING = `<div class="placeholder"><div class="spinner" aria-hidden="true"></div>
  <p>Generating the signing…</p><p class="muted">Model A writes the gloss, then each motion model creates the movement.</p></div>`;

const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
function setStatus(msg, busy = false) { els.status.textContent = msg; els.status.classList.toggle('busy', busy); }
function showError(msg) { state.error = msg; els.error.hidden = !msg; els.error.textContent = msg || ''; }
function setNotices(list) { els.notices.innerHTML = (list || []).map((n) => `<li>${esc(n)}</li>`).join(''); }
function setMode(text, cls, title = '') {
  els.mode.className = `pill ${cls}`;
  els.mode.title = title;
  els.mode.querySelector('.pill-text').textContent = text;
}

async function api(path, body) {
  const r = await fetch(path, body === undefined ? {} : { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  let data = null;
  try { data = await r.json(); } catch { /* not JSON */ }
  if (!r.ok) throw new Error(data?.error || `Server error ${r.status}`);
  return data;
}

async function vrmBuffer() {
  if (!state.vrmBuffer) {
    const r = await fetch('/assets/avatar.vrm');
    if (!r.ok) throw new Error('The avatar could not be loaded.');
    state.vrmBuffer = await r.arrayBuffer();
  }
  return state.vrmBuffer;
}

// ------------------------------------------------------------------ status
async function refreshStatus() {
  try {
    const s = await api('/api/status');
    state.status = s;
    const models = Object.entries(s.models);
    const motionLoaded = models.filter(([n, m]) => n !== 'model_a' && m.loaded).length;
    const test = s.workspace_kind === 'engineering_subset' || models.some(([, m]) => m.engineering);
    const detail = `Model A ${s.models.model_a.loaded ? 'loaded' : 'not loaded'} · ${motionLoaded} of 3 motion models · seed ${s.seed}`;
    if (!s.data_ready) setMode('Demo mode', 'warn', 'The dataset is not prepared yet. Only the demo is available.');
    else if (!s.models.model_a.loaded) setMode('Models not trained yet', 'warn', 'Dataset references and the demo are available.');
    else if (motionLoaded < 3) setMode(`${test ? 'Test models' : 'Models'} partly ready`, 'warn', detail);
    else setMode(test ? 'Test models ready' : 'Models ready', 'ok', detail);
    const device = s.device_name ? `${s.device_name}` : (String(s.device).startsWith('cuda') ? 'GPU' : 'CPU');
    els.system.textContent = `Running on ${device}`;
    els.generate.disabled = !s.data_ready;
    if (s.data_ready) {
      const ex = await api('/api/examples');
      els.examples.innerHTML = '<option value="">Example sentences</option>' +
        ex.examples.map((e) => `<option value="${esc(e.text)}">${esc(e.text)}</option>`).join('');
    }
  } catch (e) {
    setMode('Offline', 'off', 'The local server is not reachable.');
    showError('The app server is not running. Start it again with ./run_ui.sh');
  }
}

// ------------------------------------------------------------------ panels
function clearPanels(html) {
  for (const p of state.panels) p.panel?.dispose();
  state.panels = []; state.video = null; state.roundtrip = {};
  els.panels.innerHTML = html ?? '';
  els.play.disabled = true; els.replay.disabled = true; els.clock.textContent = '';
}

function panelShell(kind, title, meta, test) {
  const div = document.createElement('div');
  div.className = `panel ${kind}`;
  const chips = `<span class="chip ${kind}">${CHIP[kind]}</span>${test ? `<span class="chip test">${CHIP.test}</span>` : ''}`;
  div.innerHTML = `<div class="panel-head"><div class="chips">${chips}</div>
    <div class="title">${esc(title)}</div>${meta ? `<div class="meta">${esc(meta)}</div>` : ''}</div>`;
  els.panels.append(div);
  return div;
}

async function addMotionPanel(kind, title, meta, motion, test) {
  const div = panelShell(kind, title, meta, test);
  const canvas = document.createElement('canvas');
  const progress = document.createElement('div');
  progress.className = 'progress';
  progress.innerHTML = '<div></div>';
  const foot = document.createElement('div');
  foot.className = 'foot';
  div.append(canvas, progress, foot);
  const vrm = await parseVRM((await vrmBuffer()).slice(0));
  const panel = new Panel(vrm, canvas);
  panel.setMotion(motion);
  state.roundtrip[title] = panel.roundtrip();
  state.panels.push({ panel, motion, foot, bar: progress.firstChild, title, kind });
}

function addVideoPanel(url, title, meta) {
  const div = panelShell('video', title, meta);
  const video = document.createElement('video');
  video.src = url; video.muted = true; video.playsInline = true; video.preload = 'auto';
  const foot = document.createElement('div');
  foot.className = 'foot';
  foot.textContent = 'Original recording';
  video.onerror = () => { foot.textContent = 'The video could not be played.'; };
  div.append(video, foot);
  state.video = video;
}

function addUnavailablePanel(title, reason) {
  const div = panelShell('model', title, '');
  div.classList.add('unavailable');
  const body = document.createElement('div');
  body.className = 'body';
  body.textContent = reason.charAt(0).toUpperCase() + reason.slice(1);
  div.append(body);
}

function startPlayback() {
  state.t = 0; state.playing = true; state.last = performance.now();
  els.play.disabled = false; els.replay.disabled = false; els.play.textContent = 'Pause';
  if (state.video) { state.video.currentTime = 0; state.video.playbackRate = state.speed; state.video.play().catch(() => {}); }
}

function duration() {
  const motions = state.panels.map((p) => p.motion.n_frames / p.motion.fps);
  const v = state.video && Number.isFinite(state.video.duration) ? state.video.duration : 0;
  return Math.max(0, ...motions, v);
}

function loop(now) {
  const dt = Math.min(Math.max((now - state.last) / 1000, 0), 0.25);
  state.last = now;
  if (state.playing) {
    state.t += dt * state.speed;
    if (state.t >= duration() + 0.5) { state.playing = false; els.play.textContent = 'Play'; }
  }
  for (const p of state.panels) {
    const n = p.motion.n_frames;
    const f = Math.min(Math.floor(state.t * p.motion.fps), n - 1);
    p.panel.pose(f, state.mirror);
    p.panel.render(dt);
    const total = n / p.motion.fps;
    const ended = state.t * p.motion.fps >= n;
    p.bar.style.width = `${Math.min(100, ((f + 1) / n) * 100).toFixed(1)}%`;
    p.foot.innerHTML = `<span>${Math.min(state.t, total).toFixed(1)} s / ${total.toFixed(1)} s</span><span>${ended ? 'Finished' : `Frame ${f + 1} of ${n}`}</span>`;
    p.frame = f;
  }
  if (state.panels.length || state.video) els.clock.textContent = `${state.t.toFixed(1)} s / ${duration().toFixed(1)} s`;
  requestAnimationFrame(loop);
}

// ------------------------------------------------------------------ details
function infoHtml(r) {
  const words = r.input.words.map((w) => `<tr><td class="bn">${esc(w.word)}</td>
    <td>${w.known ? '<span class="tag yes">Known</span>' : '<span class="tag no">Not in vocabulary</span>'}</td><td>${w.training_count}</td></tr>`).join('');
  let html = `<h3>Input</h3><p class="bn big">${esc(r.input.normalized)}</p>
    <table><tr><th>Word</th><th>Status</th><th>In training</th></tr>${words}</table>`;
  if (r.gloss) {
    const toks = r.gloss.tokens.map((t) => `<tr><td class="bn">${esc(t.token)}</td><td>${t.training_count}</td></tr>`).join('');
    html += `<h3>Gloss (Model A)</h3><p class="bn big">${esc(r.gloss.text)}</p>
      <table><tr><th>Gloss word</th><th>In training</th></tr>${toks}</table>`;
  }
  const rows = r.models.map((m) => m.available
    ? `<tr><td>${esc(m.label)}</td><td>${m.seconds} s</td><td>${m.frames}</td><td>${m.inference_seconds} s</td></tr>`
    : `<tr><td>${esc(m.label)}</td><td colspan="3" class="muted">${esc(m.reason)}</td></tr>`).join('');
  if (r.models.length) html += `<h3>Motion models · seed ${r.seed}</h3><table><tr><th>Model</th><th>Length</th><th>Frames</th><th>Time</th></tr>${rows}</table>`;
  const ref = r.reference;
  if (ref.status === 'exact') {
    html += `<h3>Dataset reference</h3><p>Video ${esc(ref.index)} · ${esc(ref.split)} set</p>
      <p class="muted">Dataset gloss: <span class="bn">${esc(ref.gloss)}</span></p>
      ${ref.video_missing ? '<p class="muted">The original video file was not found.</p>' : ''}`;
  }
  html += `<p class="muted" style="margin-top:16px">Generated in ${r.seconds} s</p>`;
  return html;
}

// ------------------------------------------------------------------ study results
const resultsEls = { body: $('results-body'), val: $('tab-val'), test: $('tab-test'), refresh: $('results-refresh') };
const num = (v, d = 3) => (v === null || v === undefined || Number.isNaN(v) ? 'n/a' : Number(v).toFixed(d));
const RUN_LABEL = { model_a: 'Model A (Bangla to gloss)', model_b: 'Model B', attn_bigru: 'Attention BiGRU', progressive: 'Progressive Transformer' };

function cell(v) {
  if (!v) return '<td class="muted">n/a</td>';
  const ci = v.low !== null && v.high !== null ? `<span class="ci">[${num(v.low)}, ${num(v.high)}]</span>` : '';
  return `<td class="numcell">${num(v.estimate)}${ci}</td>`;
}

function resultsSetHtml(part, split, kind) {
  if (!part.available) return `<div class="empty-state">${esc(part.reason)}</div>`;
  const badges = [split === 'test'
    ? '<span class="chip final">Final test · one-time, official</span>'
    : '<span class="chip model">Validation set</span>'];
  if (part.partial) badges.push(`<span class="chip demo">Partial: missing ${esc(part.missing_runs.join(', '))}</span>`);
  if (kind === 'engineering_subset') badges.push('<span class="chip test">Engineering subset (test only)</span>');
  const head = part.models.map((m) => `<th title="${esc(m.key)}">${esc(m.label)}</th>`).join('');
  const rows = part.motion.map((r) => `<tr><td class="metric">${esc(r.label)}<span class="unit">${esc(r.unit)}${r.unit ? ' · ' : ''}${r.better === 'lower' ? 'lower is better' : 'near 1.0 is best'}</span></td>
    ${part.models.map((m) => cell(r.values[m.key])).join('')}</tr>`).join('');
  let html = `<div class="chips result-chips">${badges.join('')}<span class="muted small">Written ${esc(part.written || '')}</span></div>
    <h3>Motion: generated movement compared with the real recordings</h3>
    <div class="table-wrap"><table class="results"><tr><th>Measure</th>${head}</tr>${rows}</table></div>
    <p class="muted small">Values are averaged over the trained seeds; 95% block-bootstrap interval in brackets. A model is clearly better only when the intervals do not overlap. “True gloss” = the motion model given the dataset gloss; “Model A's gloss” = the full app path.</p>`;
  if (part.text.length) {
    const t = part.text.map((r) => `<tr><td>${esc(r.model === 'copy' ? 'Copy the input (baseline)' : 'Model A')}</td><td>${esc(r.seed || '-')}</td><td>${esc(r.subset.replaceAll('_', ' '))}</td>
      <td class="numcell">${num(r.wer, 2)}</td><td class="numcell">${num(r.bleu4, 2)}</td><td class="numcell">${num(r.chrf, 2)}</td></tr>`).join('');
    html += `<h3>Model A: Bangla to gloss</h3><div class="table-wrap"><table class="results"><tr><th>Model</th><th>Seed</th><th>Sentences</th><th>WER (lower better)</th><th>BLEU-4</th><th>chrF</th></tr>${t}</table></div>
      <p class="muted small">The Bangla inputs are synthetic and about 59% are exact copies of the gloss, so Model A is compared with copying the input, per sentence type.</p>`;
  }
  if (part.figures.length) {
    const v = encodeURIComponent(part.written || '');
    html += `<h3>Figures</h3><div class="figures">${part.figures.map((f) => `<a href="/media/figure/${split}/${encodeURIComponent(f)}?v=${v}" target="_blank" rel="noopener">
      <img loading="lazy" src="/media/figure/${split}/${encodeURIComponent(f)}?v=${v}" alt="${esc(f)}"><span>${esc(f.replace('.png', '').replaceAll('_', ' '))}</span></a>`).join('')}</div>`;
  }
  if (part.summary_file) html += `<p class="muted small">Full report: <code>${esc(part.summary_file)}</code></p>`;
  return html;
}

function trainingHtml(rows) {
  const done = rows.filter((r) => r.status === 'completed').length;
  const body = rows.map((r) => `<tr><td>${esc(RUN_LABEL[r.model] || r.model)}</td><td>${r.seed}</td>
    <td><span class="tag ${r.status === 'completed' ? 'yes' : r.status === 'not started' ? '' : 'no'}">${esc(r.status)}</span></td>
    <td class="numcell">${r.epochs ?? '-'}</td><td class="numcell">${r.best_validation === null || r.best_validation === undefined ? '-' : num(r.best_validation, 4)}</td></tr>`).join('');
  return `<h3>Training runs · ${done} of ${rows.length} completed</h3>
    <div class="table-wrap"><table class="results"><tr><th>Model</th><th>Seed</th><th>Status</th><th>Epochs</th><th>Best validation score</th></tr>${body}</table></div>`;
}

function renderResults() {
  const d = state.results;
  resultsEls.val.classList.toggle('active', state.resultsTab === 'val');
  resultsEls.test.classList.toggle('active', state.resultsTab === 'test');
  resultsEls.val.setAttribute('aria-selected', String(state.resultsTab === 'val'));
  resultsEls.test.setAttribute('aria-selected', String(state.resultsTab === 'test'));
  if (!d) return;
  const fa = d.final_attempt;
  const steps = `<div class="steps">
    <span class="step ${d.validation.available ? 'done' : ''}">Validation report ${d.validation.available ? 'ready' : 'not yet'}</span>
    <span class="step ${d.freeze.done ? 'done' : ''}">Study freeze ${d.freeze.done ? 'done' : 'not yet'}</span>
    <span class="step ${fa.state === 'COMPLETE' ? 'done' : fa.state !== 'not run' ? 'warn' : ''}">Final test ${fa.state === 'COMPLETE' ? 'done' : esc(fa.state.toLowerCase().replaceAll('_', ' '))}</span></div>`;
  const part = state.resultsTab === 'val' ? d.validation : d.final_test;
  resultsEls.body.innerHTML = steps + resultsSetHtml(part, state.resultsTab, d.workspace_kind) + trainingHtml(d.training);
}

async function loadResults() {
  try {
    state.results = await api('/api/results');
    renderResults();
  } catch (e) {
    resultsEls.body.innerHTML = `<div class="empty-state">${esc(e.message)}</div>`;
  }
}

resultsEls.val.onclick = () => { state.resultsTab = 'val'; renderResults(); };
resultsEls.test.onclick = () => { state.resultsTab = 'test'; renderResults(); };
resultsEls.refresh.onclick = loadResults;

// ------------------------------------------------------------------ actions
async function generate() {
  const text = els.text.value;
  if (state.busy) return;
  showError(''); setNotices([]);
  if (!text.trim()) { showError('Please enter a Bangla word or sentence.'); return; }
  state.busy = true; els.generate.disabled = true;
  setStatus('Generating…', true);
  clearPanels(LOADING);
  try {
    const r = await api('/api/generate', { text });
    state.result = r;
    els.panels.innerHTML = '';
    setNotices(r.notices);
    if (r.message) showError(r.message);
    const test = r.workspace_kind === 'engineering_subset';
    for (const m of r.models) {
      if (m.available) await addMotionPanel('model', m.label, `${m.seconds} s · ${m.frames} frames`, m.motion, test || m.engineering);
      else addUnavailablePanel(m.label, m.reason);
    }
    if (r.reference.status === 'exact') {
      if (r.reference.motion) await addMotionPanel('reference', `Dataset video ${r.reference.index}`, 'Recorded movement on the avatar', r.reference.motion);
      if (r.reference.video_url) addVideoPanel(r.reference.video_url, `Dataset video ${r.reference.index}`, `${r.reference.split} set`);
    }
    els.info.innerHTML = infoHtml(r);
    if (state.panels.length || state.video) startPlayback();
    else if (!els.panels.children.length) els.panels.innerHTML = PLACEHOLDER;
    setStatus(r.status === 'ok' ? `Done in ${r.seconds} s` : 'Partly done');
  } catch (e) {
    clearPanels(PLACEHOLDER);
    showError(e.message);
    setStatus('Not generated');
  } finally {
    state.busy = false; els.generate.disabled = !(state.status && state.status.data_ready);
  }
}

async function demo() {
  showError(''); setNotices([]);
  setStatus('Loading the demo…', true);
  clearPanels('');
  try {
    const d = await api('/api/demo');
    await addMotionPanel('demo', d.label, `${d.seconds} s · ${d.badge}`, d.motion);
    els.info.innerHTML = `<h3>Demo</h3><p>${esc(d.badge)}</p><p class="muted">A short wave, head turn and blink to preview the avatar and the player.</p>`;
    startPlayback();
    setStatus('Playing the demo');
  } catch (e) { showError(e.message); setStatus('Not loaded'); }
}

els.generate.onclick = generate;
els.demo.onclick = demo;
els.clear.onclick = () => { els.text.value = ''; showError(''); setNotices([]); clearPanels(PLACEHOLDER); els.info.innerHTML = '<p class="muted">Results will appear here.</p>'; setStatus('Ready'); els.text.focus(); };
els.text.addEventListener('keydown', (e) => { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) generate(); });
els.examples.onchange = () => { if (els.examples.value) { els.text.value = els.examples.value; els.examples.value = ''; els.text.focus(); } };
els.play.onclick = () => {
  if (!state.playing && state.t >= duration()) { startPlayback(); return; }
  state.playing = !state.playing;
  els.play.textContent = state.playing ? 'Pause' : 'Play';
  if (state.video) { if (state.playing) state.video.play().catch(() => {}); else state.video.pause(); }
};
els.replay.onclick = startPlayback;
els.speed.onchange = () => { state.speed = Number(els.speed.value); if (state.video) state.video.playbackRate = state.speed; };
els.mirror.onchange = () => { state.mirror = els.mirror.checked; };

refreshStatus();
loadResults();
requestAnimationFrame(loop);
