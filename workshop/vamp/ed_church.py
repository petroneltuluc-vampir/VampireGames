
s=open('b_city.js').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("const near = (x, z) =>","""const CH = { w: 9, z0: -20, z1: 8, door: { u: 0 } }, inChurch = p => Math.abs(p.x) < CH.w && p.z > CH.z0 && p.z < CH.z1 && p.y < 8.5, inPorch = p => Math.abs(p.x) < 1.75 && p.z >= CH.z1 && p.z < 15.4 && p.y < 4.6; // the church stands in the middle of the city
const chCam = (p, x, y, z) => inChurch(p) || inPorch(p) ? y > 11 || Math.abs(x) > CH.w - .4 && z < 15.4 || z < CH.z0 + .4 || z > CH.z1 - .3 && z < 15.4 && (Math.abs(x) > 1.45 || y > 4.3) : false;
const near = (x, z) =>""")
r("const h = rnd(.5, 1.1);" if "const h = rnd(.5, 1.1);" in s else "h = rnd(.5, 1.1);","h = rnd(.5, 1.1); if (kind === 'church' && Math.abs(x - cx) < 9.3 && z < cz + 15.4 && (i % 4 || Math.abs(x - cx) < 5)) continue;")
r("const w = 7, z0 = cz - 17, z1 = cz + 8, H = 12,","const w = CH.w, z0 = CH.z0, z1 = CH.z1, H = 12,")
i=s.index("    for (const [z, s] of [[z0, -1], [z1, 1]])"); k=s.index("    const T = 3.6, tz = z1 + T;")
s=s[:i]+"""    const D = 1.7, DH = 4.6, seg = [-w, -w / 2, -D, D, w / 2, w], lev = [0, DH, 8, H], shade = { s0: .7, s1: .8 }; // end walls, seen from both sides; the front one has the way in
    for (const [z, s] of [[z0, -1], [z1, 1]]) { for (let i = 0; i < 5; i++) for (let y = 0; y < 3; y++) { if (s > 0 && i === 2 && !y) continue; for (const f of [1, -1]) { const a = cx + (s * f > 0 ? seg[i] : seg[i + 1]), b = cx + (s * f > 0 ? seg[i + 1] : seg[i]); B.quad(v3(a, lev[y], z), v3(b, lev[y], z), v3(b, lev[y + 1], z), v3(a, lev[y + 1], z), 'stone', f > 0 ? { s0: y ? 1 : .6 } : shade); } } for (const f of [1, -1]) B.quad(v3(cx - s * f * w, H, z), v3(cx + s * f * w, H, z), v3(cx, H + 7, z), v3(cx, H + 7, z), 'stone', f > 0 ? {} : shade); }
    // inside: windows, roof, floor, pillars, benches, altar
    const o1 = { s0: .72, s1: .72 }; for (let k = 0; k < 6; k++) { const a = lerp(z0, z1, k / 6), b = lerp(z0, z1, (k + 1) / 6); for (const s of [-1, 1]) { const P = (z, y) => v3(cx + s * w, y, z), [p, q] = s > 0 ? [a, b] : [b, a]; B.quad(P(p, 0), P(q, 0), P(q, 3), P(p, 3), 'stone', { s0: .5, s1: .75 }); B.quad(P(p, 3), P(q, 3), P(q, 8.6), P(p, 8.6), 'stained', { e: .85 }); B.quad(P(p, 8.6), P(q, 8.6), P(q, H), P(p, H), 'stone', o1); if (k !== 4 || s < 0) { const R0 = v3(cx + s * w, H, a), R1 = v3(cx + s * w, H, b), T0 = v3(cx, H + 6.9, a), T1 = v3(cx, H + 6.9, b); s > 0 ? B.quad(R0, R1, T1, T0, 'wood', { s0: .55, s1: .35 }) : B.quad(R1, R0, T0, T1, 'wood', { s0: .55, s1: .35 }); } light(cx + s * (w - 3), (a + b) / 2, 6.5, k % 2 ? '#a060ff' : '#ff5a80', .5); }
      if (k) { B.box(cx, H - .2, a, w * 2, .5, .5, 'wood', { s0: .6, under: 1 }); if (k < 6 && k !== 5) for (const s of [-1, 1]) { B.tube(v3(cx + s * 4.7, 0, a), v3(cx + s * 4.7, H, a), .52, .46, 10, 'stone', { s0: .8, s1: .6 }); B.box(cx + s * 4.7, .35, a, 1.35, .7, 1.35, 'stone', { s0: .75 }); B.box(cx + s * 4.7, H - .7, a, 1.4, .5, 1.4, 'stone', { s0: .6, under: 1 }); round(cx + s * 4.7, a, .68, H); } } }
    fl(cx - w, z0, cx + w, z1 + 7.2, 'cobble', KERB + .025, { s0: .62 }); B.flat(cx - 1.35, z0 + 6, cx + 1.35, z1 + 7, KERB + .05, 'white', { col: hex('#6a101c') }); B.box(cx, KERB + .17, z0 + 2.9, 8, .34, 5, 'stone', { s0: .8 }); slab(cx - 1.9, z0 + 1.6, cx + 1.9, z0 + 3.6, 1.5);
    B.quad(v3(cx - 3.2, 3.6, z0 + .04), v3(cx + 3.2, 3.6, z0 + .04), v3(cx + 3.2, 11.6, z0 + .04), v3(cx - 3.2, 11.6, z0 + .04), 'stained', { e: 1, col: hex('#ff8a80') }); light(cx, z0 + 4, 11, '#ff3548', 1); for (const [x, z] of [[-6.4, -13], [6.4, -13], [-6.4, 3.4], [6.4, 3.4]]) light(cx + x, cz + z, 8, '#ff9440', 1);
    [[-7.7, -8.4, 0], [-7.7, -4.6, .12], [-7.6, -1, -.1], [7.7, -8.6, 0], [7.6, -4.9, -.14], [7.7, 7, .05]].forEach(([x, z, a]) => { const t = { s0: .8, top: 1 }; B.at(cx + x, KERB, cz + z, Math.PI / 2 * Math.sign(-x) + a).box(0, .48, 0, 2.6, .1, .55, 'wood', t).box(0, .85, -.26, 2.6, .7, .08, 'wood', t).box(-1.2, .3, 0, .1, .6, .55, 'wood', t).box(1.2, .3, 0, .1, .6, .55, 'wood', t); B.done(); slab(cx + x - .45, cz + z - 1.35, cx + x + .45, cz + z + 1.35, 1); });
"""+s[k:]
r("for (let y = 0; y < 6; y++) B.box(cx, y * 4 + 2, tz, T * 2, 4, T * 2, 'stone', { s0: y ? .95 : .55, s1: 1 });","for (const s of [-1, 1]) B.box(cx + s * (D + T) / 2, DH / 2, tz, T - D, DH, T * 2, 'stone', { s0: .55, s1: 1 }); B.box(cx, (DH + 8) / 2, tz, T * 2, 8 - DH, T * 2, 'stone', { s0: .95, s1: 1, under: 1 }); for (let y = 2; y < 6; y++) B.box(cx, y * 4 + 2, tz, T * 2, 4, T * 2, 'stone', { s0: .95, s1: 1 });")
i=s.index("    B.quad(v3(cx - 1.5, KERB, tz + T + .03)"); k=s.index("B.quad(v3(cx - 1.6, 7, tz + T + .03)"); s=s[:i]+"    "+s[k:]
r("slab(cx - w - .6, z0, cx + w + .6, z1, H + 2); slab(cx - T, z1, cx + T, tz + T, 26);","slab(cx - w - .6, z0, cx - w + .15, z1, H + 2); slab(cx + w - .15, z0, cx + w + .6, z1, H + 2); slab(cx - w, z0 - .4, cx + w, z0 + .2, H + 2); for (const s of [-1, 1]) { slab(cx + s * D, z1 - .15, cx + s * w, z1 + .2, H + 2); slab(cx + s * D, z1, cx + s * T, tz + T, 26); } collAdd({ x0: cx - w, x1: cx + w, z0, z1, h: H + 2, u: 8.5 }); collAdd(Object.assign(CH.door, { x0: cx - D, x1: cx + D, z0: z1 + .2, z1: tz + T, h: 26, u: 0 }));")
r("{ if (p.y > o.h - .5) continue;","{ if (p.y > o.h - .5 || o.u && p.y < o.u) continue;")
open('b_city.js','w').write(s)

