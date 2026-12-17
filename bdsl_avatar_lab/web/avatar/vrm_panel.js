// Avatar panel: plays one bdsl-motion-v1 file on one VRM avatar.
// The retargeting below is the same algorithm as the main project's web/avatar_viewer/viewer.js and
// src/bdsl/avatar/retarget.py (solve), using the loaded model's own rest directions. Unlike the
// original viewer, this module has no side effects on import (no DOM access, no auto-start), so
// the app can create as many panels as it needs.
// Quaternions are in VRM 1.0 model space (+X model's left, +Y up, +Z front); for VRM 0.x models the
// x and z parts are negated, as three-vrm's examples do.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { VRMLoaderPlugin, VRMUtils } from '@pixiv/three-vrm';

const FINGERS = { Thumb: ['Metacarpal', 'Proximal', 'Distal'], Index: ['Proximal', 'Intermediate', 'Distal'],
  Middle: ['Proximal', 'Intermediate', 'Distal'], Ring: ['Proximal', 'Intermediate', 'Distal'],
  Little: ['Proximal', 'Intermediate', 'Distal'] };
const SIDES = ['left', 'right'];

const v3 = (a) => new THREE.Vector3(a[0], a[1], a[2]);
const isHandBone = (name, side) => name.startsWith(side) &&
  (name.endsWith('Hand') || Object.keys(FINGERS).some((f) => name.includes(f)));

function basis(a, b) {
  const x = a.clone();
  if (x.lengthSq() < 1e-18) return null;
  x.normalize();
  const y = b.clone().sub(x.clone().multiplyScalar(b.dot(x)));
  if (y.lengthSq() < 1e-18) return null;
  y.normalize();
  return new THREE.Matrix4().makeBasis(x, y, new THREE.Vector3().crossVectors(x, y));
}

function measureDirs(vrm, restDirs = null, restQ = null) {
  vrm.scene.updateMatrixWorld(true);
  const node = (n) => vrm.humanoid.getRawBoneNode(n);
  const P = (n) => (node(n) ? node(n).getWorldPosition(new THREE.Vector3()) : null);
  const sub = (a, b) => (a && b ? a.clone().sub(b) : null);
  const d = {};
  const lu = P('leftUpperArm'), ru = P('rightUpperArm');
  d.spine = [sub(lu.clone().add(ru).multiplyScalar(0.5), P('hips')), sub(lu, ru)];
  for (const s of SIDES) {
    d[`${s}UpperArm`] = sub(P(`${s}LowerArm`), P(`${s}UpperArm`));
    d[`${s}LowerArm`] = sub(P(`${s}Hand`), P(`${s}LowerArm`));
    d[`${s}Hand`] = [sub(P(`${s}MiddleProximal`), P(`${s}Hand`)), sub(P(`${s}IndexProximal`), P(`${s}LittleProximal`))];
    for (const [f, segs] of Object.entries(FINGERS)) {
      const n = segs.map((g) => `${s}${f}${g}`);
      d[n[0]] = sub(P(n[1]), P(n[0]));
      d[n[1]] = sub(P(n[2]), P(n[1]));
      d[n[2]] = sub(P(n[2]), P(n[1]));
      if (restDirs && restQ && node(n[2]) && restDirs[n[2]]) {
        const now = node(n[2]).getWorldQuaternion(new THREE.Quaternion());
        d[n[2]] = restDirs[n[2]].clone().applyQuaternion(now.multiply(restQ[n[2]].clone().invert()));
      }
    }
  }
  return d;
}

function worldQuats(vrm) {
  vrm.scene.updateMatrixWorld(true);
  const q = {};
  for (const name of Object.keys(vrm.humanoid.humanBones)) {
    const n = vrm.humanoid.getRawBoneNode(name);
    if (n) q[name] = n.getWorldQuaternion(new THREE.Quaternion());
  }
  return q;
}

function frameTargets(motion, t, mirror) {
  const ft = {};
  for (const [name, { kind, values }] of Object.entries(motion.targets)) ft[name] = { kind, v: values[t] };
  const w = { left: motion.hand_weight.left[t], right: motion.hand_weight.right[t] };
  if (!mirror) return { ft, w };
  const swap = (n) => n.replace(/^left/, '@').replace(/^right/, 'left').replace(/^@/, 'right');
  const mx = (a) => [-a[0], a[1], a[2]];
  const m = {};
  for (const [name, { kind, v }] of Object.entries(ft)) {
    m[swap(name)] = { kind, v: kind === 'dir' ? mx(v) : kind === 'frame' ? [mx(v[0]), mx(v[1])] : [v[0], -v[1], -v[2], v[3]] };
  }
  return { ft: m, w: { left: w.right, right: w.left } };
}

function solve(bones, ft, rest, w) {
  const model = {}, local = {};
  for (const { name, parent, kind } of bones) {
    const qp = parent ? model[parent] : new THREE.Quaternion();
    let qb = qp.clone();
    const t = ft[name];
    if (kind === 'dir' && rest[name]) {
      const d = v3(t.v);
      if (d.lengthSq() > 1e-18) {
        const r = rest[name].clone().applyQuaternion(qp).normalize();
        qb = new THREE.Quaternion().setFromUnitVectors(r, d.normalize()).multiply(qp);
      }
    } else if (kind === 'frame' && rest[name] && rest[name][0] && rest[name][1]) {
      const bt = basis(v3(t.v[0]), v3(t.v[1])), br = basis(rest[name][0], rest[name][1]);
      if (bt && br) qb = new THREE.Quaternion().setFromRotationMatrix(bt.multiply(br.transpose()));
    } else if (kind === 'quat') {
      qb = new THREE.Quaternion(...t.v).normalize();
    }
    let loc = qp.clone().invert().multiply(qb);
    for (const s of SIDES) if (isHandBone(name, s)) loc = new THREE.Quaternion().slerp(loc, w[s]);
    local[name] = loc.normalize();
    model[name] = qp.clone().multiply(local[name]);
  }
  return local;
}

