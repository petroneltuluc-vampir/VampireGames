// ---------------------------------------------------------------- the alien forest: slender ivory stems that carry balls, bowls, beads and spirals.
// Everything is made of a few round shapes in plain colours, so it is quick to draw.
// A seed with three wings: the things to collect here
//SEEDGEO
const paint = (mat, k = .16) => { mat.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance += diffuseColor.rgb*' + k.toFixed(2) + ';'); }; mat.customProgramCacheKey = () => 'paint' + k; return mat; }; // shines a little, so shadows stay colourful
// a tube along a curve in the x-y plane, and a ball; from: colour at the start or bottom, to: at the end or top
function tubeTo(B, nu, nv, at, rad, from, to) {
  B.sheet(nu, nv, (u, v) => { const e = .004, p = at(v), a = at(Math.max(0, v - e)), b = at(Math.min(1, v + e)), l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, tx = (b[0] - a[0]) / l, ty = (b[1] - a[1]) / l, q = u * Math.PI * 2, r = rad(v), c = Math.cos(q) * r; return [p[0] + ty * c, p[1] - tx * c, (p[2] || 0) - Math.sin(q) * r]; }, (u, v) => [mix(from, to, v), '#000', 0]);
}
function ballTo(B, n, x, y, z, r, from, to, flat = 1) {
  B.sheet(n, Math.max(4, n * .6 | 0), (u, v) => { const q = u * Math.PI * 2, t = v * Math.PI, s = Math.sin(t) * r; return [x + Math.cos(q) * s, y - Math.cos(t) * r * flat, z - Math.sin(q) * s]; }, (u, v) => [mix(from, to, v * 1.4 - .2), '#000', 0]);
}
// a bowl, open at the top, with a bright inside
function bowlTo(B, n, x, y, z, r, from, to, inside) {
  const out = v => [Math.sin(v * 1.75) * r, -Math.cos(v * 1.75) * r * .8], put = (dir, k) => (u, v) => { const [q, h] = out(v), a = u * Math.PI * 2; return [x + Math.cos(a) * q * k, y + r * .8 + h + (1 - k) * r * .6, z - dir * Math.sin(a) * q * k]; };
  B.sheet(n, 6, put(1, 1), (u, v) => [mix(from, to, v), '#000', 0]); B.sheet(n, 5, put(-1, .93), (u, v) => [mix(inside, to, v * v), '#000', 0]);
  B.sheet(n, 1, (u, v) => { const [q, h] = out(1), a = u * Math.PI * 2, k = 1 - .07 * v; return [x + Math.cos(a) * q * k, y + r * .8 + h + (1 - k) * r * .6, z - Math.sin(a) * q * k]; }, () => ['#ffffff', '#000', 0]);
}
const bare = B => { const g = B.build(); g.deleteAttribute('aGlow'); g.deleteAttribute('aSurf'); return g; };
const IVORY = '#fff3e2', LILAC = '#c9a8e8', PALE = '#ffffff', MID = '#e6bccb', DEEP = '#cf8fa6', SHINE = '#fff6b0';
function alienTypes() {
  const T = {}, stem = paint(new THREE.MeshLambertMaterial({ vertexColors: true })), crown = paint(new THREE.MeshLambertMaterial({ vertexColors: true }), .22);
  const lean = (h, b) => t => [b * Math.sin(t * Math.PI * .9), h * t], thick = (a, b) => t => lerp(a, b, t) + a * .8 * Math.pow(1 - t, 9);
  const make = { // each kind draws its stem into A and its crown into B; n: how round
    balls(A, B, n) { const p = lean(33, 2.4); tubeTo(A, n * .5 | 0, n > 12 ? 10 : 5, p, thick(1.25, .55), LILAC, IVORY); const P = p(1); ballTo(B, n, P[0], P[1] + 3, 0, 6.6, DEEP, PALE);
      for (const [t, dx, dy, r] of [[.55, 9, 5, 4.2], [.68, -10, 6, 5], [.42, -7, 3, 2.6]]) { const o = p(t), z = r * .5 - 2; tubeTo(A, n > 12 ? 7 : 4, n > 12 ? 5 : 3, v => [o[0] + dx * v, o[1] + dy * v * v, z * v], v => .5 - .2 * v, IVORY, IVORY); ballTo(B, n * .8 | 0, o[0] + dx, o[1] + dy + r * .7, z, r, DEEP, PALE); } },
    bowls(A, B, n) { const p = lean(30, -2); tubeTo(A, n * .5 | 0, n > 12 ? 10 : 5, p, thick(1.3, .6), LILAC, IVORY); const P = p(1); bowlTo(B, n, P[0], P[1] - .5, 0, 9, DEEP, PALE, SHINE);
      for (const [t, dx, dy, r] of [[.5, 10, 4, 4.4], [.66, -11, 4, 5.4]]) { const o = p(t); tubeTo(A, n > 12 ? 7 : 4, n > 12 ? 6 : 3, v => [o[0] + dx * v, o[1] + dy * v * v], v => .55 - .2 * v, IVORY, IVORY); bowlTo(B, n * .75 | 0, o[0] + dx, o[1] + dy - .2, 0, r, DEEP, PALE, SHINE); } },
    beads(A, B, n) { tubeTo(A, n * .5 | 0, 4, t => [0, 40 * t], thick(1.1, .3), LILAC, IVORY); [[9, 4.6, .62], [16.5, 6.2, .55], [23.5, 4.8, .6], [29.5, 3.6, .7], [34.5, 2.6, .85], [39, 1.7, 1]].forEach(([y, r, f], k) => ballTo(B, k < 4 ? n : n * .7 | 0, 0, y, 0, r, DEEP, PALE, f)); },
    spiral(A, B, n) { const H = 21, q = t => { const a = Math.PI - t * 9.2, r = lerp(9.5, 1.6, Math.pow(t, .8)); return [9.5 + Math.cos(a) * r - 3, H + Math.sin(a) * r]; }; tubeTo(A, n * .5 | 0, n > 12 ? 8 : 4, t => [6.5 - 9.5 + 3 * Math.sin(t * Math.PI) * .6, H * t], thick(1.5, 1.35), LILAC, IVORY); tubeTo(B, n * .5 | 0, n > 12 ? 40 : 18, q, t => 1.35 - .75 * t, MID, PALE); const e = q(1); ballTo(B, n * .7 | 0, e[0], e[1], 0, 1.9, SHINE, SHINE); },
    balloon(A, B, n) { const p = t => [3.2 * Math.sin(t * 5) * t, 46 * t]; tubeTo(A, n > 12 ? 7 : 4, n > 12 ? 14 : 7, p, thick(.55, .22), LILAC, IVORY); const P = p(1); ballTo(B, n, P[0], P[1] + 6, 0, 7.4, DEEP, PALE, .92); tubeTo(B, n * .6 | 0, 2, t => [P[0], P[1] - 2.4 + 2.4 * t], t => .5 + 1.7 * t, DEEP, DEEP); },
    arch(A, B, n) { tubeTo(B, n * .5 | 0, n > 12 ? 36 : 18, t => { const a = -.75 + t * (Math.PI + 1.5); return [Math.cos(a) * 14, 8.5 + Math.sin(a) * 14]; }, t => 1.25 + .5 * Math.sin(t * Math.PI), MID, PALE); for (const [a, r] of [[1.57, 2.7], [1.2, 1.8], [1.94, 1.8]]) ballTo(A, n * .7 | 0, Math.cos(a) * (15 + r * .8), 8.5 + Math.sin(a) * (15 + r * .8), 0, r, LILAC, IVORY); }
  };
  for (const k in make) { const g = n => { const A = new SurfaceBuilder(), B = new SurfaceBuilder(); make[k](A, B, n); return [bare(A), bare(B)]; }, a = g(22), b = g(13);
    T[k] = { rad: 1.7, near: [[a[0], stem, 2, true], [a[1], crown, 1, true], [a[0], INK, 1, false], [a[1], INK, 1, false]], far: [[b[0], stem, 2, false], [b[1], crown, 1, false]] }; }
  return T;
}
// small plants: pins with round heads, little curls, stars of soft leaves
function alienFlora() {
  const out = [];
  { const A = new SurfaceBuilder(); for (const [x, z, h, r] of [[0, 0, 1.5, .27], [.5, .25, 1, .2], [-.35, .4, .75, .17]]) { tubeTo(A, 4, 2, t => [x + .12 * Math.sin(t * 3), h * t, z], () => .035, LILAC, IVORY); ballTo(A, 8, x + .02, h + r * .6, z, r, MID, PALE); } out.push(bare(A)); }
  { const A = new SurfaceBuilder(); for (const [x, z, s] of [[0, 0, 1], [.55, .3, .65]]) tubeTo(A, 5, 13, t => t < .45 ? [x - .3 * s, 2 * t * s, z] : (a => [x - .3 * s + (.32 - Math.cos(a) * lerp(.32, .07, (t - .45) / .55)) * s, (.9 + Math.sin(a) * lerp(.32, .07, (t - .45) / .55)) * s, z])((t - .45) / .55 * 7), t => (.085 - .05 * t) * s, MID, PALE); out.push(bare(A)); }
  { const A = new SurfaceBuilder(); for (let k = 0; k < 6; k++) { const a = k / 6 * 6.283, c = Math.cos(a), s = Math.sin(a), h = k % 2 ? .75 : 1.05; A.sheet(5, 3, (u, v) => { const q = u * 6.283, r = .15 * Math.sin(Math.min(1, v * .8 + .2) * Math.PI) + .01, d = .1 + v * .62, x = Math.cos(q) * r, w = -Math.sin(q) * r * .6; return [c * d - s * x, h * v * (1.25 - .45 * v) + w, s * d + c * x]; }, (u, v) => [mix(DEEP, PALE, v), '#000', 0]); } out.push(bare(A)); }
  return out;
}
