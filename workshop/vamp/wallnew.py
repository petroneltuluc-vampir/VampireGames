s=open('g_film.js').read()
i=s.index("/* ---------- walls ---------- */")
head='''/* ================= climbing: hands and feet are put on the wall and stay there while the body moves on ================= */
const POSES = { climb: 48, dash: 48, gather: 16, leap: 24, perch: 24, coil: 2, land: 2, kneel: 24 }, WALLZ = .3; // number of steps in every movement
const CLIMB = .72, DASH = 1.42; // how far the body moves in one round of the four limbs
function limb(q, beta, hi, travel) { q -= Math.floor(q); if (q < beta) return [hi - travel * q / beta, 0]; const u = (q - beta) / (1 - beta), k = u * u * (3 - 2 * u); return [hi - travel + travel * k, Math.sin(Math.PI * u)]; }
function poseOf(k, p, s, M) { // hand, foot: where they are; the others: where the bone points; s is the side of the body (x), y up, z forward
  const w = Math.sin(p * TAU), c = Math.cos(p * TAU), ar = M.al / .557, side = s < 0 ? .5 : 0;
  if (k === 'climb' || k === 'dash') { const d = k === 'dash', be = d ? .36 : .62, tr = d ? .5 : .446, [hy, hl] = limb(p + side, be, .42 * ar, tr), [fy, fl] = limb(p + side + .56, be, d ? -.1 : -.12, tr), sw = d ? .11 : .15;
    return { dx: .035 * c, dz: d ? .05 + .02 * Math.sin(p * TAU * 2) : .075, hand: [s * (M.sx + .23 * ar - .05 * hl), M.sy + hy, WALLZ - .035 - hl * .13], elbow: [s, -.35, -.75], foot: [s * (M.hx + .24 + .05 * fl), M.hy + fy - .0, WALLZ - .085 - fl * .1], knee: [s, .25, -.55], fingers: [s * .3, 1, -.9 * hl], toes: [s * .75, .35, .55], Spine: [sw * c, 1, d ? .02 + .05 * w : -.02], Spine1: [-sw * .5 * c, 1, -.06], Neck: [-sw * .9 * c, .82, -.42], nod: d ? .75 : .62 + .1 * w }; }
  if (k === 'gather') return { dz: .1 + .008 * w, dy: -.1 + .01 * w, hand: [s * (M.sx + .2), M.sy + .0, WALLZ - .035], elbow: [s, -.2, -.9], foot: [s * (M.hx + .22), M.hy - .18, WALLZ - .085], knee: [s, .3, -.6], fingers: [s * .35, 1, 0], toes: [s * .75, .35, .55], Spine: [.03 * c, 1, .1], Neck: [0, .7, -.6], nod: .95 };
  if (k === 'leap') { const a = soft(p / .3), b = soft((p - .55) / .45), l = s > 0 ? 1 : 0; // push off, fly with open claws, legs forward to land
    return { UpperArm: [s * lerp(.35, .85, a), lerp(.1, .75, a) - .35 * b, lerp(.6, .25, a) + .35 * b], Forearm: [s * lerp(.05, .35, a), lerp(.6, .75, a), lerp(.5, .5, a)], Thigh: [s * lerp(.55, .22, a), lerp(-.1, -.95, a) + .3 * b, lerp(.6, -.25 - .25 * l, a) + (.85 + .3 * l) * b], Calf: [s * .05, -.95 + .2 * b, lerp(-.7, -.35 - .3 * (1 - l), a) + .3 * b], Spine: [0, 1, lerp(.35, -.12, a) + .35 * b], Neck: [0, .85, lerp(0, -.35, a) + .3 * b], nod: lerp(.6, .75, a) * (1 - b), claw: 1 }; }
  if (k === 'perch') return { dy: -.4 + .01 * w, UpperArm: [s * .3, -.8, .5], Forearm: [s * -.12, -.85, .45], Thigh: [s * .68, -.12, .72], Calf: [s * -.12, -.95, -.32], Spine: [.02 * c, .82, .58 + .015 * w], Neck: [.03 * c, .97, .1], nod: .2 };
  if (k === 'coil') return { dy: -.52, UpperArm: [s * .55, -.6, -.65], Forearm: [s * .15, -.9, -.1], Thigh: [s * .6, .12, .8], Calf: [s * -.1, -.85, -.55], Spine: [0, .62, .8], Neck: [0, .9, .2], nod: .55 };
  if (k === 'land') return { dy: -.5, UpperArm: [s * .5, -.75, .45], Forearm: [s * .1, -.85, .4], Thigh: s > 0 ? [.45, .05, .85] : [-.5, -.6, .3], Calf: s > 0 ? [0, -.98, -.3] : [-.1, -.35, -.9], Spine: [0, .7, .72], Neck: [0, .95, .1], nod: .5 };
  return { dy: -.45, UpperArm: [s * .28, -.95, .2], Forearm: [s * .02, -.8, .55], Thigh: [s * .14, -1, .1], Calf: [s * .05, -.12, -1], Spine: [0, 1, .22 + .03 * w], Neck: [0, .85, .5] };
}
function poseRows(J, P, clip, C, k, F, W, inv, get) { // fills the rows of one pose in the movement table
  const Q = get(Int16Array, clip.q), T = get(Int16Array, clip.p), n = J.bones.length, wm = J.bones.map(() => new THREE.Matrix4()), L = new THREE.Matrix4(), R0 = new THREE.Matrix4(), v = v3(0, 0, 0), t = v3(0, 0, 0), q = new THREE.Quaternion(), one = v3(1, 1, 1), kid = {}, bi = x => J.bones.indexOf('Bip01_' + x), bp = P.bp; J.bones.forEach((b, i) => { for (const [a, c] of [['UpperArm', 'Forearm'], ['Forearm', 'Hand'], ['Thigh', 'Calf'], ['Calf', 'Foot'], ['Spine', 'Spine1'], ['Spine1', 'Spine2'], ['Neck', 'Head'], ['Foot', 'Toe0']]) if (b.replace(/^Bip01_([LR]_)?/, '') === a) kid[i] = [a, J.bones.indexOf(b.slice(0, -a.length) + c)]; });
  const M = { al: bp[bi('L_Forearm')][0] + bp[bi('L_Hand')][0], sx: Math.abs(bp[bi('L_Clavicle')][2]) + bp[bi('L_UpperArm')][0] * .8, hx: Math.abs(bp[bi('L_Thigh')][2]), hy: bp[0][1] }; M.sy = M.hy + bp[bi('Spine')][0] + bp[bi('Spine1')][0] + bp[bi('Spine2')][0] + bp[bi('Neck')][0] + bp[bi('L_Clavicle')][0];
  const S0 = v3(0, 0, 0), D = v3(0, 0, 0), E = v3(0, 0, 0), X = v3(0, 0, 0), Y = v3(0, 0, 0), Z = v3(0, 0, 0), turn = (m, R) => { const e = m.elements, x = e[12], y = e[13], z = e[14]; e[12] = e[13] = e[14] = 0; m.premultiply(R); e[12] = x; e[13] = y; e[14] = z; };
  const bend = (S1, g, pole, a, b, low) => { D.fromArray(g).sub(S1); const d = Math.min(D.length(), (a + b) * .985); D.normalize(); const x = (a * a - b * b + d * d) / (2 * d), h = Math.sqrt(Math.max(0, a * a - x * x)); E.fromArray(pole); E.addScaledVector(D, -E.dot(D)).normalize(); X.copy(S1).addScaledVector(D, x).addScaledVector(E, h); if (!low) return X.sub(S1); return D.multiplyScalar(d).add(S1); };
  for (let f = 0; f < C.n; f++) for (let b = 0; b < n; b++) {
    q.set(Q[b * 4], Q[b * 4 + 1], Q[b * 4 + 2], Q[b * 4 + 3]).normalize(); const s = J.bones[b].includes('_L_') ? 1 : -1, A = poseOf(k, C.loop ? f / C.n : f / (C.n - 1), s, M); if (!b) v.set(T[0] / 1e4 + (A.dx || 0), T[1] / 1e4 + (A.dy || 0), A.dz ?? T[2] / 1e4); else v.fromArray(bp[b]); L.compose(v, q, one); if (J.parent[b] < 0) wm[b].copy(L); else wm[b].multiplyMatrices(wm[J.parent[b]], L);
    const K = kid[b], e0 = wm[b].elements; let aim = null; S0.set(e0[12], e0[13], e0[14]);
    if (K) { const [a, c] = K, [g, pole, low] = a === 'UpperArm' ? [A.hand, A.elbow] : a === 'Forearm' ? [A.hand, 0, 1] : a === 'Thigh' ? [A.foot, A.knee] : a === 'Calf' ? [A.foot, 0, 1] : []; if (g) { if (low) aim = v.fromArray(g).sub(S0); else { const l1 = v.fromArray(bp[c]).length(), c2 = kid[c][1], l2 = v.fromArray(bp[c2]).length(); aim = bend(S0, g, pole, l1, l2); } } else if (a === 'Foot') { if (A.toes) aim = v.fromArray(A.toes); } else if (A[a]) aim = v.fromArray(A[a]); if (aim) { t.fromArray(bp[c]).transformDirection(wm[b]); q.setFromUnitVectors(t, aim.normalize()); turn(wm[b], R0.makeRotationFromQuaternion(q)); } }
    else if (A.fingers && /Hand$/.test(J.bones[b])) { X.fromArray(A.fingers).normalize(); Y.set(0, 0, 1).addScaledVector(X, -X.z).normalize(); Z.crossVectors(X, Y); L.makeBasis(X, Y, Z); for (let j = 0; j < 11; j++) if (j % 4 < 3) e0[j] = L.elements[j]; }
    else if (A.claw && /Hand$/.test(J.bones[b])) turn(wm[b], R0.makeRotationX(-.5));
    if (A.nod && J.bones[b] === 'Bip01_Head') turn(wm[b], R0.makeRotationX(-A.nod));
    const e = L.multiplyMatrices(wm[b], inv[b]).elements, r = ((C.o + f) * W + b * 3) * 4; for (let j = 0; j < 3; j++) { F[r + j * 4] = e[j]; F[r + j * 4 + 1] = e[4 + j]; F[r + j * 4 + 2] = e[8 + j]; F[r + j * 4 + 3] = e[12 + j]; }
  }
}
function poseFrames(s, e, T) { // two neighbouring steps and how much of each, so that nothing jumps
  const C = CLIP[s][e.pose], p = e.pph ?? T * .3, x = C.loop ? (p - Math.floor(p)) * C.n : clamp(p, 0, 1) * (C.n - 1), a = Math.floor(x); return [C.o + a, C.o + (C.loop ? (a + 1) % C.n : Math.min(C.n - 1, a + 1)), x - a];
}
'''
s=head+s[i:]
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
def fn(name,new):
    global s; i=s.index("function "+name+"("); j=s.index("\n",i)
    if name=='crawl': j=s.index("\n}",i)+2
    s=s[:i]+new+s[j:]