s=open('d_game.js').read()
r("else { die(G.v, e); G.stats.v++;","else if (e.lives > 1) lordBit(e); else { die(G.v, e); G.stats.v++;")
r("m.vy += ((aim - m.p.y) * 2.8 - m.vy)","if (inChurch(m.p)) aim = m.p.z > 3 && Math.abs(m.p.x) < 3 ? 2.4 : 4.6; else if (inPorch(m.p)) aim = 2.4; m.vy += ((aim - m.p.y) * 2.8 - m.vy)")
r("if (hAt(x, z) > y - .25 ||","if (hAt(x, z) > y - .25 || chCam(m.p, x, y, z) ||")
r("if ((e.d || 0) > 120) continue; drawPerson(","if ((e.d || 0) > 120 || e.gone) continue; if (e.wing) { draw('bat', e.p.x, e.p.y, e.p.z, e.yaw, e.wph, 1, e.st === 'dive' ? 1 : 0, 0, 0, e.flash, 0, 3.4, WHITE); blob(e.p.x, floorAt(e.p.x, e.p.z, e.p.y), e.p.z, 3, .5); continue; } drawPerson(")
r("t.s.visible = d < 75 && !e.held &&","t.s.visible = d < 75 && !e.held && !e.gone && !e.wing &&")
r("showRobots(dt); showStory();","showRobots(dt); showChurch(dt); showStory();")
r("if (S.big && G.story && bigHit()) any = 1;","if (S.big && G.story && bigHit()) any = 1; if (G.story && candleHit()) any = 1;")
r("window.__VAMP = { S,","window.__VAMP = { S, CH, CAND, hisDogs, inChurch, floorAt, pushOut,")
open('d_game.js','w').write(s)
s=open('e_robots.js').read()
r("c = e.odd ? VIOLET : e.mine ? MINE : WILD","c = e.odd ? VIOLET : e.mine ? MINE : e.his ? [1, .02, .03] : WILD")
r("if (e.hack) step(e, 0, 0, 0, dt); else wander(e, 1.7, dt); steps(e);","if (e.his) hisDog(e, dt, m); else if (e.hack) step(e, 0, 0, 0, dt); else wander(e, 1.7, dt); steps(e);")
r("  e.mine = 1; e.hack = 0;","  e.mine = 1; e.his = e.hack = 0;")
r("a.tag.s.position.set(","a.tag.s.visible = !inChurch(G.me?.p || camera.position); /* aTagIn */ a.tag.s.position.set(")
open('e_robots.js','w').write(s)
s=open('d_game.js').read()
r("if (d > 2.6 && c < .25 ||","if (e.wing || e.gone || inChurch(e.p) !== inChurch(m.p) || d > 2.6 && c < .25 ||")
open('d_game.js','w').write(s)
# the city is the same at every start: every block has its own dice
s=open('a_core.js').read()
r("const R = mulberry(66613),","let dice = mulberry(66613); const R = () => dice(), seeded = (n, f) => { const o = dice; dice = mulberry(n); try { return f(); } finally { dice = o; } },")
open('a_core.js','w').write(s)
s=open('d_game.js').read()
r("buildEdge(); let n = 0;","seeded(SEED, buildEdge); let n = 0;"); r("buildBlock(i, j);","seeded(SEED + 101 + j * NB + i, () => buildBlock(i, j));")
r("const TOUCHKEY = 0,","const SEED = +(/seed=(\\d+)/.exec(location.hash) || [0, 7400])[1], TOUCHKEY = 0,")
r("location.hash === '#test'","location.hash.startsWith('#test')")
open('d_game.js','w').write(s)
s=open('b_city.js').read(); r(", [7.7, 7, .05]]","]"); open('b_city.js','w').write(s)
s=open('d_game.js').read(); r("&& !v.held && !v.boss) v.e = Math.max","&& !v.held && !v.boss && !v.keep) v.e = Math.max"); open('d_game.js','w').write(s)
# our vampire's head
s=open('c_people.js').read()
r("if (aC > .001) {","if (aC > .001 && aC < 1.5) {")
r("bool cape = vCp > .0005;","bool cape = vCp > .0005 && vCp < 1.5;")
r("if (cape) { diffuseColor =","if (vCp > 3.5) diffuseColor = vec4(vec3(vCp - 4.)*vec3(1.,.96,.98), 1.); else if (cape) { diffuseColor =")
r("+ (P.beard ? P.beard.v.length * SHELLS : 0), pos","+ (P.beard ? P.beard.v.length * SHELLS : 0) + HH, pos")
r("const N = P.n, cp = CAPES[id],","const pre = P.beard ? heroHead(P, Float32Array.from(get(Int16Array, P.pos), x => x / 15000), Float32Array.from(get(Int8Array, P.nor), x => x / 127), get(Uint16Array, P.i0)) : null, HH = pre ? pre.p.length / 3 : 0, N = P.n, cp = CAPES[id],")
r("if (P.beard) growBeard(P.beard, N + (cape ? cape.p.length / 3 : 0), pos, nor, uv, bo, we, ca);","if (P.beard) { const at = M - HH; growBeard(P.beard, N + (cape ? cape.p.length / 3 : 0), pos, nor, uv, bo, we, ca); pos.set(pre.p, at * 3); nor.set(pre.n, at * 3); ca.set(pre.c, at); for (let k = 0; k < HH; k++) { bo[(at + k) * 3] = J.bones.indexOf('Bip01_Head'); we[(at + k) * 3] = 255; } }")
r("const I = Array.from(get(Uint16Array, ix));","let I = Array.from(get(Uint16Array, ix)); if (pre) { for (const t of pre.i) I.push(M - HH + t); }")
r("I.push(M - (SHELLS - k)","I.push(M - HH - (SHELLS - k)")
r('l = B.l[j] * t;','l = B.l[j] * t + .0006;')
r("float hair = tx.a > .985 || tx.a < .45 ? 0. : (1. - tx.a)*2.; if (hair < -vCp*.8) discard; tx.a = 1.; tx.rgb *= .5 - vCp*.75;","""float bz = vB.z, bx = abs(vB.x); vec2 hc = vec2((vB.x + sign(vB.x)*vB.z)*1500., vB.y*170. + bx*60.); float ha = fract(sin(floor(hc.x)*127.1 + floor(hc.y + fract(sin(floor(hc.x)*91.7)*437.5)*3.)*311.7)*43758.5);
        float bt = bz < .034 ? mix(1.69, 1.656, clamp((bz - .012)/.022, 0., 1.)) : bz < .068 ? mix(1.656, 1.6235, (bz - .034)/.034) : bz < .088 ? mix(1.6235, 1.619, (bz - .068)/.02) : mix(1.619, 1.6405, clamp((bz - .088)/.03, 0., 1.)), bb = bz < .06 ? mix(1.594, 1.571, clamp((bz - .03)/.03, 0., 1.)) : mix(1.571, 1.548, clamp((bz - .06)/.04, 0., 1.));
        vec2 lp = vec2(bx/.0265, (vB.y - 1.6155)/.0078); float ed = min(min(bt - vB.y, vB.y - bb)*330., (dot(lp, lp) - 1.)*2.2); if (ed < ha*1.1 - .3 - vCp*.5 || vCp < -.2 && ha < -vCp*.5 - .06) discard; tx = vec4(vec3(.019,.016,.019)*(.5 - vCp*.9)*(.55 + ha*.9), 1.);""")
