// ================================================================ the ship graveyard: wrecks made of plates, beams and pipes
// Metal: a builder for hard-edged shapes. Every corner also knows its place on the plate in metres, for the seams.
function Metal() { this.p = []; this.n = []; this.c = []; this.q = []; this.m = new THREE.Matrix4(); }
{ const a = V3(), b = V3(), c = V3(), d = V3(), e = V3(), f = V3(), n = V3(), k = new THREE.Color();
  Metal.prototype.quad = function (A, B, C, D, col, u0 = 0, v0 = 0) {
    a.set(...A).applyMatrix4(this.m); b.set(...B).applyMatrix4(this.m); c.set(...C).applyMatrix4(this.m); d.set(...D).applyMatrix4(this.m); n.crossVectors(e.subVectors(c, a), f.subVectors(d, b)).normalize(); k.set(col);
    const w = a.distanceTo(b), h = a.distanceTo(d); for (const [v, x, y] of [[a, 0, 0], [b, w, 0], [c, w, h], [a, 0, 0], [c, w, h], [d, 0, h]]) { this.p.push(v.x, v.y, v.z); this.n.push(n.x, n.y, n.z); this.c.push(k.r, k.g, k.b); this.q.push(u0 + x, v0 + y); }
  }; }
Metal.prototype.at = function (x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) { this.m.compose(V3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz, 'YXZ')), V3(1, 1, 1)); return this; };
Metal.prototype.box = function (w, h, d, col, x = 0, y = 0, z = 0, k = 1) { // k: how much narrower at the top
  const X = w / 2, Y = h / 2, Z = d / 2, r = x * 1.7 + z * 2.3, p = (i, j, l) => [x + i * X * (j > 0 ? k : 1), y + j * Y, z + l * Z * (j > 0 ? k : 1)], f = (a, b, c, e) => this.quad(p(...a), p(...b), p(...c), p(...e), col, r, y);
  f([1, -1, 1], [1, -1, -1], [1, 1, -1], [1, 1, 1]); f([-1, -1, -1], [-1, -1, 1], [-1, 1, 1], [-1, 1, -1]); f([-1, 1, 1], [1, 1, 1], [1, 1, -1], [-1, 1, -1]); f([-1, -1, -1], [1, -1, -1], [1, -1, 1], [-1, -1, 1]); f([-1, -1, 1], [1, -1, 1], [1, 1, 1], [-1, 1, 1]); f([1, -1, -1], [-1, -1, -1], [-1, 1, -1], [1, 1, -1]); return this;
};
// a round body along z; rs: [z, radius] from back to front
Metal.prototype.turn = function (n, rs, col, x = 0, y = 0, z = 0, caps = true) {
  const P = (i, [t, r]) => { const a = i / n * Math.PI * 2; return [x + Math.cos(a) * r, y + Math.sin(a) * r, z + t]; };
  for (let j = 0; j < rs.length - 1; j++) for (let i = 0; i < n; i++) this.quad(P(i, rs[j]), P(i + 1, rs[j]), P(i + 1, rs[j + 1]), P(i, rs[j + 1]), Array.isArray(col) ? col[j % col.length] : col, i * rs[j][1] * 6.28 / n, rs[j][0]);
  if (caps) for (const [e, s] of [[rs[0], -1], [rs[rs.length - 1], 1]]) for (let i = 0; i < n; i += 2) { const c = [x, y, z + e[0]], A = P(i, e), B = P(i + 1, e), C = P(i + 2, e); s > 0 ? this.quad(c, A, B, C, Array.isArray(col) ? col[0] : col) : this.quad(c, C, B, A, Array.isArray(col) ? col[0] : col); }
  return this;
};
// a thick skin with holes: P(a, b, inside) gives the corners, keep(a, b) says which plates are still there. Returns the holes.
Metal.prototype.skin = function (nu, nv, P, keep, out, inn, loop = false) {
  const has = (a, b) => b >= 0 && b < nv && (loop ? keep((a + nu) % nu, b) : a >= 0 && a < nu && keep(a, b)), holes = [];
  for (let b = 0; b < nv; b++) for (let a = 0; a < nu; a++) {
    const A = P(a, b, 0), B = P(a + 1, b, 0), C = P(a + 1, b + 1, 0), D = P(a, b + 1, 0), A1 = P(a, b, 1), B1 = P(a + 1, b, 1), C1 = P(a + 1, b + 1, 1), D1 = P(a, b + 1, 1);
    if (!has(a, b)) { holes.push([(A1[0] + C1[0]) / 2, (A1[1] + C1[1]) / 2, (A1[2] + C1[2]) / 2]); continue; }
    const o = typeof out === 'function' ? out(a, b) : out, i = typeof inn === 'function' ? inn(a, b) : inn;
    this.quad(A, B, C, D, o, a * 3.1, A[2]); this.quad(B1, A1, D1, C1, i, a * 2.3, A[2]);
    if (!has(a - 1, b)) this.quad(A, D, D1, A1, i); if (!has(a + 1, b)) this.quad(B, B1, C1, C, i); if (!has(a, b - 1)) this.quad(A, A1, B1, B, i); if (!has(a, b + 1)) this.quad(D, C, C1, D1, i);
  }
  return holes;
};
Metal.prototype.geo = function (ink = false) {
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); let N = this.n;
  if (ink) { const M = new Map(); N = []; const key = i => Math.round(this.p[i] * 20) + ',' + Math.round(this.p[i + 1] * 20) + ',' + Math.round(this.p[i + 2] * 20); for (let i = 0; i < this.p.length; i += 3) { const k = key(i), v = M.get(k) || [0, 0, 0]; for (let j = 0; j < 3; j++) v[j] += this.n[i + j]; M.set(k, v); } for (let i = 0; i < this.p.length; i += 3) { const v = M.get(key(i)), l = Math.hypot(...v) || 1; N.push(v[0] / l, v[1] / l, v[2] / l); } }
  g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); if (!ink) { g.setAttribute('color', new THREE.Float32BufferAttribute(this.c, 3)); g.setAttribute('aQ', new THREE.Float32BufferAttribute(this.q, 2)); } g.computeBoundingSphere(); return g;
};
// painted metal: plates in three tones with dark seams, rust, and sand on everything that faces up
function metalMat(alive = false, floor = false) {
  const m = new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide });
  m.onBeforeCompile = sh => {
    sh.uniforms.uT = GT; sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 aQ; varying vec2 vQ; varying vec3 vMW; varying float vUp;').replace('#include <begin_vertex>', `#include <begin_vertex>
vQ = aQ; { vec4 q = vec4(position, 1.); vec3 u = normal;
#ifdef USE_INSTANCING
q = instanceMatrix*q; u = mat3(instanceMatrix)*u;
#endif
vMW = (modelMatrix*q).xyz; vUp = normalize(mat3(modelMatrix)*u).y; }`);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vQ; varying vec3 vMW; varying float vUp; uniform float uT;\n' + GLSL_NOISE + '\n' + GLSL_STEP).replace('#include <color_fragment>', `#include <color_fragment>
{ float far = length(vViewPosition), fade = 1. - smoothstep(60., 170., far); ${alive ? `
  float v = sn2(vQ*vec2(.35, .12)); diffuseColor.rgb *= .8 + .2*step2(.42, v) + .22*step2(.68, v); float ve = vein(vMW.xz*.07 + vMW.y*.05); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.12, .75, .85), step2(.93, ve)*.55*fade);` : `
  vec2 p = vQ, sz = vec2(8.4, 5.6), cl = floor(p/sz), f = fract(p/sz)*sz; float h = sh1(cl + 3.7), k = sh1(cl + 21.3); if (k > .62) { sz.x *= .5; h = fract(h + .37*step(sz.x, f.x)); f.x = mod(f.x, sz.x); } else if (k < .3) { sz.y *= .5; h = fract(h + .43*step(sz.y, f.y)); f.y = mod(f.y, sz.y); }
  vec2 e = min(f, sz - f); float px = fwidth(vQ.x) + fwidth(vQ.y); diffuseColor.rgb *= .92 + .08*step(.4, h) + .13*step(.8, h) - .12*step(h, .14);
  diffuseColor.rgb *= 1. - .34*(1. - smoothstep(.025, .025 + max(.02, px*.8), min(e.x, e.y)))*fade; vec2 rv = abs(fract(e/1.1) - .5)*1.1; float edge = step(min(e.x, e.y), .55)*step(.25, min(e.x, e.y));
  diffuseColor.rgb *= 1. - .3*edge*(1. - smoothstep(.07, .07 + max(.02, px), length(vec2(min(e.x, e.y) - .4, e.x < e.y ? rv.y : rv.x))))*(1. - smoothstep(18., 40., far));
  float ru = sn2(vec2(vQ.x*.5 + vMW.x*.1, vQ.y*.13)) *.6 + sn2(vMW.xz*.09 + vMW.y*.12)*.5; diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.27, .12, .06), step2(.72, ru)*.55); diffuseColor.rgb *= 1. - .3*step2(.86, ru);`}
  float sa = vUp*1.3 - .75 + sn2(vMW.xz*.16)*.5; diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.72, .56, .36), step2(${floor ? '.93' : '.52'}, sa)*.9); }`).replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance += diffuseColor.rgb*.13;');
  };
  m.customProgramCacheKey = () => 'metal' + alive + floor; return m;
}
const STEEL = '#93a4b0', DARK = '#55626e', INSIDE = '#46515c', WHITE_P = '#e9e4d6', ORANGE_P = '#e2742a', RED_P = '#b23a2c', TEAL_P = '#2f8f8c', YELLOW_P = '#e3b23c', BLACK_P = '#2a2e36';
const wrap = (L, n) => { const o = []; for (let i = 0; i < L.length - 1; i++) for (let k = 0; k < n; k++) o.push([lerp(L[i][0], L[i + 1][0], k / n), lerp(L[i][1], L[i + 1][1], k / n)]); o.push(L[L.length - 1]); return o; }; // a cross-section, cut finer
const mirror = L => L.concat(L.slice().reverse().map(([x, y]) => [-x, y]));
// a small wrecked fighter
function fighter(M, x, y, z, ry, rz, col) { M.at(x, y, z, .06, ry, rz).turn(8, [[-3.4, .9], [-2.6, 1.15], [1, 1], [3.4, .55], [5.4, .12]], [DARK, STEEL, WHITE_P, STEEL]); M.quad([.8, 0, 1.4], [.8, 0, -2.4], [5.2, -.1, -3.4], [5.2, -.1, -1.6], col); M.quad([.8, .2, -2.4], [.8, .2, 1.4], [5.2, .05, -1.6], [5.2, .05, -3.4], col); M.quad([-.8, 0, -2.4], [-.8, 0, 1.4], [-3.1, -.1, -.6], [-3.1, -.1, -3], col); M.quad([-.8, .2, 1.4], [-.8, .2, -2.4], [-3.1, .05, -3], [-3.1, .05, -.6], col); M.box(.25, 1.7, 1.8, col, 0, 1.5, -2.6, .7).box(.9, .6, 1.8, '#5fd0e8', 0, .95, 1.1, .6); M.at(); }

// each ship draws itself: A = the hull, D = small parts inside (left out far away), G = lamps. C(x, z, r, h) = something to crash into
const SHIPYARD = {
  carrier(A, D, G, C, s) { // a hangar as long as a street, a flat deck on top, a tower that has sunk to one side
    const O = wrap(mirror([[30, -7], [35, 6], [30, 23], [18, 30]]), 2), I = wrap(mirror([[12, -7], [12, 8.4], [9.6, 13], [4, 14]]), 2), nu = O.length - 1, nv = 26, L = s.h * 2, bow = b => b > 20 ? 1 - (b - 20) * .035 : 1;
    const holes = A.skin(nu, nv, (a, b, i) => { const z = -s.h + b / nv * L; return i ? [I[a][0], I[a][1], z] : [O[a][0] * bow(b), O[a][1], z]; }, (a, b) => b < 1 || b > nv - 2 || !(a > 2 && a < nu - 3 && vnoise(a * .42 + 3, b * .33 + 8) > .69), (a, b) => b === 3 || b === 4 ? ORANGE_P : a > 5 && a < nu - 6 ? DARK : STEEL, (a, b) => b % 5 === 0 ? '#6a7682' : INSIDE);
    A.box(88, 2, 132, '#6d7a86', 0, 31, -6).box(28, 1.8, 40, '#6d7a86', -10, 30.8, 78); for (const x of [-42, 42]) A.box(3.4, 3.4, 112, ORANGE_P, x, 29.2, -8); for (let k = 0; k < 9; k++) A.box(1.8, .3, 9, WHITE_P, 5, 32.2, -64 + k * 15);
    A.at(26, 31, -18, 0, 0, -.15).box(22, 13, 46, STEEL, 0, 6, 0, .86).box(16, 12, 31, WHITE_P, 0, 18, -2, .85).box(20, 5, 17, DARK, 0, 26.6, 2, .92).box(12, 10, 13, STEEL, 0, 33.5, -4, .7); A.box(1.1, 26, 1.1, DARK, 2, 48, -5).box(9, .7, .7, DARK, 5, 57, -5).box(7, .7, .7, DARK, -.6, 53, -5).box(11, .7, .7, DARK, 4, 49, -5).box(.7, 5, .7, DARK, 9, 58.6, -5); A.turn(14, [[-.8, .8], [0, 6], [.7, 6.4]], WHITE_P, -7, 40, 3); G.at(26, 31, -18, 0, 0, -.15).box(18.4, 1.5, .3, '#ffd68a', 0, 26.8, 10.4).box(.3, 1, 20, '#ffd68a', -7.6, 19, -2); A.at(); G.at();
    for (const x of [-1, 1]) { A.turn(20, [[-15, 10.5], [-9, 12], [6, 10.6]], [BLACK_P, DARK], x * 27, 11, -s.h - 3, false).turn(20, [[-6, 4], [-15, 10.5]], '#7a4630', x * 27, 11, -s.h - 3); G.turn(16, [[-.4, 5.4], [-.2, 5.4]], '#ff8a3a', x * 27, 11, -s.h - 10); C(x * 26, -s.h - 7, 9.6, 20); C(x * 26, -s.h - 14, 9, 20); }
    for (let b = 2; b < nv; b += 3) { const z = -s.h + b / nv * L; for (const x of [-1, 1]) { D.box(1.1, 13, 1.3, '#7b8894', x * 11.6, 5, z); if (b % 2) G.box(.25, .45, 5.5, b % 4 === 1 ? '#8fe8ff' : '#ffc46a', x * 11.75, 5.4, z + 4); } D.box(21, .9, 1.1, '#7b8894', 0, 13, z); }
    for (const x of [-7.6, 7.6]) for (let k = 0; k < 24; k++) G.box(.35, .12, 1.8, '#ffb347', x, .16, -s.h + 6 + k * 6.2);
    fighter(D, 8.6, 1.4, -46, 2.7, .12, RED_P); fighter(D, -8.8, 1.3, -14, .5, -.2, ORANGE_P); fighter(D, 8.8, 1.6, 22, 3.4, .5, RED_P); fighter(D, -8.4, 9.4, 40, .2, 1.2, ORANGE_P); C(9.6, -46, 2.2, 3); C(-9.8, -14, 2.2, 3); C(9.8, 22, 2.2, 3);
    D.at(-2, 9.6, 6, .5, .2, .1).box(1, 1, 15, YELLOW_P).at(); D.at(2.6, 4.5, 60, 0, .3, 1.05).box(12, 1.2, 1.4, '#7b8894').at(); C(4.8, 60.6, 1.3, 5); 
    return holes;
  },
  'ring cruiser'(A, D, G, C, s) { // a long round body, and three huge wheels that people once lived in
    const n = 20, nv = 24, L = s.h * 2, cy = 6.4, holes = A.skin(n, nv, (a, b, i) => { const q = -.55 + a / n * (Math.PI + 1.1), r = i ? 13.6 : 20 + (b % 6 === 0 || b % 6 === 1 ? 1.4 : 0); return [Math.cos(q) * r, cy + Math.sin(q) * r, -s.h + b / nv * L]; }, (a, b) => b < 1 || b > nv - 2 || !(a > 3 && a < n - 4 && vnoise(a * .5 + 31, b * .4 + 2) > .64), (a, b) => b % 6 < 2 ? TEAL_P : b > 18 ? WHITE_P : '#c9c8bd', (a, b) => b % 6 < 1 ? '#707d86' : '#4a5a62');
    const ring = (z, R, r, rx, rz, a0, a1, col, y = cy) => { A.at(0, y, z, rx, 0, rz); const N = 44, M = 8; A.skin(M, N, (a, b, i) => { const t = a0 + (a1 - a0) * b / N, q = -a / M * Math.PI * 2, k = R + Math.cos(q) * r * (i ? .86 : 1); return [Math.cos(t) * k, Math.sin(t) * k, Math.sin(q) * r * 1.35 * (i ? .86 : 1)]; }, (a, b) => vnoise(a * .8 + z, b * .45) < .8, (a, b) => b % 11 === 0 ? ORANGE_P : b % 11 < 6 ? col : '#a9b0ae', INSIDE, true);
      for (let k = 0; k < 6; k++) { const t = k / 6 * Math.PI * 2 + .3; if (t < a0 || t > a1) continue; A.at(0, y, z, rx, 0, rz); const m = A.m.clone(); A.m.multiply(new THREE.Matrix4().makeRotationZ(t)); A.box(R - 22, 2.2, 2.6, DARK, (R + 19) / 2, 0, 0); A.m.copy(m); G.m.copy(A.m); G.m.multiply(new THREE.Matrix4().makeRotationZ(t)); G.box(1.6, .7, 8, '#ffd68a', R - r + .05, 0, 0); } A.at(); G.at(); };
    ring(-36, 54, 6, .05, 0, -.4, 3.5, WHITE_P); ring(8, 62, 6.8, -.09, .06, -.3, 2.2, WHITE_P); ring(44, 48, 5.6, .16, -.05, .1, 3.6, WHITE_P);
    for (const [x, z, r] of [[-53.5, -36, 7.5], [53.5, -36, 7.5], [61.5, 8, 8], [47, 46, 7], [-47, 46, 7]]) C(x, z, r, 12);
    A.at(-62, 1.5, 24, .1, .5, 1.35); { const N = 14, M = 8; A.skin(M, N, (a, b, i) => { const t = b / N * 1.1, q = -a / M * Math.PI * 2, k = 30 + Math.cos(q) * 4.4 * (i ? .86 : 1); return [Math.cos(t) * k - 28, Math.sin(t) * k - 14, Math.sin(q) * 5.6 * (i ? .86 : 1)]; }, () => true, WHITE_P, INSIDE, true); } A.at();
    for (const x of [-1, 1]) A.at(x * 28, 17, -52, 0, 0, x * .3).box(15, 1, 22, '#3a6aa8').box(1.4, 1.6, 23, DARK).at();
    for (let b = 1; b < nv; b += 2) { const z = -s.h + b / nv * L; for (let k = 0; k < 9; k++) { const q = -.1 + k / 8 * (Math.PI + .2), r = 13.3; D.at(Math.cos(q) * r, cy + Math.sin(q) * r, z, 0, 0, q).box(.7, 5.3, .8, '#8d9a9c').at(); } if (b % 4 === 1) for (const x of [-1, 1]) G.box(.3, .5, 6, '#7dffd8', x * 12.6, 9.6, z); }
    for (const q of [.5, 1.2, 1.95, 2.6]) D.turn(6, [[-s.h + 4, .42], [s.h - 14, .42]], YELLOW_P, Math.cos(q) * 12.7, cy + Math.sin(q) * 12.7, 0);
    D.at(-3.5, 6, 18, .2, 0, .5).box(1, 17, 1, '#8d9a9c').at(); C(-7.6, 18, 1, 5); D.at(6.6, 3, -22, 0, .4, -.35).turn(10, [[-3, 1.6], [3, 1.6]], ORANGE_P).at(); C(7, -22, 2, 4); 
    return holes;
  },
  freighter(A, D, G, C, s) { // only its ribs are left; the containers have fallen out
    const B = 15, col = [RED_P, TEAL_P, YELLOW_P, WHITE_P, '#3f6fa0', ORANGE_P], r = mulberry(91), rr = (a, b) => a + (b - a) * r();
    for (let k = 0; k <= 11; k++) { const z = -s.h + k * 13.8, lost = k === 4 || k === 8; for (const x of [-1, 1]) { A.at(x * 16.4, 9, z, 0, 0, x * -.1).box(2.6, 38, 3, '#a3653c', 0, 5).at(); C(x * 15.4, z, 1.7, 30); if (!(k % 3)) A.at(x * 25, 6, z, 0, 0, x * .75).box(1.8, 34, 2, '#8a5534', 0, 5).at(); } if (!lost) A.box(37, 2.6, 3, '#a3653c', 0, 31.4, z); else A.at(-8, 22, z, 0, .1, .8).box(27, 2.2, 2.8, '#a3653c').at(); }
    for (const [x, y] of [[-17, 32], [17, 32], [0, 33]]) A.box(1.6, 1.6, s.h * 2 - 6, '#7d4a2e', x, y, 0); for (const x of [-17.8, 17.8]) A.box(1, 1.4, s.h * 2 - 10, '#7d4a2e', x, 16.5, 0), A.box(1, 1.4, s.h * 2 - 10, '#7d4a2e', x * 1.03, 24, 0);
    const crate = (x, y, z, ry, rz = 0, rx = 0, B2 = A) => { const c = col[Math.floor(r() * col.length)]; B2.at(x, y, z, rx, ry, rz).box(5, 5, 12.4, c); for (let k = -2; k <= 2; k++) B2.box(5.3, 5.3, .5, c, 0, 0, k * 2.9); B2.at(); };
    for (let k = 0; k < 10; k++) for (const x of [-1, 1]) { const z = -s.h + 8 + k * 14.4; if (r() < .25) continue; crate(x * rr(21.5, 23), 2.2, z, rr(-.12, .12)); C(x * 22, z - 3.4, 3.4, 5); C(x * 22, z + 3.4, 3.4, 5); if (r() < .6) crate(x * 22, 7.4, z + rr(-1, 1), rr(-.2, .2)); if (r() < .45) crate(x * 22.4, 12.6, z + rr(-1.4, 1.4), rr(-.3, .3)); if (r() < .6) crate(x * rr(29, 33), 1.6, z + rr(-4, 4), rr(-.8, .8), rr(-.3, .3)); }
    for (const [x, y, z, a] of [[-5, 20, -30, .2], [6, 18.6, 12, -.3], [-2, 21.2, 46, .5]]) { crate(x, y, z, a, .12); for (const q of [-4, 4]) A.box(.3, 30 - y, .3, BLACK_P, x + q * .2, (y + 32) / 2 + 1, z + q); }
    crate(9.4, 1.8, -8, .5, .2, .1); C(9.4, -8, 3.6, 5); crate(-9.6, 1.6, 33, -.4, -.25); C(-9.6, 33, 3.6, 5);
    // the bridge over the way in, the engines over the way out
    A.at(0, 24, -s.h - 2, .07, 0, .05).box(56, 15, 22, WHITE_P, 0, 8, 0, .84).box(40, 9, 16, '#c9b89a', 0, 20, 1, .8).box(38, 4, .8, BLACK_P, 0, 20, -7.4).box(1.4, 18, 1.4, DARK, 9, 32, 2).box(6, .8, .8, DARK, 11.4, 38, 2).box(5, .8, .8, DARK, 7.4, 34, 2).box(.8, 9, .8, DARK, 14, 41, 2).box(1, 12, 1, DARK, -10, 29, 3); G.at(0, 24, -s.h - 2, .07, 0, .05); for (let j = 0; j < 2; j++) for (let k = -7; k <= 7; k++) if ((k + j) % 3) G.box(1.9, 1.2, .3, '#ffd68a', k * 3, 6 + j * 4, -10.8 + j * .4); A.at(); G.at(); for (const x of [-1, 1]) { A.box(11, 34, 17, '#c9b89a', x * 22, 9, -s.h - 2); C(x * 20, -s.h - 5, 4.6, 20); C(x * 20, -s.h + 1, 4.6, 20); }
    for (const [x, y] of [[-28, 11], [28, 11], [-11, 38], [11, 38]]) { A.turn(18, [[-14, 8], [2, 9.4], [6, 7], [15, 11]], [DARK, STEEL, BLACK_P], x, y, s.h, false).turn(18, [[15, 11], [7, 5]], '#4a5a6a', x, y, s.h); G.turn(16, [[0, 5.2], [.2, 5.2]], '#6ac8ff', x, y, s.h + 7.4); } for (const x of [-27, 27]) { C(x, s.h + 5, 10, 22); C(x, s.h - 8, 9, 22); }
    return [];
  },
  leviathan(A, D, G, C, s) { // the enemy's ship: grown, not built. A shell of overlapping rings, tusks and glowing knots
    const n = 22, nv = 30, L = s.h * 2, f = b => { const t = b / nv; return .74 + .42 * Math.sin(Math.PI * Math.min(1, t * .8 + .16)); }, holes = A.skin(n, nv, (a, b, i) => { const q = -.6 + a / n * (Math.PI + 1.2), k = f(b), saw = 1 + .13 * (1 - (b % 3) / 3), up = a === n / 2 ? 1.14 : 1, r = i ? Math.max(13.2, 14.4 * k) : Math.max(16.5, 21.6 * k * saw); return [Math.cos(q) * r, 5.6 + Math.sin(q) * r * (i ? 1 : 1.25 * up), -s.h + b / nv * L]; }, (a, b) => b < 2 || b > nv - 3 || !(a > 3 && a < n - 4 && b % 3 === 1 && vnoise(a * .34 + 50, b * .3) > .5), (a, b) => b % 3 === 0 ? '#e6d3c0' : a > 7 && a < 14 ? '#5b3a86' : '#74509c', (a, b) => b % 3 === 0 ? '#b98a9a' : '#4a2c62');
    const horn = (x, y, z, dx, dy, dz, l, r, col = '#efe0cc') => { const N = 9, P = k => { const t = k / N; return [x + dx * l * t, y + dy * l * t - 7 * t * t * (dy > .3 ? 1 : -.4), z + dz * l * t + 0 * t]; }; for (let k = 0; k < N; k++) { const a = P(k), b = P(k + 1), r0 = r * (1 - k / N) + .1, r1 = r * (1 - (k + 1) / N) + .1; for (let i = 0; i < 8; i++) { const q = i / 8 * 6.2832, w = (i + 1) / 8 * 6.2832; A.quad([a[0] + Math.cos(q) * r0, a[1] + Math.sin(q) * r0, a[2]], [a[0] + Math.cos(w) * r0, a[1] + Math.sin(w) * r0, a[2]], [b[0] + Math.cos(w) * r1, b[1] + Math.sin(w) * r1, b[2]], [b[0] + Math.cos(q) * r1, b[1] + Math.sin(q) * r1, b[2]], col); } } };
    const back = (x, y, z, dx, dy, l, r) => { A.at(0, 0, 0, 0, Math.PI, 0); horn(-x, y, -z, -dx, dy, 1, l, r); A.at(); }; // tusks point against the way
    for (const x of [-1, 1]) { back(x * 14, 13, -s.h + 1, x * .3, .6, 44, 3.4); back(x * 17, 5, -s.h + 1, x * .75, .14, 34, 2.8); horn(x * 9, 23, s.h - 16, x * .4, .8, 1, 58, 3.6, '#74509c'); horn(x * 17, 9, s.h - 10, x * .6, .45, 1, 50, 3.2, '#74509c'); }
    for (let k = 0; k < 7; k++) { const z = -s.h + 20 + k * 13, q = 21.6 * f((z + s.h) / L * nv) * 1.4; A.at(0, 5 + q, z, -.45).box(1.8, 19 - k, 8, '#e6d3c0', 0, 6, 0, .25).at(); }
    for (let k = 0; k < 6; k++) for (const x of [-1, 1]) { const z = -s.h + 18 + k * 17; A.at(x * 24, 3, z, 0, x * .3, x * -.6).box(2.2, 30, 7, '#5b3a86', 0, -2, 0, .4).at(); }
    for (let k = 0; k < 13; k++) { const z = -s.h + 5 + k * 9.4; for (const x of [-1, 1]) { const y = 4.2 + 3.5 * Math.sin(k * 1.7 + x); G.turn(8, [[-1, .1], [-.7, .75], [0, 1.05], [.7, .75], [1, .1]], k % 3 ? '#ff5fc8' : '#5ff2ff', x * 12.7, y, z); D.at(x * 13.4, 6, z + 4, 0, 0, x * .12).box(1.5, 14, 1.6, '#d9b7ae', 0, 0, 0, .7).at(); } D.box(2.2, 1.5, 9.8, '#d9b7ae', 0, 5.6 + Math.max(13.2, 14.4 * f((z + s.h) / L * nv)) - .6, z + 4); if (k % 2) G.turn(8, [[-1.4, .1], [-.9, .9], [0, 1.3], [.9, .9], [1.4, .1]], '#5ff2ff', 0, 16.6 + (k % 4), z); }
    for (const [x, z] of [[-6.5, -24], [7, 14]]) { D.at(x, 5, z, .1, 0, x * .02).turn(8, [[-1, .2], [-.8, 1.2], [.8, 1.2], [1, .2]], '#d9b7ae').at(); D.at(x, 5, z, 0, 0, -x * .02).box(1.8, 22, 1.8, '#c79aa4', 0, 0, 0, .55).at(); C(x, z, 1.15, 12); }
    return holes;
  },
  battleship(A, D, G, C, s) { // armour and guns, broken in the middle. In through the main engine, out through the split bow
    const O = wrap(mirror([[30, -7], [37, 4], [31, 18], [14, 32]]), 2), I = wrap(mirror([[12, -7], [12.4, 7], [10, 12.6], [4, 14]]), 2), nu = O.length - 1, out = [];
    for (const [z0, z1, bow] of [[-s.h, -s.gap, 0], [s.gap, s.h, 1]]) { const nv = 13; out.push(...A.skin(nu, nv, (a, b, i) => { const t = b / nv, k = bow ? 1 - .36 * t ** 2.2 : 1 - .16 * (1 - t) ** 2, torn = (bow ? b === 0 : b === nv) ? (hash2(a, 5 + bow) - .5) * 9 : 0, z = lerp(z0, z1, t) + torn; return i ? [I[a][0], I[a][1], z] : [Math.sign(O[a][0]) * Math.max(Math.abs(O[a][0]) * k, Math.abs(I[a][0]) + 1), Math.max(O[a][1] * (bow ? 1 - .12 * t : 1), I[a][1] + 1), z]; }, (a, b) => b < 1 || b > nv - 2 || !(a > 2 && a < nu - 3 && vnoise(a * .5 + 70 + z0, b * .5) > .7), (a, b) => (bow && b > 9) ? WHITE_P : a === 5 || a === nu - 6 ? RED_P : a > 6 && a < nu - 7 ? '#4d5560' : '#6f7884', (a, b) => b % 4 === 0 ? '#7a6a62' : '#4b4a50')); }
    // the main engine: a huge ring around the way in
    A.skin(28, 5, (a, b, i) => { const q = a / 28 * Math.PI * 2, r = (i ? [15.8, 15.2, 14.8, 15, 15.6][Math.min(4, b)] : [27, 30, 28, 28, 24][Math.min(4, b)]) + (b === 5 ? .6 : 0); return [Math.cos(q) * r, 6 + Math.sin(q) * r, -s.h - 20 + b * 4.4]; }, () => true, (a, b) => b % 2 ? DARK : BLACK_P, (a, b) => b < 3 ? '#8a4a2a' : BLACK_P, true); for (let k = 0; k < 14; k++) { const q = k / 14 * Math.PI * 2; G.at(Math.cos(q) * 14.9, 6 + Math.sin(q) * 14.9, -s.h - 11, 0, 0, q).box(.4, 1.2, 12, '#ff9a4a').at(); }
    for (const x of [-1, 1]) { for (let z = -19; z < 0; z += 4) { C(x * 18.4, -s.h + z, 3.6, 18); C(x * 25, -s.h + z, 4, 18); } A.turn(18, [[-14, 8], [-7, 9.6], [6, 9]], [BLACK_P, DARK], x * 38, 8, -s.h - 2, false).turn(18, [[-6, 3], [-14, 8]], '#7a4630', x * 38, 8, -s.h - 2); C(x * 38, -s.h - 6, 9.4, 16); }
    const gun = (x, y, z, ry, up) => { A.at(x, y, z, 0, ry, 0).box(15, 2, 17, DARK, 0, .6, 0).box(13.4, 5.6, 14, '#7d8794', 0, 4, -.6, .78); const m = A.m.clone(); A.m.multiply(new THREE.Matrix4().makeRotationX(-up)); for (const q of [-4, 0, 4]) A.turn(8, [[4, 1.3], [12, 1.3], [12.2, .95], [31, .75], [31.2, 1.2], [34, 1.2]], ['#5a636e', '#5a636e', DARK], q, 4.2, 0); A.m.copy(m); A.at(); };
    gun(0, 31.6, -76, 0, .16); gun(0, 31.6, -48, .5, .3); gun(0, 30.6, 34, 2.6, -.02); gun(34, 15, -34, 1.4, .1); gun(-34, 14, 36, -1.2, .2);
    A.at(0, 31, -25, .05, 0, .11).box(20, 20, 19, '#6f7884', 0, 9, 0, .7).box(16, 8, 14, RED_P, 0, 23, 0, .85).box(9, 7, 9, '#6f7884', 0, 30, 0, .7).box(1.5, 24, 1.5, DARK, 0, 44, -1).box(9, 1, 1, DARK, 3.4, 51, -1).box(8, 1, 1, DARK, -2.6, 46, -1).box(10, 1, 1, DARK, 3, 41, -1).box(.9, 8, .9, DARK, 7, 54, -1); G.at(0, 31, -25, .05, 0, .11).box(12.6, 1.5, .3, '#ff6a4a', 0, 23.6, 6.8).box(6, 1, .3, '#ffd68a', 0, 30, 4.4); A.at(); G.at();
    for (let k = 0; k < 12; k++) { const z = -s.h + 6 + k * 15.4; if (Math.abs(z) < s.gap + 1) continue; for (const x of [-1, 1]) { D.at(x * 12, 5, z, 0, 0, x * .02).box(1, 13, 1.5, '#8a7a70').at(); G.box(.25, .5, 4.5, k % 2 ? '#ff5a3c' : '#ffc46a', x * 11.9, 6.4, z + 5); } D.box(20, 1, 1.2, '#8a7a70', 0, 13.1, z); }
    for (const [x, y, rz] of [[-9, 15, .5], [6, 17, -.35], [0, 19, .1]]) A.at(x, y, 0, .1, rz * .6, rz).box(1.1, 1.1, 24, '#8a7a70').at(); D.at(-7, 2, -2, .3, .7, .4).box(7, .7, 9, '#6f7884').at(); C(-8.6, -2, 3, 3); D.at(8.4, 1.5, 5, -.2, -.5, -.5).box(6, .7, 7, RED_P).at(); C(9.4, 5, 2.6, 3); D.at(-5, 5, 52, 0, 0, -.42).box(1.2, 19, 1.2, '#8a7a70').at(); C(-9, 52, 1.1, 4);
    return out;
  }
};
const WRECKS = [];
function buildShips() {
  const hull = metalMat(), flesh = metalMat(true), deck = metalMat(false, true), fleshFloor = metalMat(true, true), lamp = new THREE.MeshBasicMaterial({ vertexColors: true, toneMapped: false }), sunL = V3(), shaft = [];
  for (const s of SHIPS) {
    const A = new Metal(), D = new Metal(), G = new Metal(), g = new THREE.Group(), y = groundH(s.x, s.z), yaw = Math.atan2(s.tx, s.tz), mat = s.name === 'leviathan' ? flesh : hull, world = (x, z) => [s.x + x * s.tz + z * s.tx, s.z - x * s.tx + z * s.tz];
    const holes = SHIPYARD[s.name](A, D, G, (x, z, r, h) => { const [X, Z] = world(x, z); collAdd(X, Z, r, h); }, s);
    // the floor: metal plates under a little sand
    const F = new Metal(); for (const [t, a, b] of s.open ? [] : HULLS.filter(h => h[0] === s)) for (let z = a - 1; z < b + 1; z += 6) for (let k = -2; k < 2; k++) F.quad([k * 6.4, .07, z + 6], [(k + 1) * 6.4, .07, z + 6], [(k + 1) * 6.4, .07, z], [k * 6.4, .07, z], s.name === 'leviathan' ? '#6a4a7e' : (Math.round(z / 6) + k) % 5 ? '#6b747e' : '#808a94', k * 6.4, z);
    g.position.set(s.x, y, s.z); g.rotation.y = yaw; const add = (M, m, sh) => { if (!M.p.length) return null; const q = new THREE.Mesh(M.geo(), m); q.castShadow = sh; q.receiveShadow = true; g.add(q); return q; };
    add(A, mat, true); if (F.p.length) add(F, s.name === 'leviathan' ? fleshFloor : deck, false); add(G, lamp, false); const ink = new THREE.Mesh(A.geo(true), INK), fine = new THREE.Group(); g.add(ink, fine); if (D.p.length) { const q = new THREE.Mesh(D.geo(), mat); q.castShadow = q.receiveShadow = true; fine.add(q, new THREE.Mesh(D.geo(true), INK)); }
    scene.add(g); WRECKS.push({ s, g, ink, fine, y }); s.y = y;
    // sunlight falls through the holes in the hull
    sunL.set(SUN_DIR.x * s.tz - SUN_DIR.z * s.tx, SUN_DIR.y, SUN_DIR.x * s.tx + SUN_DIR.z * s.tz); let n = 0;
    for (const h of holes.filter((q, i) => i % 2 === 0)) { if (h[1] < 7 || h[0] * sunL.x < -1 || n > 12) continue; n++; const l = h[1] / sunL.y, w = 1.7, e = V3(-sunL.z, 0, sunL.x).normalize(); const p = (k, t) => { const x = h[0] - sunL.x * l * t + e.x * k * w, z = h[2] - sunL.z * l * t + e.z * k * w, [X, Z] = world(x, z); return [X, y + h[1] * (1 - t) + .1, Z]; }; shaft.push([p(-1, -.04), p(1, -.04), p(1, 1), p(-1, 1)]); }
  }
  if (shaft.length) { const P = [], U = []; for (const [a, b, c, d] of shaft) { P.push(...a, ...b, ...c, ...a, ...c, ...d); U.push(0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map: texRay, color: '#ffdf9c', transparent: true, opacity: .34, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide })); m.renderOrder = 5; m.frustumCulled = false; scene.add(m); }
}
function shipsDraw() { const c = camera.position; for (const w of WRECKS) { const d = Math.hypot(w.s.x - c.x, w.s.z - c.z) - w.s.h; w.g.visible = d < LOD.far * 1.25; w.fine.visible = d < LOD.near * 1.6 + 20; w.ink.visible = d < 230; } }
// Along the walls: a bike slides, slows down and is turned along the ship. Only the edge of the hull, head-on, is a crash. o: my own state S, or a computer player
function hullStep(o, dt) {
  let hit = 0, any = false;
  for (const H of HULLS) {
    const [s, a, b] = H, [u, w] = shipLocal(s, o.x, o.z), W = Math.abs(w), sg = Math.sign(w) || 1; if (u < a - .8 || u > b + .8 || W > s.hw + .9) continue; any = true;
    if (o.hz !== H) { const du = Math.min(u - a, b - u) + .8, dw = s.hw + .9 - W; o.hz = H; o.hIn = W < s.tw - .3 || (o.invuln > 0 && W < s.tw + 3); if (!o.hIn && dw > du + .6 && !(o.invuln > 0)) { o.hz = null; return -1; } }
    const lim = o.hIn ? s.tw - 1.15 : s.hw + .9, over = o.hIn ? W - lim : lim - W; if (over <= 0) continue;
    const nx = -s.tz * sg, nz = s.tx * sg, k = o.hIn ? -over : over; o.x += nx * k; o.z += nz * k;
    const al = Math.sin(o.yaw) * s.tx + Math.cos(o.yaw) * s.tz, to = Math.atan2(s.tx * (al < 0 ? -1 : 1), s.tz * (al < 0 ? -1 : 1)) + 0, into = Math.sqrt(Math.max(0, 1 - al * al)); o.yaw += clamp(wrapA(to - o.yaw), -3.4 * dt, 3.4 * dt); o.v *= Math.exp(-dt * (.5 + 2.2 * into)); hit = Math.max(hit, into + .05);
  }
  if (!any) o.hz = null; return hit;
}
function shipCam(c) { // the camera stays inside with the bike, or outside
  for (const [s, a, b] of HULLS) { const [u, w] = shipLocal(s, c.x, c.z), W = Math.abs(w); if (u < a - .5 || u > b + .5 || W > s.hw + .6) continue; const me = Math.abs(shipLocal(s, S.x, S.z)[1]), sg = Math.sign(w) || 1, lim = me < s.tw ? Math.min(W, s.tw - .8) : s.hw + .7, k = lim - W; c.x += -s.tz * sg * k; c.z += s.tx * sg * k; if (me < s.tw) c.y = Math.min(c.y, s.y + s.top - 1.4); }
}
// wreckage that lies about between the ships
function dustTypes() {
  const mat = metalMat(), T = {}, make = {
    plate(M) { M.at(0, 1.2, 0, .5, 0, .25); M.skin(4, 4, (a, b, i) => { const q = (a / 4 - .5) * 1.1, r = i ? 9.6 : 10; return [Math.sin(-q) * r, Math.cos(q) * r - 9, (b - 2) * 1.9]; }, (a, b) => !(a === 3 && b > 1) && !(a === 0 && b === 0), (a, b) => b === 1 ? ORANGE_P : STEEL, INSIDE); },
    beam(M) { M.at(0, 2.6, 0, 0, 0, .5).box(.35, 10, 1.6, '#9a6240', -.7).box(.35, 10, 1.6, '#9a6240', .7).box(1.4, 10, .35, '#8a5534'); },
    pod(M) { M.at(0, 1.4, 0, .16, 0, 0).turn(12, [[-4, 1.7], [-3.6, 2.1], [1, 2.1], [2, 1.6], [4, 2.4]], [DARK, WHITE_P, RED_P, BLACK_P]); },
    crate(M) { M.at(0, 1.6, 0, .1, 0, .12).box(3.8, 3.8, 8.6, TEAL_P); for (let k = -2; k <= 2; k++) M.box(4.05, 4.05, .4, TEAL_P, 0, 0, k * 2); },
    fighter(M) { fighter(M, 0, 1.1, 0, 0, .3, RED_P); },
    rib(M) { for (let k = 0; k < 7; k++) { const a = k / 7 * 1.9, q = a + .14; M.at(Math.cos(q) * 8 - 6, Math.sin(q) * 8 - .6, 0, 0, 0, q).box(1.1 - k * .08, 2.4, 1.3 - k * .1, '#8d9a9c'); } }
  };
  for (const k in make) { const M = new Metal(); make[k](M); M.at(); const g = M.geo(); T[k] = { rad: { plate: 2.6, beam: 1.1, pod: 2.4, crate: 2.6, fighter: 2.2, rib: 1.2 }[k], near: [[g, mat, 1, true], [M.geo(true), INK, 1, false]], far: [[g, mat, 1, false]] }; }
  return T;
}