fn('onWall',"function onWall(e, f, y) { e.wall = { ...f, lx: 0, up: 1, t: 0, roll: 0, rr: 0, v: 0 }; e.p.y = y ?? e.p.y; e.v = e.run = 0; e.wind = 0; e.rdy = 0; e.hunt = 0; e.pose = 'climb'; e.pph = Math.random(); e.tilt = 10; }")
fn('offWall',"function offWall(e) { e.wall = null; e.pose = null; e.tilt = undefined; e.pph = undefined; e.dash = 0; }")
fn('crawl','''function crawl(e, dt, lx, up, sp, quick = 1) { // moves along the wall; false at a corner
  const w = e.wall, cx = -w.nz, cz = w.nx; /* the body's own x axis when it looks at the wall */ const l = Math.hypot(lx, up) || 1; lx /= l; up /= l;
  w.rr = lerp(w.rr, clamp(wrapA(Math.atan2(-lx, up) - w.roll) * 5 * quick, -3.4 * quick, 3.4 * quick), 1 - Math.exp(-dt * 7 * quick)); w.roll += w.rr * dt; w.v += clamp(sp - w.v, -9 * dt, (1.2 + w.v * 2.6) * dt); /* gets faster and faster */
  const a = -Math.sin(w.roll), b = Math.cos(w.roll), go = w.v * (1 + .38 * (1 - clamp(w.v / 3, 0, 1)) * Math.sin((e.pph * 2 + .1) * TAU)); /* slow crawling goes in heaves */
  const nx = w.x + cx * a * go * dt, nz = w.z + cz * a * go * dt, y = e.p.y + BELLY; let ok = true; const s = Math.sign(a) * .7, ex = nx + cx * s, ez = nz + cz * s, h = hAt(ex - w.nx * .5, ez - w.nz * .5); if (h > y + 1 && !hAt(ex + w.nx * .5, ez + w.nz * .5)) { w.x = nx; w.z = nz; w.h = Math.min(h, hAt(nx - w.nx * .5, nz - w.nz * .5) || h); } else ok = false;
  const y0 = e.p.y; e.p.y = y0 < .25 ? y0 + Math.max(.9, b * go) * dt : clamp(y0 + b * go * dt, .25, Math.max(y0 - 2 * dt, w.h - 1.9)); const k = 1 - Math.exp(-dt * 9); e.p.x += (w.x + w.nx * OFF * e.sc - e.p.x) * k; e.p.z += (w.z + w.nz * OFF * e.sc - e.p.z) * k; e.yaw += wrapA(Math.atan2(-w.nx, -w.nz) - e.yaw) * k;
  e.dash = clamp((w.v - 1.1) / 2.2, 0, 1); e.pph += (go + Math.abs(w.rr) * .22) * dt / (lerp(CLIMB, DASH, e.dash) * e.sc); if (e.pph > 1e3) e.pph -= 1e3; e.tilt = 10 + ((w.roll % TAU) + TAU) % TAU; return ok;
}''')
fn('leapTo','''function leapTo(e, q, T, hi = 1.2) { // from a wall head first: the body turns in the air and lands on its feet
  const p = { x: q.x, y: 0, z: q.z }; pushOut(p, .45); p.y = floorAt(p.x, p.z, (q.y || 0) + 1); const w = e.wall, dive = w && Math.cos(w.roll) < -.2, y1 = Math.atan2(p.x - e.p.x, p.z - e.p.z); let y0 = e.yaw; if (dive) y0 = Math.atan2(w.nx, w.nz); offWall(e); e.leap = { a: { ...e.p }, b: p, t: 0, T, hi, y0, y1, p0: dive ? Math.PI : 0 }; e.pose = 'leap'; e.pph = 0; e.yaw = y0; e.tilt = 30 + e.leap.p0; }''')
