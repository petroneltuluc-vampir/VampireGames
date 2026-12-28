import * as THREE from './three.module.min.js';
const APP_VERSION = '2';
const $ = id => document.getElementById(id);
$('ver').textContent = 'v' + APP_VERSION;
const store = { get(k, d) { try { const v = localStorage.getItem('vampire-' + k); return v == null ? d : JSON.parse(v); } catch { return d; } }, set(k, v) { try { localStorage.setItem('vampire-' + k, JSON.stringify(v)); } catch {} } };
const isTouch = (('ontouchstart' in window) || navigator.maxTouchPoints > 0) && !matchMedia('(hover: hover) and (pointer: fine)').matches;
const clamp = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, t) => a + (b - a) * t, wrapA = a => Math.atan2(Math.sin(a), Math.cos(a)), TAU = Math.PI * 2;
function mulberry(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const R = mulberry(66613), rnd = (a, b) => a + (b - a) * R(), pick = a => a[Math.floor(R() * a.length)];

/* ================= picture ================= */
const LEVELS = [ // 0 = everything, 4 = the bare minimum; "Automatic" moves between them by the measured speed
  { scale: 1, px: 2.4e6, shadow: 1, far: 210, wet: 1, npc: 1 }, { scale: .9, px: 1.6e6, shadow: 2, far: 190, wet: 1, npc: 1 },
  { scale: .8, px: 1.05e6, shadow: 0, far: 165, wet: 1, npc: 1 }, { scale: .65, px: 6.2e5, shadow: 0, far: 135, wet: 0, npc: .85 }, { scale: .5, px: 2.6e5, shadow: 0, far: 110, wet: 0, npc: .7 }];
const gfx = store.get('gfx', 'auto');
const NO_GPU = (() => { try { const g = document.createElement('canvas').getContext('webgl'), x = g.getExtension('WEBGL_debug_renderer_info'), n = String(g.getParameter(x ? x.UNMASKED_RENDERER_WEBGL : g.RENDERER)); g.getExtension('WEBGL_lose_context')?.loseContext(); return /swiftshader|llvmpipe|softpipe|software|basic render/i.test(n); } catch { return false; } })();
let level = clamp((gfx === 'high' ? 0 : gfx === 'low' ? Math.max(2, store.get('gfxLevel', 3)) : store.get('gfxLevel', NO_GPU ? 4 : isTouch ? 1 : 0)) | 0, 0, 4);
let renderer;
try { renderer = new THREE.WebGLRenderer({ canvas: $('c'), antialias: level < 2, powerPreference: 'high-performance' }); } catch (e) { $('menu').classList.add('hide'); $('err').classList.remove('hide'); throw e; }
function setResolution() { const L = LEVELS[level], w = innerWidth, h = innerHeight; renderer.setPixelRatio(Math.min(Math.min(devicePixelRatio || 1, isTouch ? 1.6 : 2) * L.scale, Math.sqrt(L.px / Math.max(1, w * h)))); renderer.setSize(w, h, false); }
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.2;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.autoClear = false;
const FOG = new THREE.Color('#2a1a2e'), scene = new THREE.Scene(), skyScene = new THREE.Scene();
scene.fog = new THREE.FogExp2(FOG, .0118);
const camera = new THREE.PerspectiveCamera(66, innerWidth / innerHeight, .25, 420);
const MOON_DIR = new THREE.Vector3(-.52, .5, -.69).normalize();
scene.add(new THREE.HemisphereLight('#8f95d6', '#5a3a4c', 1.75));
const moon = new THREE.DirectionalLight('#ffb0a0', 1.75); moon.shadow.mapSize.set(2048, 2048);
{ const c = moon.shadow.camera; c.left = c.bottom = -46; c.right = c.top = 46; c.near = 1; c.far = 190; moon.shadow.bias = -.0008; moon.shadow.normalBias = .12; }
scene.add(moon, moon.target);
const U = { t: { value: 0 }, fire: { value: 1 }, wet: { value: 1 }, lm: { value: null }, half: { value: 1 } };

/* ================= textures: one big sheet for the whole city =================
   Everything that stands still uses this one picture, so a city block costs one draw call. */
const CELL = 256, GRID = 8, atlas = document.createElement('canvas'); atlas.width = atlas.height = CELL * GRID;
const G2 = atlas.getContext('2d', { willReadFrequently: false }), CELLS = {}; let cellN = 0;
function cell(name, draw) {
  const i = cellN++, x = i % GRID, y = Math.floor(i / GRID), g = G2; CELLS[name] = i;
  g.save(); g.beginPath(); g.rect(x * CELL, y * CELL, CELL, CELL); g.clip(); g.translate(x * CELL, y * CELL); draw(g, CELL); g.restore();
}
const rgb = (c, k = 1) => { const n = parseInt(c.slice(1), 16); return `rgb(${[n >> 16, n >> 8 & 255, n & 255].map(v => clamp(v * k, 0, 255) | 0).join()})`; };
function speck(g, n, cols, a, r0 = 1, r1 = 3) { for (let i = 0; i < n; i++) { g.globalAlpha = a * rnd(.3, 1); g.fillStyle = pick(cols); const r = rnd(r0, r1); g.fillRect(rnd(0, 256), rnd(0, 256), r, r * rnd(.5, 1.6)); } g.globalAlpha = 1; }
function stains(g, n, col, a) { for (let i = 0; i < n; i++) { const x = rnd(0, 256), y = rnd(-40, 200), h = rnd(50, 190), w = rnd(5, 26), q = g.createLinearGradient(0, y, 0, y + h); q.addColorStop(0, col); q.addColorStop(1, 'rgba(0,0,0,0)'); g.globalAlpha = a * rnd(.4, 1); g.fillStyle = q; g.fillRect(x, y, w, h); } g.globalAlpha = 1; }
function crack(g, x, y, len, col, w = 1.4) { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); g.moveTo(x, y); let a = rnd(0, TAU); for (let i = 0; i < len; i++) { a += rnd(-.7, .7); x += Math.cos(a) * 9; y += Math.sin(a) * 9; g.lineTo(x, y); if (R() < .12 && len > 5) { g.stroke(); crack(g, x, y, len * .4 | 0, col, w * .7); g.strokeStyle = col; g.lineWidth = w; g.beginPath(); g.moveTo(x, y); } } g.stroke(); }
function wallBase(g, st) {
  g.fillStyle = st.c; g.fillRect(0, 0, 256, 256);
  if (st.brick) for (let r = 0; r < 24; r++) for (let k = -1; k < 9; k++) { g.fillStyle = rgb(st.c, rnd(.72, 1.22)); g.fillRect(k * 32 + (r & 1) * 16 + 1, r * 10.67 + 1, 30, 8.8); }
  else { speck(g, 900, [rgb(st.c, 1.2), rgb(st.c, .8)], .5, 2, 9); if (st.panel) { g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(0, 0, 256, 3); g.fillRect(0, 0, 3, 256); } if (st.stone) for (let r = 0; r < 8; r++) { g.fillStyle = 'rgba(0,0,0,.24)'; g.fillRect(0, r * 32, 256, 2); for (let k = 0; k < 4; k++) g.fillRect(k * 64 + (r & 1) * 32, r * 32, 2, 32); } }
  stains(g, 7, 'rgba(8,8,14,.9)', .55); if (R() < .7) crack(g, rnd(0, 60), rnd(0, 256), 9, 'rgba(0,0,0,.55)');
  g.fillStyle = 'rgba(0,0,0,.2)'; g.fillRect(0, 238, 256, 18); g.fillStyle = 'rgba(255,255,255,.07)'; g.fillRect(0, 234, 256, 4);
}
function windowCell(g, st, kind) {
  wallBase(g, st);
  const x = 64, y = 44, w = 128, h = 158;
  g.fillStyle = rgb(st.trim, .5); g.fillRect(x - 15, y - 15, w + 30, h + 30); g.fillStyle = st.trim; g.fillRect(x - 13, y - 13, w + 26, h + 24); g.fillStyle = rgb(st.trim, 1.25); g.fillRect(x - 20, y + h + 8, w + 40, 9); g.fillStyle = 'rgba(0,0,0,.45)'; g.fillRect(x - 20, y + h + 17, w + 40, 5);
  if (st.arch) { g.fillStyle = rgb(st.trim, 1.15); g.beginPath(); g.moveTo(x - 20, y - 12); g.lineTo(x + w / 2, y - 34); g.lineTo(x + w + 20, y - 12); g.fill(); }
  g.fillStyle = '#07080d'; g.fillRect(x, y, w, h);
  if (kind === 'lit') { const q = g.createLinearGradient(0, y, 0, y + h); q.addColorStop(0, '#ffe9b8'); q.addColorStop(1, '#ff9d45'); g.fillStyle = q; g.fillRect(x + 4, y + 4, w - 8, h - 8); g.fillStyle = 'rgba(120,40,20,.75)'; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 44, y + 70, x + 16, y + h); g.lineTo(x, y + h); g.fill(); g.beginPath(); g.moveTo(x + w, y); g.quadraticCurveTo(x + w - 44, y + 70, x + w - 16, y + h); g.lineTo(x + w, y + h); g.fill(); g.fillStyle = 'rgba(40,10,10,.8)'; g.beginPath(); g.arc(x + 72, y + 104, 13, 0, TAU); g.fill(); g.fillRect(x + 52, y + 116, 40, 44); }
  else if (kind === 'board') { for (let i = 0; i < 5; i++) { g.save(); g.translate(x + w / 2, y + 20 + i * 31); g.rotate(rnd(-.09, .09)); g.fillStyle = rgb('#6d5238', rnd(.6, 1.15)); g.fillRect(-w / 2 - 8, -12, w + 16, 24); g.fillStyle = 'rgba(0,0,0,.3)'; for (let k = 0; k < 4; k++) g.fillRect(-w / 2, -9 + k * 6, w, 1); g.fillStyle = '#bbb'; g.fillRect(-w / 2, -3, 4, 4); g.fillRect(w / 2 - 4, -3, 4, 4); g.restore(); } }
  else {
    const q = g.createLinearGradient(x, y, x + w, y + h); q.addColorStop(0, '#2b3350'); q.addColorStop(.45, '#0e1220'); q.addColorStop(.55, '#39304a'); q.addColorStop(1, '#0a0c14'); g.fillStyle = q; g.fillRect(x + 3, y + 3, w - 6, h - 6);
    if (kind === 'broken') { g.fillStyle = '#040408'; g.beginPath(); const n = 13; for (let i = 0; i < n; i++) { const a = i / n * TAU, r = i & 1 ? 34 : rnd(50, 78); g.lineTo(x + 66 + Math.cos(a) * r * .8, y + 80 + Math.sin(a) * r); } g.fill(); g.strokeStyle = 'rgba(190,210,240,.5)'; g.lineWidth = 1.5; g.stroke(); }
    else { g.fillStyle = 'rgba(180,190,230,.1)'; g.beginPath(); g.moveTo(x + 20, y + h); g.lineTo(x + 76, y); g.lineTo(x + 104, y); g.lineTo(x + 48, y + h); g.fill(); }
  }
  if (kind !== 'board') { g.fillStyle = rgb(st.trim, .75); g.fillRect(x + w / 2 - 3, y, 6, h); g.fillRect(x, y + h * .42, w, 6); g.strokeStyle = rgb(st.trim, .6); g.lineWidth = 5; g.strokeRect(x + 1, y + 1, w - 2, h - 2); }
}
const STYLES = [{ c: '#7d4437', trim: '#b3a690', brick: 1, arch: 1 }, { c: '#93897c', trim: '#c2b8a6', stone: 1, arch: 1 }, { c: '#5f6b78', trim: '#8d99a6', panel: 1 }, { c: '#5a4238', trim: '#7f8c78', brick: 1 }];
STYLES.forEach((st, i) => { for (const k of ['dark', 'broken', 'lit', 'board']) cell('w' + i + k, g => windowCell(g, st, k)); cell('w' + i + 'wall', g => wallBase(g, st)); });
function graffiti(g, y) { const cols = ['#e94f7a', '#4fd3d0', '#f3c545', '#8f7bff', '#f2f2f2']; g.save(); g.translate(128, y); g.rotate(rnd(-.12, .12)); g.font = '900 ' + (rnd(44, 60) | 0) + 'px Impact,"Arial Black",sans-serif'; g.textAlign = 'center'; const t = pick(['RUN', 'BITE', 'NO WAY OUT', 'HELP', 'THEY RUN', 'HUNGRY']); g.lineWidth = 8; g.strokeStyle = '#0b0b10'; g.strokeText(t, 0, 0, 220); g.fillStyle = pick(cols); g.fillText(t, 0, 0, 220); g.restore(); }
for (const [id, sign, bc] of [['shop', 'B A K E R Y', '#3d2a26'], ['shopB', 'B O O K S', '#1f3a34'], ['shopC', 'P H A R M A C Y', '#26324a'], ['shopD', 'F L O W E R S', '#4a2338']]) cell(id, g => { wallBase(g, STYLES[2]); g.fillStyle = '#20252e'; g.fillRect(10, 40, 236, 200); const q = g.createLinearGradient(0, 60, 256, 220); q.addColorStop(0, '#26304a'); q.addColorStop(.5, '#090b12'); q.addColorStop(1, '#2d2438'); g.fillStyle = q; g.fillRect(20, 58, 216, 150); g.fillStyle = '#030306'; g.beginPath(); for (let i = 0; i < 17; i++) { const a = i / 17 * TAU, r = i & 1 ? 38 : rnd(56, 90); g.lineTo(110 + Math.cos(a) * r, 135 + Math.sin(a) * r * .8); } g.fill(); g.strokeStyle = 'rgba(190,215,250,.55)'; g.lineWidth = 2; g.stroke(); g.fillStyle = bc; g.fillRect(0, 22, 256, 32); g.fillStyle = '#c9b9a0'; g.font = '700 25px Georgia,serif'; g.textAlign = 'center'; g.fillText(sign, 128, 47, 236); });
for (const id of ['shutter', 'shutterB', 'shutterC']) cell(id, g => { wallBase(g, STYLES[3]); for (let y = 34; y < 240; y += 11) { g.fillStyle = rgb('#737c84', rnd(.75, .95)); g.fillRect(14, y, 228, 7); g.fillStyle = '#23272d'; g.fillRect(14, y + 7, 228, 4); } stains(g, 9, 'rgba(110,55,20,.9)', .7); graffiti(g, 150); });
cell('door', g => { wallBase(g, STYLES[1]); g.fillStyle = '#17141a'; g.fillRect(62, 50, 132, 206); g.fillStyle = '#4a2c26'; g.fillRect(72, 62, 112, 194); g.fillStyle = '#331d1a'; for (const y of [76, 160]) for (const x of [82, 134]) g.fillRect(x, y, 40, 70); g.fillStyle = '#d2a84c'; g.beginPath(); g.arc(174, 168, 5, 0, TAU); g.fill(); });
cell('shoplit', g => { wallBase(g, STYLES[3]); g.fillStyle = '#15181f'; g.fillRect(10, 36, 236, 206); const q = g.createLinearGradient(0, 60, 0, 220); q.addColorStop(0, '#ffe2a0'); q.addColorStop(1, '#ff9440'); g.fillStyle = q; g.fillRect(22, 62, 100, 148); g.fillRect(134, 62, 100, 148); g.fillStyle = 'rgba(50,20,10,.85)'; for (let i = 0; i < 9; i++) g.fillRect(24 + i * 24, 210 - rnd(20, 80), 17, 90); g.fillRect(22, 120, 212, 5); });
cell('glass', g => { g.fillStyle = '#161c28'; g.fillRect(0, 0, 256, 256); for (const x of [6, 132]) { const q = g.createLinearGradient(x, 0, x + 118, 250); q.addColorStop(0, '#46587e'); q.addColorStop(.5, '#1a2236'); q.addColorStop(1, '#5c4560'); g.fillStyle = q; g.fillRect(x, 8, 118, 214); } g.fillStyle = '#2a3342'; g.fillRect(0, 226, 256, 30); });
cell('glasslit', g => { g.fillStyle = '#161c28'; g.fillRect(0, 0, 256, 256); g.fillStyle = '#ffd590'; g.fillRect(6, 8, 118, 214); g.fillStyle = '#26304a'; g.fillRect(132, 8, 118, 214); g.fillStyle = 'rgba(60,20,20,.7)'; g.fillRect(6, 150, 118, 72); g.fillStyle = '#2a3342'; g.fillRect(0, 226, 256, 30); });
cell('glassbroken', g => { g.fillStyle = '#161c28'; g.fillRect(0, 0, 256, 256); g.fillStyle = '#050509'; g.fillRect(6, 8, 118, 214); g.fillStyle = '#2b3856'; g.fillRect(132, 8, 118, 214); g.fillStyle = '#3d4e74'; g.beginPath(); g.moveTo(6, 8); g.lineTo(80, 8); g.lineTo(6, 90); g.fill(); g.beginPath(); g.moveTo(124, 222); g.lineTo(60, 222); g.lineTo(124, 120); g.fill(); g.fillStyle = '#2a3342'; g.fillRect(0, 226, 256, 30); });
cell('asphalt', g => { g.fillStyle = '#4a4a52'; g.fillRect(0, 0, 256, 256); speck(g, 2600, ['#5f5f68', '#34343b', '#6d6a70', '#2b2b31'], .6, 1, 3); for (let i = 0; i < 3; i++) crack(g, rnd(40, 216), rnd(40, 216), 8, 'rgba(12,12,16,.8)', 2); });
cell('asphalt2', g => { g.fillStyle = '#45454d'; g.fillRect(0, 0, 256, 256); speck(g, 2600, ['#5a5a63', '#303037', '#66636a'], .6, 1, 3); g.fillStyle = 'rgba(18,18,24,.55)'; g.beginPath(); g.ellipse(120, 130, 76, 50, .5, 0, TAU); g.fill(); g.strokeStyle = 'rgba(8,8,10,.9)'; g.lineWidth = 3; g.stroke(); crack(g, 120, 130, 13, 'rgba(8,8,12,.9)', 2.5); });
cell('walk', g => { g.fillStyle = '#77736f'; g.fillRect(0, 0, 256, 256); speck(g, 1500, ['#8b8782', '#5d5a57', '#949089'], .5, 1, 4); g.fillStyle = 'rgba(20,18,20,.6)'; for (const k of [0, 127]) { g.fillRect(k, 0, 3, 256); g.fillRect(0, k, 256, 3); } crack(g, 40, 200, 10, 'rgba(15,14,16,.7)'); stains(g, 3, 'rgba(20,14,16,.8)', .4); });
cell('grass', g => { g.fillStyle = '#4b4a30'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 2600; i++) { g.strokeStyle = pick(['#6b6a3c', '#3b3f26', '#7d7444', '#2e3220', '#565a33']); g.lineWidth = 1.3; const x = rnd(0, 256), y = rnd(0, 256); g.beginPath(); g.moveTo(x, y); g.lineTo(x + rnd(-5, 5), y - rnd(3, 10)); g.stroke(); } });
cell('cobble', g => { g.fillStyle = '#2c2a2e'; g.fillRect(0, 0, 256, 256); for (let y = 0; y < 8; y++) for (let x = -1; x < 8; x++) { g.fillStyle = rgb('#6c6668', rnd(.7, 1.15)); g.beginPath(); g.roundRect(x * 32 + (y & 1) * 16 + 2, y * 32 + 2, 28, 28, 8); g.fill(); } speck(g, 500, ['#000', '#888'], .25); });
cell('roof', g => { g.fillStyle = '#3a3840'; g.fillRect(0, 0, 256, 256); speck(g, 2200, ['#4b4852', '#2a282e', '#57535c'], .6, 1, 4); g.fillStyle = 'rgba(15,14,18,.5)'; for (const y of [60, 150]) g.fillRect(0, y, 256, 4); });
cell('white', g => { g.fillStyle = '#fff'; g.fillRect(0, 0, 256, 256); });
cell('rust', g => { g.fillStyle = '#b9b4b0'; g.fillRect(0, 0, 256, 256); speck(g, 420, ['#a8917f', '#d9d6d2', '#8f7564', '#a8a4a0'], .4, 1, 5); stains(g, 12, 'rgba(110,56,24,.95)', .8); });
cell('wood', g => { for (let i = 0; i < 6; i++) { g.fillStyle = rgb('#7a5d43', rnd(.7, 1.1)); g.fillRect(0, i * 43, 256, 41); g.fillStyle = '#1c130d'; g.fillRect(0, i * 43 + 41, 256, 2); g.strokeStyle = 'rgba(30,18,10,.4)'; for (let k = 0; k < 5; k++) { g.beginPath(); g.moveTo(0, i * 43 + 6 + k * 8); g.bezierCurveTo(80, i * 43 + rnd(0, 40), 170, i * 43 + rnd(0, 40), 256, i * 43 + 6 + k * 8); g.stroke(); } } });
cell('stone', g => { g.fillStyle = '#6f6a72'; g.fillRect(0, 0, 256, 256); for (let r = 0; r < 6; r++) for (let k = -1; k < 4; k++) { g.fillStyle = rgb('#77717a', rnd(.72, 1.15)); g.fillRect(k * 85 + (r & 1) * 42 + 2, r * 43 + 2, 81, 39); } speck(g, 900, ['#8d8790', '#4a464e'], .4, 1, 5); stains(g, 6, 'rgba(10,10,16,.9)', .5); });
cell('stained', g => { g.fillStyle = '#5b5660'; g.fillRect(0, 0, 256, 256); g.save(); g.beginPath(); g.moveTo(56, 250); g.lineTo(56, 110); g.quadraticCurveTo(60, 40, 128, 8); g.quadraticCurveTo(196, 40, 200, 110); g.lineTo(200, 250); g.clip(); g.fillStyle = '#120c14'; g.fillRect(0, 0, 256, 256); const cols = ['#ff5140', '#ffb52e', '#4aa3ff', '#b45cff', '#ff7a3c', '#ffe07a']; for (let y = 0; y < 256; y += 27) for (let x = 40; x < 216; x += 27) { g.fillStyle = pick(cols); g.beginPath(); g.moveTo(x + 13, y + 1); g.lineTo(x + 26, y + 13); g.lineTo(x + 13, y + 26); g.lineTo(x + 1, y + 13); g.fill(); g.fillStyle = pick(cols); g.fillRect(x - 5, y - 5, 9, 9); } g.restore(); g.strokeStyle = '#2b2830'; g.lineWidth = 7; g.beginPath(); g.moveTo(128, 8); g.lineTo(128, 250); g.moveTo(56, 150); g.lineTo(200, 150); g.stroke(); });
function neon(name, text, col, vertical) { cell(name, g => { g.fillStyle = '#0c0a10'; g.fillRect(0, 0, 256, 256); g.strokeStyle = col; g.fillStyle = col; g.textAlign = 'center'; g.textBaseline = 'middle'; g.shadowColor = col; g.shadowBlur = 16; g.lineWidth = 7; g.strokeRect(14, 14, 228, 228); if (vertical) { g.font = '800 46px Arial,sans-serif'; [...text].forEach((c, i) => g.fillText(c, 128, 128 + (i - (text.length - 1) / 2) * 43)); } else { const w = text.split(' '); g.font = `800 ${w.some(x => x.length > 5) ? 46 : 74}px Arial,sans-serif`; w.forEach((x, i) => g.fillText(x, 128, 130 + (i - (w.length - 1) / 2) * 74, 214)); } }); }
neon('nHotel', 'HOTEL', '#ff5a6e', 1); neon('nBar', 'BAR', '#4fe6d8'); neon('nBlood', 'BLOOD BANK', '#ff3b4c'); neon('nCinema', 'CINEMA', '#ffc23d', 1); neon('nOpen', 'OPEN 24H', '#b98cff');
cell('poster', g => { g.fillStyle = '#c9b48c'; g.fillRect(0, 0, 256, 256); g.fillStyle = '#7d1622'; g.fillRect(0, 0, 256, 74); g.fillStyle = '#f4e6c4'; g.font = '900 40px Impact,"Arial Black",sans-serif'; g.textAlign = 'center'; g.fillText('STAY INSIDE', 128, 52, 236); g.fillStyle = '#241a18'; g.font = '700 24px Arial'; g.fillText('They hear you run.', 128, 112, 230); g.beginPath(); g.arc(128, 176, 34, 0, TAU); g.fill(); g.fillRect(84, 206, 88, 50); g.fillStyle = '#c9b48c'; g.beginPath(); g.arc(116, 172, 6, 0, TAU); g.arc(140, 172, 6, 0, TAU); g.fill(); stains(g, 8, 'rgba(70,45,20,.9)', .5); });
cell('dirt', g => { g.fillStyle = '#54463d'; g.fillRect(0, 0, 256, 256); speck(g, 2200, ['#6d5b4f', '#3b312b', '#837165', '#2c2522'], .7, 2, 8); });
// see-through pieces
const clear = f => (g, n) => { g.clearRect(0, 0, n, n); f(g); };
const leaf = (g, x, y, r, a) => { g.save(); g.translate(x, y); g.rotate(a); g.beginPath(); g.moveTo(0, -r); g.quadraticCurveTo(r * .9, -r * .3, 0, r); g.quadraticCurveTo(-r * .9, -r * .3, 0, -r); g.fill(); g.restore(); };
cell('ivy', clear(g => { for (let i = 0; i < 620; i++) { const y = 256 * Math.pow(R(), .8), s = 1 - y / 300, x = 128 + rnd(-1, 1) * 122 * s; g.fillStyle = pick(['#2f4a2b', '#3f5f33', '#22381f', '#56703a', '#6b4a2c']); leaf(g, x, y, rnd(7, 13), rnd(0, TAU)); } }));
cell('weeds', clear(g => { for (let i = 0; i < 130; i++) { const x = rnd(30, 226), h = rnd(50, 235); g.strokeStyle = pick(['#5e6b3a', '#7d7a48', '#434f2b', '#8b7d50']); g.lineWidth = rnd(3, 5.5); g.beginPath(); g.moveTo(x, 256); g.quadraticCurveTo(x + rnd(-10, 10), 256 - h * .6, x + rnd(-50, 50), 256 - h); g.stroke(); } }));
cell('fence', clear(g => { g.strokeStyle = '#17141c'; g.lineWidth = 11; for (let x = 16; x < 256; x += 32) { g.beginPath(); g.moveTo(x, 256); g.lineTo(x, 40); g.stroke(); g.fillStyle = '#17141c'; g.beginPath(); g.moveTo(x - 11, 44); g.lineTo(x, 8); g.lineTo(x + 11, 44); g.fill(); } g.beginPath(); g.moveTo(0, 76); g.lineTo(256, 76); g.moveTo(0, 214); g.lineTo(256, 214); g.stroke(); }));
cell('mesh', clear(g => { g.strokeStyle = '#8b929a'; g.lineWidth = 5; for (let i = -8; i < 16; i++) { g.beginPath(); g.moveTo(i * 32, 0); g.lineTo(i * 32 + 256, 256); g.moveTo(i * 32 + 256, 0); g.lineTo(i * 32, 256); g.stroke(); } g.lineWidth = 12; g.strokeRect(0, 4, 256, 250); }));
cell('litter', clear(g => { for (let i = 0; i < 26; i++) { g.save(); g.translate(rnd(20, 236), rnd(20, 236)); g.rotate(rnd(0, TAU)); if (R() < .4) { g.fillStyle = pick(['#c8c2b4', '#a9a294', '#ded8c8']); g.fillRect(-13, -9, 26, 18); g.fillStyle = 'rgba(0,0,0,.35)'; for (let k = 0; k < 4; k++) g.fillRect(-10, -6 + k * 4, 20, 1.5); } else { g.fillStyle = pick(['#8a4a24', '#6b3a20', '#a8702c', '#54301c']); leaf(g, 0, 0, rnd(7, 12), 0); } g.restore(); } }));
cell('rail', clear(g => { g.fillStyle = '#1d1a22'; g.fillRect(0, 40, 256, 14); g.fillRect(0, 226, 256, 22); for (let x = 6; x < 256; x += 24) g.fillRect(x, 40, 7, 200); }));
cell('blood', clear(g => { g.fillStyle = '#4a0a10'; for (let i = 0; i < 26; i++) { const a = rnd(0, TAU), d = Math.pow(R(), 1.6) * 105; g.beginPath(); g.arc(128 + Math.cos(a) * d, 128 + Math.sin(a) * d, rnd(6, 38) * (1 - d / 150), 0, TAU); g.fill(); } }));
const atlasTex = new THREE.CanvasTexture(atlas); atlasTex.colorSpace = THREE.SRGBColorSpace; atlasTex.anisotropy = Math.min(8, renderer.capabilities.getMaxAnisotropy());

