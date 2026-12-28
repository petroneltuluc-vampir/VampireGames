/* ---------- our vampire: heavy brows; the short black beard is grown by growBeard ---------- */
function heroHead(P, pos, nor, idx) {
  const p = [], n = [], c = [], ix = [], rn = mulberry(11), rr = (a, b) => a + (b - a) * rn();
  // locks: thin tapering tubes that curl
  const tube = (P2, r0, sh, flat = .7) => { const s = p.length / 3, K = P2.length, up = v3(0, 1, 0), d = v3(0, 0, 0), a = v3(0, 0, 0), b = v3(0, 0, 0); for (let k = 0; k < K; k++) { const t = k / (K - 1), r = r0 * Math.sin(Math.min(1, .28 + t * .9) * Math.PI) ** .7 * (1 - t * .35) + .0004; d.subVectors(P2[Math.min(K - 1, k + 1)], P2[Math.max(0, k - 1)]).normalize(); a.crossVectors(d, Math.abs(d.y) > .9 ? v3(0, 0, 1) : up).normalize(); b.crossVectors(a, d); for (let i = 0; i <= 6; i++) { const q = i / 6 * TAU, x = Math.cos(q), y = Math.sin(q); p.push(P2[k].x + (a.x * x + b.x * y * flat) * r, P2[k].y + (a.y * x + b.y * y * flat) * r, P2[k].z + (a.z * x + b.z * y * flat) * r); n.push(a.x * x + b.x * y, a.y * x + b.y * y, a.z * x + b.z * y); c.push(4 + sh * (.45 + .75 * t) * (i % 2 ? .8 : 1.15)); } } for (let k = 0; k < K - 1; k++) for (let i = 0; i < 6; i++) { const q = s + k * 7 + i; ix.push(q, q + 7, q + 1, q + 1, q + 7, q + 8); } };
  const F = []; for (let k = 0; k < idx.length; k += 3) { const a = idx[k] * 3, b = idx[k + 1] * 3, d = idx[k + 2] * 3; if (pos[a + 1] > 1.58 && pos[a + 1] < 1.76 && pos[a + 2] > .05) F.push([a, b, d]); }
  const skin = (x, y) => { let z = -1; for (const [a, b, d] of F) { const x1 = pos[b] - pos[a], y1 = pos[b + 1] - pos[a + 1], x2 = pos[d] - pos[a], y2 = pos[d + 1] - pos[a + 1], D = x1 * y2 - x2 * y1; if (Math.abs(D) < 1e-12) continue; const px = x - pos[a], py = y - pos[a + 1], u = (px * y2 - x2 * py) / D, v = (x1 * py - px * y1) / D; if (u < -.01 || v < -.01 || u + v > 1.01) continue; z = Math.max(z, pos[a + 2] + u * (pos[b + 2] - pos[a + 2]) + v * (pos[d + 2] - pos[a + 2])); } return z < 0 ? .1 : z; };
  const used = [], B = P.beard;
  for (const s of [-1, 1]) { for (let i = 0; i < 9; i++) { const q = []; for (let k = 0; k <= 7; k++) { const t = k / 7, e = i / 9 + t * .3, x = s * (.0105 + e * .045), y = 1.6955 + .0125 * Math.min(1, e / .72) - Math.max(0, e - .78) * .016 + (i % 2 - .5) * .003; q.push(v3(x, y, skin(x, y) + .0022)); } tube(q, .0052, .006 + (i % 3) * .006, .8); } }
  return { p, n, c, i: ix };
}

/* the head of our vampire: broad nose, heavy ridge over the eyes, strong cheekbones and jaw */
function heroFace(p, n) {
  const st = (a, b, t) => { const q = clamp((t - a) / (b - a), 0, 1); return q * q * (3 - 2 * q); }, g = (t, c, w) => Math.exp(-(((t - c) / w) ** 2));
  for (let i = 0; i < n; i++) { const j = i * 3, x = p[j], y = p[j + 1], z = p[j + 2], ax = Math.abs(x), sg = Math.sign(x); if (y < 1.55 || ax > .13) continue;
    const nose = g(y, 1.655, .02) * st(.03, .012, ax) * st(.112, .124, z), br = g(y, 1.7045, .0085) * st(.045, .095, z) * st(.066, .045, ax), ch = g(y, 1.658, .013) * g(ax, .062, .018) * st(.03, .07, z), jaw = st(1.655, 1.605, y) * st(1.555, 1.585, y) * st(.03, .06, ax);
    p[j] += x * .08 * nose + sg * (.0045 * ch + .005 * jaw); p[j + 1] -= .003 * br; p[j + 2] += .0035 * nose + .0045 * br + .0045 * ch; }
  return p;
}

/* the skin under the beard: the whole lower face; the picture program cuts a clean line */
function heroBeard(P, p, ix) { const v = [], l = [], t = [], id = new Map(), ok = i => p[i * 3 + 1] > 1.535 && p[i * 3 + 1] < 1.705 && p[i * 3 + 2] > .008 && Math.abs(p[i * 3]) < .1, add = i => { if (!id.has(i)) { id.set(i, v.length); v.push(i); const x = Math.abs(p[i * 3]), y = p[i * 3 + 1], q = 1 - clamp((x - .012) / .045, 0, 1), k = clamp((1.622 - y) / .034, 0, 1); l.push(.005 + .012 * q * k); } return id.get(i); }; for (let k = 0; k < ix.length; k += 3) if (ok(ix[k]) && ok(ix[k + 1]) && ok(ix[k + 2])) t.push(add(ix[k]), add(ix[k + 1]), add(ix[k + 2])); P.beard = { v, l, t }; }