fn('flying','''function flying(e, dt) { const l = e.leap, k = Math.min(1, (l.t += dt) / l.T); e.p.x = lerp(l.a.x, l.b.x, k); e.p.z = lerp(l.a.z, l.b.z, k); e.p.y = lerp(l.a.y, l.b.y, k * k * .8 + k * .2) + l.hi * 4 * k * (1 - k); e.yaw = l.y0 + wrapA(l.y1 - l.y0) * soft(k / .45); e.pph = k; const mid = l.p0 ? 1.35 : 1.05; e.tilt = 30 + (k < .42 ? lerp(l.p0, mid, soft(k / .42)) : lerp(mid, .12, soft((k - .42) / .55))); e.run = .8; if (k < 1) return false; e.leap = null; e.pose = null; e.tilt = undefined; e.pph = undefined; e.v = 0; e.run = 0; e.fade = .45; e.fadeC = 'land'; e.p.y = l.b.y; for (let i = 0; i < 6; i++) puff(e.p.x + rand(-.5, .5), e.p.y + .15, e.p.z + rand(-.5, .5), { s0: .4, s1: 1.3, a: .4, life: .5, c: [.3, .25, .28] }); return true; }''')
# game: creep, sprint, gather, jump
r("if (e.rdy > 0) { crawl(e, dt, clamp(lx * .3, -1, 1), -.9, .15); e.rdy -= dt; e.p.x += rand(-.012, .012);","if (e.rdy > 0) { crawl(e, dt, 0, -1, 0, 2); if (e.rdy < .34) { e.pose = 'gather'; } e.rdy -= dt;")
r("if (!q) { e.jcd = 1; return true; }","if (!q) { e.jcd = 1; e.pose = 'climb'; return true; }")
r("e.p.y < 11 && e.jcd <= 0","e.p.y < 11 && e.jcd <= 0 && e.hunt > 1.5")
r("e.rdy = q === m.p ? .6 : .4;","e.rdy = q === m.p ? .75 : .6; e.hunt = 0;")
r("When one growls and turns its head down, jump aside.","They creep, then they run. When one growls, jump aside.")
r("w.t = rand(.8, 2.6);","w.t = rand(1.6, 4.5);")
r("sp = w.go ? 1.7 : 0;","sp = w.go ? .55 : 0; e.pose = 'climb';")
r("gy = e.p.y < 2.6 ? 1 : e.p.y > 8 ? -.8 : gy * .3; sp = vic ? 5 : 3.8; }","gy = e.p.y < 2.6 ? 1 : e.p.y > 7 ? -1 : gy * .4; const h0 = e.hunt || 0; e.hunt = h0 + dt; sp = e.hunt < 1.1 ? .4 : vic ? 6 : 5; if (h0 < 1.1 && e.hunt >= 1.1 && e.d < 26) sfx.growl(e); } else e.hunt = Math.max(0, (e.hunt || 0) - dt);")
r("e.scr = rand(.5, 1.1);","e.scr = sp > 2 ? rand(.12, .22) : rand(.7, 1.3);")
open('g_film.js','w').write(s)
c=open('ed_church.py').read()
def q(a,b):
    global c; assert c.count(a)==1,(c.count(a),a[:80]); c=c.replace(a,b)