export class Panel {
  // canvas: the <canvas> this panel renders into (one WebGL renderer per panel).
  constructor(vrm, canvas) {
    this.vrm = vrm; this.motion = null; this.rest = measureDirs(vrm); this.restQ = worldQuats(vrm);
    this.isV0 = vrm.meta?.metaVersion === '0';
    this.scene = new THREE.Scene();
    this.scene.background = new THREE.Color(0xeef2f7);
    this.scene.add(new THREE.AmbientLight(0xffffff, 1.2));
    const light = new THREE.DirectionalLight(0xffffff, 2.2);
    light.position.set(1, 1.5, 2);
    this.scene.add(light, vrm.scene);
    this.camera = new THREE.PerspectiveCamera(30, 480 / 540, 0.1, 20);
    this.camera.position.set(0, 1.15, 2.3);
    this.camera.lookAt(0, 1.12, 0);
    this.canvas = canvas;
    this.renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  }

  setMotion(motion) { this.motion = motion; this.resetPose(); }

  resetPose() {
    for (const name of Object.keys(this.vrm.humanoid.humanBones)) {
      const node = this.vrm.humanoid.getNormalizedBoneNode(name);
      if (node) node.quaternion.identity();
    }
    const em = this.vrm.expressionManager;
    if (em) for (const e of em.expressions) em.setValue(e.expressionName, 0);
  }

  pose(t, mirror) {
    if (!this.motion) return null;
    const { ft, w } = frameTargets(this.motion, t, mirror);
    const local = solve(this.motion.bones, ft, this.rest, w);
    for (const [name, q] of Object.entries(local)) {
      const node = this.vrm.humanoid.getNormalizedBoneNode(name);
      if (node) node.quaternion.set(this.isV0 ? -q.x : q.x, q.y, this.isV0 ? -q.z : q.z, q.w);
    }
    const em = this.vrm.expressionManager;
    if (em) {
      for (const [k, arr] of Object.entries(this.motion.expressions)) {
        const name = mirror ? (k === 'blinkLeft' ? 'blinkRight' : k === 'blinkRight' ? 'blinkLeft' : k) : k;
        if (em.getExpression(name)) em.setValue(name, arr[t]);
      }
    }
    return ft;
  }

  render(dt) {
    const c = this.canvas;
    const w = c.clientWidth, h = c.clientHeight;
    if (w && h && (c.width !== Math.round(w * this.renderer.getPixelRatio()) || c.height !== Math.round(h * this.renderer.getPixelRatio()))) {
      this.renderer.setSize(w, h, false);
      this.camera.aspect = w / h;
      this.camera.updateProjectionMatrix();
    }
    this.vrm.update(dt);
    this.renderer.render(this.scene, this.camera);
  }

  // Round-trip on the real avatar: angle between each posed bone and its target (hands only where present).
  roundtrip() {
    const errs = { body: [], hands: [], fingers: [] };
    const angle = (a, b) => THREE.MathUtils.radToDeg(a.clone().normalize().angleTo(b.clone().normalize()));
    for (let t = 0; t < this.motion.n_frames; t++) {
      const ft = this.pose(t, false);
      this.vrm.humanoid.update();
      const got = measureDirs(this.vrm, this.rest, this.restQ);
      for (const { name, kind } of this.motion.bones) {
        const side = SIDES.find((s) => isHandBone(name, s));
        if (side && this.motion.hand_weight[side][t] < 1) continue;
        if (kind === 'dir' && got[name] && v3(ft[name].v).lengthSq() > 1e-18) {
          errs[Object.keys(FINGERS).some((f) => name.includes(f)) ? 'fingers' : 'body'].push(angle(got[name], v3(ft[name].v)));
        } else if (kind === 'frame' && got[name] && got[name][0] && v3(ft[name].v[0]).lengthSq() > 1e-18) {
          errs[name.endsWith('Hand') ? 'hands' : 'body'].push(angle(got[name][0], v3(ft[name].v[0])));
        }
      }
    }
    this.resetPose();
    const summ = (v) => (v.length ? { n: v.length, mean_deg: v.reduce((a, b) => a + b, 0) / v.length, max_deg: Math.max(...v) } : null);
    return Object.fromEntries(Object.entries(errs).map(([k, v]) => [k, summ(v)]));
  }

  dispose() { this.renderer.dispose(); }
}

// Parse one VRM file (ArrayBuffer) into a fresh avatar instance. Call once per panel.
export async function parseVRM(buffer) {
  const loader = new GLTFLoader();
  loader.register((p) => new VRMLoaderPlugin(p));
  const gltf = await loader.parseAsync(buffer, '');
  const vrm = gltf.userData.vrm;
  VRMUtils.removeUnnecessaryVertices(gltf.scene);
  VRMUtils.rotateVRM0(vrm);
  vrm.scene.traverse((o) => { o.frustumCulled = false; });
  return vrm;
}