r("heroHead(P, Float32Array.from(get(Int16Array, P.pos), x => x / 15000),","heroHead(P, heroFace(Float32Array.from(get(Int16Array, P.pos), x => x / 15000), P.n),")
r("pos[j] = x / 15000);","pos[j] = x / 15000); if (pre) heroFace(pos, N);")
open('c_people.js','w').write(s+'\n'+open('g_hero.js').read())

# walls, films
s=open('c_people.js').read()
r("attribute float aC;","attribute float aC; varying vec3 vB;"); r("vCp = aC; vT","vCp = aC; vB = position; vT"); r("varying float vFl, vCp; varying vec3 vT; uniform vec3 uEye","varying float vFl, vCp; varying vec3 vT, vB; uniform vec3 uEye")
r("const pre = P.beard ?","if (P.beard) heroBeard(P, heroFace(Float32Array.from(get(Int16Array, P.pos), x => x / 15000), P.n), get(Uint16Array, P.i0)); const pre = P.beard ?")
open('c_people.js','w').write(s)
s=open('c_people.js').read()
r("rows[s] = o; }","for (const k in POSES) { CLIP[s][k] = { o, n: POSES[k], stride: 0, loop: !/leap|coil|land/.test(k) }; o += POSES[k]; } rows[s] = o; }")
r("    const bt = new THREE.DataTexture(","    for (const k in POSES) poseRows(J, P, J.clips[s].idle, CLIP[s][k], k, F, W, inv, get);\n    const bt = new THREE.DataTexture(")
r("id[0] === 'v' ? 8 : 14","id[0] === 'v' ? 18 : 14")
r("let ac = 0, w = 0; if (!(e.fall > 0) && !e.held) {","let ac = 0, w = 0, full = 0; if (e.fall > 0 || e.held) e.fade = e.lastF = 0; else { if (e.pose) { [a, b, m] = poseFrames(s, e, T); e.lastA = 0; } if ((e.pose || '') !== (e.pk || '')) { if (e.pk !== undefined && !(e.fade > 0)) { e.fade = e.pose === 'leap' ? .16 : .3; e.fadeC = 0; } e.pk = e.pose || ''; } if (e.fade > 0) { e.fade -= dt; full = soft(e.fade / .3); ac = e.fadeC ? fr(s, e.fadeC, 0) : e.lastF || a; } else { e.lastF = m > .5 ? b : a; if (e.pose === 'climb' && e.dash > .01) { ac = fr(s, 'dash', e.pph); full = e.dash; if (full > .5) e.lastF = ac; } } } if (!full && !(e.fall > 0) && !e.held && !e.pose) {")
r("Gx.array[i] = e.aw < .02 ? 0 : e.aw;","Gx.array[i] = full > .004 ? 2 + Math.min(1, full) : e.aw < .02 ? 0 : e.aw;")
r("p.y = max(p.y, .04); }","float wq = iT.w > 5. ? (iT.w > 25. ? iT.w - 30. : iT.w - 10.) : 0.; p.y = max(p.y, .04); float up = max(-cos(wq), 0.); if (iT.w > 5. && iT.w < 25.) { p.z -= q2*(.16 + .05*sin(uT*2.1 + s)); p.x *= 1. + .25*q2; p.x -= sin(wq)*q2*.22; } p.y += up*q2*.42; p.z -= up*t*.24*(1.2 - t*.45); }")
r("float u = b > 2 && b < 15 ? iG.x :","float u = iG.x > 1.5 ? iG.x - 2. : b > 2 && b < 15 ? iG.x :")
r("Tt.array[i + 3] = e.seed;","Tt.array[i + 3] = e.fall > 0 ? e.seed : e.tilt ?? e.seed;")
r("  p *= iG.z; float cy","  if (iT.w > 5.) { float q3 = iT.w > 25. ? iT.w - 30. : iT.w - 10., cq = cos(q3), sq = sin(q3); p.y -= .95; if (iT.w > 25.) { p.yz = vec2(p.y*cq - p.z*sq, p.z*cq + p.y*sq); n.yz = vec2(n.y*cq - n.z*sq, n.z*cq + n.y*sq); } else { p.xy = vec2(p.x*cq - p.y*sq, p.y*cq + p.x*sq); n.xy = vec2(n.x*cq - n.y*sq, n.y*cq + n.x*sq); } p.y += .95; }\n  p *= iG.z; float cy")
open('c_people.js','w').write(s)
s=open('d_game.js').read()
r("  for (const e of [...G.z]) {\n    if (e.stun > 0)","  for (const e of [...G.z]) {\n    if (wallZombie(e, dt, up, P)) { if (e.mem > 0) hunters++; near2 = Math.min(near2, e.d); continue; }\n    if (e.stun > 0)")
r("e.mem = 6; } else e.mem -= dt * (up ? 1.8 : 1);","e.mem = 6; } else e.mem -= dt * (up ? 1.8 : 1); mount(e, dt, up); if (e.wall) continue;")
r("const a = G.z[i].p, b = G.z[j].p,","if (G.z[i].wall || G.z[j].wall || G.z[i].leap || G.z[j].leap) continue; const a = G.z[i].p, b = G.z[j].p,")
r("if (G.z.length < zMax) spawn('z');","if (G.z.length < zMax) { if (Math.random() > .55 || !wallSpawn()) spawn('z'); } else if (zMax && wallN() < 3 && G.z.length < zMax + 3) wallSpawn();")
r("  if (m && G.mode !== 'load') { if (m.bat) draw(","  if (FM) filmShow(dt); else if (m && G.mode !== 'load') { if (m.bat) draw(")
r("for (const e of [...G.z, ...G.h, ...G.v, ...G.dead]) { if ((e.d || 0) > 120","for (const e of FM ? [] : [...G.z, ...G.h, ...G.v, ...G.dead]) { if ((e.d || 0) > 120")
r("blob(e.p.x, e.p.y, e.p.z, 1.25, e.fall ? .4 : .62); }","if (!e.wall) blob(e.p.x, e.leap ? floorAt(e.p.x, e.p.z, 1) : e.p.y, e.p.z, 1.25, e.fall ? .4 : .62); }")
r("t.s.visible = d < 75 &&","t.s.visible = !FM && d < 75 &&")
r("  const c = G.cam, m = G.me;\n  if (G.mode === 'menu'","  const c = G.cam, m = G.me; if (FM) { filmCam(dt); return; }\n  if (G.mode === 'menu'")
r("o = G.me && G.mode !== 'menu' ? G.me.p :","o = FM ? FM.o : G.me && G.mode !== 'menu' ? G.me.p :")
r("else if (G.mode === 'over') { G.overT += dt;","else if (G.mode === 'film') filmStep(dt); else if (G.mode === 'over') { G.overT += dt;")
r("window.__VAMP = { S,","window.__VAMP = { film, filmEnd, FILMS, get FM() { return FM; }, stage, onWall, faceNear, findWall, wallSpawn, wallN, leapTo, S,")
r("const z = nearest(G.z, e.p, 11); if (!up && (e.d < 16","const z = nearest(G.z, e.p, 11, z => !z.wall); if (!up && (e.d < 16")
r("swish: () =>","thud2: e => { play('step', 1, e, .6, .05); play('claw', .25, e, .6, .1); }, scratch: e => play('claw', .3, e, .8, .25), swish: () =>")
open('d_game.js','w').write(s)
s=open('e_robots.js').read()
r("!e.held && e.mem > 0 && e.d < 14 &&","!e.held && !e.wall && !e.leap && e.mem > 0 && e.d < 14 &&")
r("for (const o of [...G.z, ...G.v]) {","for (const o of [...G.z, ...G.v]) { if (o.wall || o.leap) continue;")
r("a.tag.s.visible = !inChurch(","a.tag.s.visible = !FM && !inChurch(")
open('e_robots.js','w').write(s)
s=open('f_story.js').read()
r("if (G.mode !== 'play') return; if (!s.done()) return goalHud(s);","if (G.mode !== 'play') return; if (filmWatch(dt)) return; if (!s.done()) return goalHud(s);")
r("S.told = S.chosen = 0; lastGoal = '';","S.told = S.chosen = 0; S.ft = 0; lastGoal = '';")
r("if (!on || !PL) return; const h = PL.home;","if (!on || !PL) return; if (FM && FM.f.k !== 'father') { showLords(); return; } const h = PL.home;")
open('f_story.js','w').write(s)
s=open('head.html').read()
r('<div class="screen" id="menu">','<div id="film" class="hide"><i id="fVig"></i><i id="fDark"></i><i class="fb"></i><i class="fb b"></i><p id="fTxt" aria-live="polite"></p><b id="fBar"></b><button id="fSkip">Skip</button></div>\n<div class="screen" id="menu">')
r("  .cine > *:not(#radio)","  #film { position:absolute; inset:0; z-index:6; pointer-events:none; } #fVig,#fDark { position:absolute; inset:0; background:radial-gradient(ellipse at 50% 46%,transparent 48%,rgba(6,0,6,.62) 100%); } #fDark { background:#000; opacity:0; } #film .fb { position:absolute; left:0; right:0; top:0; height:calc(9% + var(--st, 0px)); background:#000; animation:fb .5s ease-out; } #film .fb.b { top:auto; bottom:0; height:15%; } @keyframes fb { from { transform:scaleY(0); } } #fTxt { position:absolute; left:16px; right:96px; bottom:calc(max(4.4%,10px) + var(--sb)); margin:0; font-size:1.06rem; font-weight:600; line-height:1.3; text-shadow:0 1px 4px #000; } #fBar { position:absolute; left:0; bottom:0; width:100%; height:3px; background:#ff3a55; transform-origin:0 0; transform:scaleX(0); } #fSkip { position:absolute; right:calc(12px + var(--sr)); bottom:calc(max(3.4%,8px) + var(--sb)); pointer-events:auto; min-height:44px; padding:0 18px; border-radius:22px; border:1px solid rgba(255,255,255,.4); background:rgba(20,12,18,.8); color:#fff; font:inherit; font-weight:700; }\n  .cine > *:not(#radio)")
open('head.html','w').write(s)