q("CLIP[s][k] = { o, n: POSES[k], stride: 0, loop: true };","CLIP[s][k] = { o, n: POSES[k], stride: 0, loop: !/leap|coil|land/.test(k) };")
q("if (e.pose && !(e.fall > 0)) { a = b = fr(s, e.pose, e.pph ?? T * .4); m = 0; e.lastA = 0; } let ac = 0, w = 0; if (!(e.fall > 0) && !e.held && !e.pose) {",
 "let ac = 0, w = 0, full = 0; if (e.fall > 0 || e.held) e.fade = e.lastF = 0; else { if (e.pose) { [a, b, m] = poseFrames(s, e, T); e.lastA = 0; } if ((e.pose || '') !== (e.pk || '')) { if (e.pk !== undefined && !(e.fade > 0)) { e.fade = e.pose === 'leap' ? .16 : .3; e.fadeC = 0; } e.pk = e.pose || ''; } if (e.fade > 0) { e.fade -= dt; full = soft(e.fade / .3); ac = e.fadeC ? fr(s, e.fadeC, 0) : e.lastF || a; } else { e.lastF = m > .5 ? b : a; if (e.pose === 'climb' && e.dash > .01) { ac = fr(s, 'dash', e.pph); full = e.dash; if (full > .5) e.lastF = ac; } } } if (!full && !(e.fall > 0) && !e.held && !e.pose) {")
q('''r("Tt.array[i + 3] = e.seed;"''','''r("Gx.array[i] = e.aw < .02 ? 0 : e.aw;","Gx.array[i] = full > .004 ? 2 + Math.min(1, full) : e.aw < .02 ? 0 : e.aw;")
r("float u = b > 2 && b < 15 ? iG.x :","float u = iG.x > 1.5 ? iG.x - 2. : b > 2 && b < 15 ? iG.x :")
r("Tt.array[i + 3] = e.seed;"''')
open('ed_church.py','w').write(c)
