# the towers of the race become a function of their own, so that the flag world can use them too
p='canyon.src.js'; t=open(p).read()
a=t.index("    TOWERS.forEach(([s, w, r, h], q) => {"); b=t.index("\n",a); line=t[a:b+1]; c=t.index("\n",b+1); line2=t[b+1:c]
old=line+line2
new='''    TOWERS.forEach(([s, w, r, h], q) => { const [cx, cz] = point(s, w), S = tower(cx, cz, r, h, floor(s, w) - 1.4, q, Math.atan2(...(p => [p[1] - cz, p[0] - cx])(point(s, w * 1.3)))); S.at.fill(s); S.box = box(56, 56); L.push(S); });'''
t=t[:a]+new+t[c:]
fn='''// a rock tower that stands free, some with a broad cap. back: where the picture of the rock meets itself
function tower(cx, cz, r, h, y0, q, back) {
  const n = 19, m = 15, cap = q % 3 !== 1, round = TAU * r * .9;
  return sheet(n, m, 'rock', (i, j) => { const f = i / (n - 1), a = back + f * TAU, u = q * 13 + f * round, t = j / (m - 1), seam = smooth(Math.min(f, 1 - f) * 7), T = Math.min(1, t / .9), y = y0 + (h + 1.4) * T + (t > .9 ? (t - .9) * 6 : 0);
    let k = 1.16 - .34 * T + .2 * (1 - T) ** 5 - .2 * Math.exp(-(((T - .62) / .12) ** 2)) * (cap ? 1 : .3) + (cap ? .3 * smooth((T - .7) / .08) : 0) + .22 * (noise(Math.cos(a) * 1.3 + q * 5, Math.sin(a) * 1.3 + T * 3) - .5); k *= t > .9 ? Math.sqrt(Math.max(0, 1 - ((t - .9) / .1) ** 2)) * .98 : 1; const R = Math.max(0, r * k + relief(u, y + q * 7) * .17 * seam * (t > .9 ? 0 : 1)); return { p: [cx + Math.cos(a) * R, y, cz + Math.sin(a) * R], t: [u, y + q * 7], c: tint(y, u, y - y0 - 1.4) }; }, { name: 'tower' });
}

// ================================================================ the race
export const LOOP'''
assert t.count("// ================================================================ the race\nexport const LOOP")==1
t=t.replace("// ================================================================ the race\nexport const LOOP",fn); open(p,'w').write(t); print('ok')