# the sword cut
s=open('b_city.js').read()
r("else if (R() < .06 && h > 9) { const n = pick(","else if (R() < .06 && h > 9) { { const g = P(.5, 0, 1); SIGNS.push([g.x ?? g[0], g.z ?? g[2]]); } const n = pick(")
open('b_city.js','w').write(s)
s=open('a_core.js').read(); s+='\nconst SIGNS = [];\n'; open('a_core.js','w').write(s)
s=open('d_game.js').read()
i=s.index("const slash = new THREE.Group()"); j=s.index("\n",s.index("slash.visible = false; scene.add(slash); }"))
s=s[:i]+"""const slashM = new THREE.ShaderMaterial({ uniforms: { h: { value: 0 }, o: { value: 1 } }, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, vertexShader: 'varying vec2 u; void main(){ u = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position, 1.); }',
  fragmentShader: 'varying vec2 u; uniform float h, o; void main(){ float d = h - u.x; if (d < 0.) discard; float tail = exp(-d*2.2), w = sin(clamp(u.x, 0., 1.)*3.1416), e = smoothstep(1. - .85*w - .1, 1., u.y), edge = smoothstep(.8, .97, u.y)*smoothstep(1., .985, u.y), tip = exp(-d*38.)*smoothstep(.1, .5, u.y); vec3 c = vec3(1.,.16,.24)*e*e*1.25*tail + vec3(1.,.92,.95)*(edge*1.5*tail + tip*.9)*min(1., w*2.5); gl_FragColor = vec4(c*o, 1.); }' }); let slashT = 0, slashS = 1;
const slash = new THREE.Group(); { const p = [], uv = [], ix = [], N = 48; for (let k = 0; k <= N; k++) { const u = k / N, a = (u - .5) * 2.7; for (const v of [0, 1]) { const R = lerp(.8, 2.5, v); p.push(Math.sin(a) * R, lerp(-.2, .62, v), Math.cos(a) * R); uv.push(u, v); } if (k < N) ix.push(k * 2, k * 2 + 1, k * 2 + 2, k * 2 + 2, k * 2 + 1, k * 2 + 3); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); const m = new THREE.Mesh(g, slashM); m.frustumCulled = false; slash.add(m); slash.visible = false; scene.add(slash); }"""+s[j:]
i=s.index("  if (slash.visible = !!m"); j=s.index("\n",i)
s=s[:i]+"""  if (slash.visible = !!m && G.mode === 'play' && slashT > 0) { slashT -= dt * 2.7; const q = 1 - Math.max(0, slashT); slash.position.set(m.p.x, m.p.y + 1.2, m.p.z); slash.rotation.set(0, m.yaw, slashS * .3); slash.scale.x = slashS; slashM.uniforms.h.value = 1 - Math.pow(1 - Math.min(1, q * 1.7), 2.2); slashM.uniforms.o.value = clamp((1 - q) * 2.6, 0, 1); }"""+s[j:]
r("slashT = 1; slashS = -slashS;","slashT = 1; slashS = -slashS;")
open('d_game.js','w').write(s)
s=open('head.html').read()
open('head.html','w').write(s)