/* The light map: how much lamp, neon and fire light reaches every spot of the city, seen from above.
   Walls block it. Every material looks it up, so hundreds of lights cost next to nothing. */
const LM = 1024;
const GL_LM = `uniform sampler2D uLm; uniform float uHalf; uniform float uFire; uniform float uWet; uniform float uT; varying vec3 vWP; varying vec3 vWN;
vec4 lmAt(vec2 p){ vec4 a = texture2D(uLm, p/(2.*uHalf) + .5); return a*a; }
vec3 lampAt(vec2 p){ vec4 a = lmAt(p); return a.rgb*2.6 + vec3(1.,.42,.12)*a.a*2.8*uFire; }`;
function cityShader(sh, ground) {
  Object.assign(sh.uniforms, { uLm: U.lm, uHalf: U.half, uFire: U.fire, uWet: U.wet, uT: U.t });
  sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWP; varying vec3 vWN;' + (ground ? '\nattribute float aE; varying float vE;' : ''));
  sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\n' + GL_LM + (ground ? '\nvarying float vE;\nfloat h21(vec2 p){ p = fract(p*vec2(.1031,.1130)); p += dot(p, p.yx + 33.33); return fract((p.x+p.y)*p.x*37.); } float vn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y); }' : ''));
}
function cityMat(cut) {
  const m = new THREE.MeshLambertMaterial({ map: atlasTex, vertexColors: true, side: cut ? THREE.DoubleSide : THREE.FrontSide, alphaTest: cut ? .45 : 0 });
  m.onBeforeCompile = sh => {
    cityShader(sh, true);
    sh.vertexShader = sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvWP = position; vWN = normal; vE = aE;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>', `
      { vec3 L = lampAt(vWP.xz + vWN.xz*.9); float up = mix(.55, 1., clamp(1. - abs(vWP.y - 2.5)/9., 0., 1.))*exp(-max(vWP.y - 4., 0.)*.16);
        outgoingLight += diffuseColor.rgb*L*up;
        float lum = dot(diffuseColor.rgb, vec3(.35,.5,.15)); outgoingLight += diffuseColor.rgb*smoothstep(.16, .42, max(lum, max(diffuseColor.r, max(diffuseColor.g, diffuseColor.b))*.8))*vE*2.6;
        if (uWet > .5 && vWN.y > .9 && vWP.y < .6) { // wet ground: the lamps and the moon shine back from the puddles
          vec3 V = normalize(vWP - cameraPosition), Q = reflect(V, vec3(0.,1.,0.)); float n = vn(vWP.xz*.23), pud = smoothstep(.5, .68, n), rough = vn(vWP.xz*3.1) - .5;
          vec2 at = vWP.xz + Q.xz/max(Q.y, .12)*4.6 + rough*1.6*(1. - pud*.7); float fr = .06 + .8*pow(1. - max(-V.y, 0.), 4.);
          vec3 l2 = lampAt(at); outgoingLight = mix(outgoingLight, outgoingLight*.55, pud*.6) + (l2*l2*.55 + vec3(.05,.03,.055) + vec3(1.,.36,.26)*pow(max(dot(Q, vec3(${MOON_DIR.x.toFixed(3)},${MOON_DIR.y.toFixed(3)},${MOON_DIR.z.toFixed(3)})), 0.), 40.)*.5)*fr*(.22 + pud*1.3); } }
      #include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => 'city' + (cut ? 1 : 0);
  return m;
}
const matCity = cityMat(false), matCut = cityMat(true);

/* ================= building blocks of geometry ================= */
const v3 = (x, y, z) => new THREE.Vector3(x, y, z), WHITE = [1, 1, 1];
const hex = (c, k = 1) => { const q = new THREE.Color(c); return [q.r * k, q.g * k, q.b * k]; };
class Builder {
  constructor() { this.p = []; this.n = []; this.uv = []; this.c = []; this.e = []; this.i = []; this.m = null; }
  // corners: bottom left, bottom right, top right, top left. s: brightness of the bottom and top edge
  quad(a, b, c, d, cellName, o = {}) {
    if (this.m) { a = a.clone().applyMatrix4(this.m); b = b.clone().applyMatrix4(this.m); c = c.clone().applyMatrix4(this.m); d = d.clone().applyMatrix4(this.m); }
    const ux = b.x - a.x, uy = b.y - a.y, uz = b.z - a.z, wx = d.x - a.x, wy = d.y - a.y, wz = d.z - a.z;
    let nx = uy * wz - uz * wy, ny = uz * wx - ux * wz, nz = ux * wy - uy * wx; const l = Math.hypot(nx, ny, nz) || 1; nx /= l; ny /= l; nz /= l;
    const k = CELLS[cellName], cx = k % GRID, cy = Math.floor(k / GRID), q = 2.5 / 256, r = o.r || [0, 0, 1, 1], col = o.col || WHITE, s0 = o.s0 ?? 1, s1 = o.s1 ?? s0, base = this.p.length / 3;
    const U0 = u => (cx + q + u * (1 - 2 * q)) / GRID, V0 = v => 1 - (cy + 1 - q - v * (1 - 2 * q)) / GRID;
    for (const [v, u, w, s] of [[a, r[0], r[1], s0], [b, r[2], r[1], s0], [c, r[2], r[3], s1], [d, r[0], r[3], s1]]) { this.p.push(v.x, v.y, v.z); this.n.push(nx, ny, nz); this.uv.push(U0(u), V0(w)); this.c.push(col[0] * s, col[1] * s, col[2] * s); this.e.push(o.e || 0); }
    this.i.push(base, base + 1, base + 2, base, base + 2, base + 3);
  }
  flat(x0, z0, x1, z1, y, cellName, o) { this.quad(v3(x0, y, z1), v3(x1, y, z1), v3(x1, y, z0), v3(x0, y, z0), cellName, o); }
  box(cx, cy, cz, sx, sy, sz, cellName = 'white', o = {}, taper = 1) {
    const x = sx / 2, z = sz / 2, y0 = cy - sy / 2, y1 = cy + sy / 2, X = x * taper, Z = z * taper, P = (a, b, c) => v3(cx + a, b, cz + c);
    this.quad(P(-x, y0, z), P(x, y0, z), P(X, y1, Z), P(-X, y1, Z), cellName, o); this.quad(P(x, y0, -z), P(-x, y0, -z), P(-X, y1, -Z), P(X, y1, -Z), cellName, o);
    this.quad(P(x, y0, z), P(x, y0, -z), P(X, y1, -Z), P(X, y1, Z), cellName, o); this.quad(P(-x, y0, -z), P(-x, y0, z), P(-X, y1, Z), P(-X, y1, -Z), cellName, o);
    if (taper > .02) this.quad(P(-X, y1, Z), P(X, y1, Z), P(X, y1, -Z), P(-X, y1, -Z), cellName, { ...o, s0: (o.top ?? o.s1 ?? o.s0 ?? 1), s1: (o.top ?? o.s1 ?? o.s0 ?? 1) });
    if (o.under) this.quad(P(-x, y0, -z), P(x, y0, -z), P(x, y0, z), P(-x, y0, z), cellName, o);
    return this;
  }
  tube(a, b, r0, r1, seg = 5, cellName = 'white', o = {}) {
    const d = b.clone().sub(a).normalize(), s = Math.abs(d.y) > .9 ? v3(1, 0, 0) : v3(0, 1, 0), u = s.clone().cross(d).normalize(), w = d.clone().cross(u);
    const P = (c, r, k) => { const t = k / seg * TAU; return c.clone().addScaledVector(u, Math.cos(t) * r).addScaledVector(w, Math.sin(t) * r); };
    for (let k = 0; k < seg; k++) this.quad(P(a, r0, k), P(a, r0, k + 1), P(b, r1, k + 1), P(b, r1, k), cellName, { r: [k / seg, 0, (k + 1) / seg, 1], ...o });
    if (o.cap) for (let k = 0; k < seg; k += 2) this.quad(P(b, r1, k), P(b, r1, k + 1), P(b, r1, k + 2), b, cellName, o);
  }
  at(x, y, z, ry = 0, rx = 0, rz = 0) { this.m = new THREE.Matrix4().compose(v3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz, 'YXZ')), v3(1, 1, 1)); return this; }
  done() { this.m = null; return this; }
  build() {
    const g = new THREE.BufferGeometry(), n8 = new Int8Array(this.n.length), c8 = new Uint8Array(this.c.length), e8 = new Uint8Array(this.e.length);
    this.n.forEach((v, i) => n8[i] = Math.round(v * 127)); this.c.forEach((v, i) => c8[i] = clamp(Math.round(v * 255), 0, 255)); this.e.forEach((v, i) => e8[i] = clamp(Math.round(v * 255), 0, 255));
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(this.p), 3)); g.setAttribute('normal', new THREE.BufferAttribute(n8, 3, true)); g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(this.uv), 2));
    g.setAttribute('color', new THREE.BufferAttribute(c8, 3, true)); g.setAttribute('aE', new THREE.BufferAttribute(e8, 1, true));
    g.setIndex(this.p.length / 3 > 65535 ? new THREE.BufferAttribute(new Uint32Array(this.i), 1) : new THREE.BufferAttribute(new Uint16Array(this.i), 1)); g.computeBoundingSphere(); return g;
  }
}
