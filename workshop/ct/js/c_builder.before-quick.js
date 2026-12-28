/* ================= building blocks of geometry ================= */
const v3 = (x, y, z) => new THREE.Vector3(x, y, z), WHITE = [1, 1, 1];
const hex = (c, k = 1) => { const q = new THREE.Color(c); return [q.r * k, q.g * k, q.b * k]; };
const TILE = { stone: 3, stoneD: 3, wood: 2, rust: 2, concrete: 3, white: 3, canvas: 2, roof: 3, slate: 3, dirt: 4, grass: 4, cobble: 4, walk0: 3, walk1: 3 }; // metres that one picture covers
const hash = (x, y, z = 0) => { let n = Math.imul(Math.round(x * 8) | 0, 374761393) + Math.imul(Math.round(y * 8) | 0, 668265263) + Math.imul(Math.round(z * 8) | 0, 2147483629) | 0; n = Math.imul(n ^ n >>> 13, 1274126177); return ((n ^ n >>> 16) >>> 0) / 4294967296; }; // own dice for looks: the layout of the city does not depend on them
class Mass { // corners of a mesh: place, direction, picture, colour and light, layer / state / number / flat
  constructor(n = 1024) { this.n = this.m = 0; this.cap = n; this.icap = n * 2; this.p = new Float32Array(n * 3); this.d = new Int8Array(n * 4); this.u = new Uint16Array(n * 2); this.c = new Uint8Array(n * 4); this.s = new Uint8Array(n * 4); this.i = new Uint32Array(n * 2); }
  room(v, i) { const g = (a, k) => { const b = new a.constructor(k); b.set(a); return b; }; if (this.n + v > this.cap) { this.cap = Math.max(this.cap * 2, this.n + v); for (const [k, w] of [['p', 3], ['d', 4], ['u', 2], ['c', 4], ['s', 4]]) this[k] = g(this[k], this.cap * w); } if (this.m + i > this.icap) { this.icap = Math.max(this.icap * 2, this.m + i); this.i = g(this.i, this.icap); } }
  // a part of the kit. m: x, y, z direction and place (12 numbers); o: col, s0, s1 (brightness below and above), e, state, rnd, ml, mr (mitre at the corners)
  stamp(G, l, h, m, o) {
    const { nv, ni, P, N, U: Q, A, I, C, S: SL } = G; this.room(nv, ni); const b = this.n, col = o.col || WHITE, s0 = o.s0 ?? 1, s1 = o.s1 ?? s0, ml = o.ml || 0, mr = o.mr || 0, e = clamp(Math.round((o.e || 0) * 255), 0, 255), turn = o.state === 4 && !SL ? 8191 : 0;
    for (let k = 0, j = b; k < nv; k++, j++) {
      let x = P[k * 3]; const y = P[k * 3 + 1], z = P[k * 3 + 2]; if (ml && x < .004) x -= z * ml; else if (mr && x > 2.996) x += z * mr; const nx = N[k * 3], ny = N[k * 3 + 1], nz = N[k * 3 + 2], sh = A[k * 2] * lerp(s0, s1, clamp(y / h, 0, 1));
      this.p[j * 3] = m[0] * x + m[3] * y + m[6] * z + m[9]; this.p[j * 3 + 1] = m[1] * x + m[4] * y + m[7] * z + m[10]; this.p[j * 3 + 2] = m[2] * x + m[5] * y + m[8] * z + m[11];
      const a = m[0] * nx + m[3] * ny + m[6] * nz, c = m[1] * nx + m[4] * ny + m[7] * nz, d = m[2] * nx + m[5] * ny + m[8] * nz, q = 127 / (Math.hypot(a, c, d) || 1); this.d[j * 4] = a * q; this.d[j * 4 + 1] = c * q; this.d[j * 4 + 2] = d * q;
      this.u[j * 2] = turn ? turn - Q[k * 2] : Q[k * 2]; this.u[j * 2 + 1] = Q[k * 2 + 1]; const own = C && !(SL[k * 2 + 1] & 2); for (let t = 0; t < 3; t++) this.c[j * 4 + t] = Math.min(255, (own ? 1 : col[t]) * sh * (C ? C[k * 4 + t] / 255 : 1)); this.c[j * 4 + 3] = C ? Math.max(own ? 0 : e, C[k * 4 + 3]) : e; this.s[j * 4] = SL ? SL[k * 2] : l; this.s[j * 4 + 1] = SL && SL[k * 2 + 1] & 4 ? 3 : o.state || 0; this.s[j * 4 + 2] = o.rnd || 0; this.s[j * 4 + 3] = A[k * 2 + 1];
    }
    const flip = m[0] * (m[4] * m[8] - m[5] * m[7]) - m[1] * (m[3] * m[8] - m[5] * m[6]) + m[2] * (m[3] * m[7] - m[4] * m[6]) < 0; for (let k = 0; k < ni; k++) this.i[this.m + k] = b + I[flip ? k - k % 3 + (3 - k % 3) % 3 : k]; this.n += nv; this.m += ni;
  }
  copy(o, v0, i0, i1) { // some triangles of another mesh, four corners each six numbers
    const q = (i1 - i0) / 6; this.room(q * 4, i1 - i0); const b = this.n - v0; this.p.set(o.p.subarray(v0 * 3, (v0 + q * 4) * 3), this.n * 3); this.d.set(o.d.subarray(v0 * 4, (v0 + q * 4) * 4), this.n * 4); this.u.set(o.u.subarray(v0 * 2, (v0 + q * 4) * 2), this.n * 2); this.c.set(o.c.subarray(v0 * 4, (v0 + q * 4) * 4), this.n * 4); this.s.set(o.s.subarray(v0 * 4, (v0 + q * 4) * 4), this.n * 4); for (let k = i0; k < i1; k++) this.i[this.m++] = o.i[k] + b; this.n += q * 4;
  }
  trim() { const n = this.n; this.p = this.p.slice(0, n * 3); this.d = this.d.slice(0, n * 4); this.u = this.u.slice(0, n * 2); this.c = this.c.slice(0, n * 4); this.s = this.s.slice(0, n * 4); this.i = this.i.slice(0, this.m); this.cap = n; this.icap = this.m; }
  geometry(ox, oy, oz) { // places as whole numbers, 512 to the metre (without a middle point: in metres)
    const g = new THREE.BufferGeometry(), n = this.n, p = new Int16Array(ox === undefined ? 0 : n * 4); if (ox !== undefined) for (let k = 0; k < n; k++) { p[k * 4] = Math.round((this.p[k * 3] - ox) * 512); p[k * 4 + 1] = Math.round((this.p[k * 3 + 1] - oy) * 512); p[k * 4 + 2] = Math.round((this.p[k * 3 + 2] - oz) * 512); }
    g.setAttribute('position', ox === undefined ? new THREE.BufferAttribute(this.p.slice(0, n * 3), 3) : new THREE.BufferAttribute(p, 4)); g.setAttribute('normal', new THREE.BufferAttribute(this.d.slice(0, n * 4), 4, true)); g.setAttribute('aU', new THREE.BufferAttribute(this.u.slice(0, n * 2), 2, true)); g.setAttribute('aC', new THREE.BufferAttribute(this.c.slice(0, n * 4), 4, true)); g.setAttribute('aS', new THREE.BufferAttribute(this.s.slice(0, n * 4), 4));
    g.setIndex(new THREE.BufferAttribute(n > 65535 ? this.i.slice(0, this.m) : Uint16Array.from(this.i.subarray(0, this.m)), 1)); g.computeBoundingSphere(); return g;
  }
}
const unQ = (m, ox, oy, oz) => { m.matrixAutoUpdate = false; m.matrix.makeScale(1 / 512, 1 / 512, 1 / 512).setPosition(ox, oy, oz); m.updateMatrixWorld(true); return m; };
class Builder {
  constructor(cut) { this.q = new Mass(); this.parts = []; this.m = null; this.cut = !!cut; }
  // corners: bottom left, bottom right, top right, top left. s: brightness of the bottom and top edge
  quad(a, b, c, d, cellName, o = {}) {
    if (this.m) { a = a.clone().applyMatrix4(this.m); b = b.clone().applyMatrix4(this.m); c = c.clone().applyMatrix4(this.m); d = d.clone().applyMatrix4(this.m); }
    const ux = b.x - a.x, uy = b.y - a.y, uz = b.z - a.z, wx = d.x - a.x, wy = d.y - a.y, wz = d.z - a.z;
    let nx = uy * wz - uz * wy, ny = uz * wx - ux * wz, nz = ux * wy - uy * wx; const l = Math.hypot(nx, ny, nz) || 1; nx /= l; ny /= l; nz /= l;
    const M = this.q, lay = this.cut ? SHEET.C[cellName] : LAYER(cellName), t = !this.cut && !o.r && TILE[SHEET.L[cellName] === undefined ? ALIAS[cellName] : cellName]; let r = o.r || [0, 0, 1, 1];
    if (t) { const w = Math.min(7.5, Math.hypot(ux, uy, uz) / t), h = Math.min(7.5, Math.hypot(wx, wy, wz) / t), s = hash(a.x + b.x, a.z, a.y); if (ny > .99 && !this.m && !o.turn) { const x = ((a.x / t) % 1 + 1) % 1, z = ((-a.z / t) % 1 + 1) % 1; r = [x, z, x + w, z + h]; } else r = o.turn ? [0, s % .4, h, s % .4 + w] : [s % .4, 0, s % .4 + w, h]; }
    M.room(4, 6); const n = M.n, col = o.col || WHITE, s0 = o.s0 ?? 1, s1 = o.s1 ?? s0; let k = n;
    for (const [v, u, w, s] of [[a, r[0], r[1], s0], [b, r[2], r[1], s0], [c, r[2], r[3], s1], [d, r[0], r[3], s1]]) { M.p.set([v.x, v.y, v.z], k * 3); M.d.set([nx * 127, ny * 127, nz * 127], k * 4); M.u.set(t && o.turn ? [w * 8191, u * 8191] : [u * 8191, (t ? 8 - w : 1 - w) * 8191], k * 2); M.c.set([Math.min(255, col[0] * s * 255), Math.min(255, col[1] * s * 255), Math.min(255, col[2] * s * 255), Math.min(255, (o.e || 0) * 255)], k * 4); M.s.set([lay, o.state || 0, o.rnd || 0, 0], k * 4); k++; }
    M.i.set([n, n + 1, n + 2, n, n + 2, n + 3], M.m); M.n += 4; M.m += 6;
  }
  part(name, m, o = {}) { const G = PARTS[name]; if (!G || !(G.far || G.near)) return; if (this.m) { const q = this.m.elements, r = new Float32Array(12); for (let c = 0; c < 4; c++) for (let k = 0; k < 3; k++) r[c * 3 + k] = q[k] * m[c * 3] + q[4 + k] * m[c * 3 + 1] + q[8 + k] * m[c * 3 + 2] + (c > 2 ? q[12 + k] : 0); m = r; } this.parts.push({ G, m, o }); }
  flat(x0, z0, x1, z1, y, cellName, o) { if (!this.m && !this.cut) { x1 += .012; z0 -= .012; } this.quad(v3(x0, y, z1), v3(x1, y, z1), v3(x1, y, z0), v3(x0, y, z0), cellName, o); }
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
    for (let k = 0; k < seg; k++) this.quad(P(a, r0, k), P(a, r0, k + 1), P(b, r1, k + 1), P(b, r1, k), cellName, { ...(TILE[cellName] ? {} : { r: [k / seg, 0, (k + 1) / seg, 1] }), ...o });
    if (o.cap) for (let k = 0; k < seg; k += 2) this.quad(P(b, r1, k), P(b, r1, k + 1), P(b, r1, k + 2), b, cellName, o);
  }
  at(x, y, z, ry = 0, rx = 0, rz = 0) { this.m = new THREE.Matrix4().compose(v3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz, 'YXZ')), v3(1, 1, 1)); return this; }
  done() { this.m = null; return this; }
  // sorts everything into 16 fields round (x, z) and makes the far copy; the near copies are made when somebody comes close
  build(x, z) {
    const q = this.q, N = 4, F = 62 / N, Q = Array.from({ length: N * N }, () => []), W = Q.map(() => []), f = v => clamp(Math.floor((v + 31) / F), 0, N - 1), at = (a, b) => f(a - x) + N * f(b - z); for (let k = 0; k < q.n; k += 4) Q[at((q.p[k * 3] + q.p[k * 3 + 6]) / 2, (q.p[k * 3 + 2] + q.p[k * 3 + 8]) / 2)].push(k); for (const p of this.parts) { const m = p.m, w = (p.G.mid || p.G.w || 0) / 2; W[p.at ? at(...p.at) : at(m[9] + m[0] * w, m[11] + m[2] * w)].push(p); }
    const M = new Mass(Math.max(64, q.n + this.parts.length * 8)); this.cuts = []; this.box = []; for (let small = 0; small < 2; small++) { for (let k = 0; k < N * N; k++) { if (!small) for (const v of Q[k]) M.copy(q, v, v / 4 * 6, v / 4 * 6 + 6); const v0 = M.n, i0 = M.m, b = this.box[k] || (this.box[k] = new THREE.Box3()); for (const p of W[k]) if (p.G.far && !!p.G.small === !!small) M.stamp(p.G.far, p.G.l, p.G.h, p.m, p.o); (this.cuts[k] = this.cuts[k] || []).push(i0, M.m - i0); if (M.n > v0) b.union(new THREE.Box3().setFromArray(M.p.subarray(v0 * 3, M.n * 3))); } if (!small) this.big = M.m; } // the small things come last: far blocks are drawn without them
    this.W = W; return M; // (the flat faces of a field stay in the far copy, only its parts are exchanged)
  }
  near(k) { const M = new Mass(Math.max(64, this.W[k].length * 200)); for (const p of this.W[k]) { const G = p.G.near || p.G.far; if (G) M.stamp(G, p.G.l, p.G.h, p.m, p.o); } return M; }
}
