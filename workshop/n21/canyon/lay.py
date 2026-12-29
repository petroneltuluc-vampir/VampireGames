# writes the new canyon source: the old one with 990 m more
import pickle,numpy as np,re
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'
best,B=pickle.load(open('line.pkl','rb')); b=best[0]; ang=b[6].copy(); print('start',b[4][0],b[5][0],'sum',ang.sum()); ang[-1]+=2*np.pi-ang.sum()
bends=[]
for (pieces,q),a in zip(B,ang):
    for p in pieces: bends.append([float(p[0]),float(p[1]),round(a/len(pieces),5)])
bends[-1][2]=round(bends[-1][2]+2*np.pi-sum(t[2] for t in bends),5); f=lambda v:('%g'%round(v,5)).replace('0.','.',1) if abs(v)<1 else '%g'%round(v,5)
s=open(S+'n15/js/canyon.src.js',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    if s.count(a)!=n: raise SystemExit('NOT %d times: %s'%(s.count(a),a[:120]))
    s=s.replace(a,b)
L1,L2,L3=370,280,340; sh=lambda q:0 if q<456 else L1 if q<=1344 else L1+L2 if q<=1668 else L1+L2+L3
def lst(name):
    m=re.search(r'const '+name+r' = (\[\[.*?\]\]);',s); return m.group(0),eval(m.group(1))
def show(L): return '['+', '.join('['+', '.join(f(v) for v in q)+']' for q in L)+']'
# ---- bends
t,_=lst('BENDS'); rep(t,'const BENDS = '+show(bends)+';')
# ---- height
t,H=lst('HEIGHT')
def her(P,q):
    for p,r in zip(P,P[1:]):
        if p[0]<=q<=r[0] and p[0]<r[0]:
            L=r[0]-p[0]; u=(q-p[0])/L; h=(2*u**3-3*u*u+1)*p[1]+(u**3-2*u*u+u)*L*p[2]+(3*u*u-2*u**3)*r[1]+(u**3-u*u)*L*r[2]
            d=((6*u*u-6*u)*p[1]+(3*u*u-4*u+1)*L*p[2]+(6*u-6*u*u)*r[1]+(3*u*u-2*u)*L*r[2])/L; return h,d
h0,d0=her(H,456); N=[]
for q in H: N.append([q[0]+sh(q[0]),q[1],q[2]])
N=[q for q in N if not(q[0] in(1714,2318))]
N+=[[456,h0,d0],[500,-4.6,-.02],[545,-3.2,.08],[600,2.2,.09],[650,4.8,.02],[705,3.6,-.06],[765,-.6,-.06],[826,h0,d0],                  # the slot and the first fork
    [1714,6.6,-.08],[1731,6.9,.1],[1752,10.1,.17],[1775,14.4,.17],[1775,2.6,-.05],[1812,.8,-.05],[1866,-.6,0],[1910,2,.09],[1960,6.4,.06],[1994,6.6,-.08],  # the new cliff and its basin
    [2318,11.6,.06],[2350,12.8,.01],[2405,10,-.08],[2465,5.6,-.05],[2515,5.4,.05],[2560,8.4,.05],[2610,10.2,.03],[2658,11.6,.06]]  # the second fork, two humps
N.sort(key=lambda q:q[0]); i=[k for k,q in enumerate(N) if q[0]==1775]; assert N[i[0]][1]>N[i[1]][1]
for c in (345,1447,2703): k=[k for k,q in enumerate(N) if q[0]==c]; assert len(k)==2 and N[k[0]][1]>N[k[1]][1],(c,k)
rep(t,'const HEIGHT = '+show([[q[0],round(q[1],3),round(q[2],4)] for q in N])+';')
# ---- width
t,Wd=lst('WIDTH'); W=[[q[0]+sh(q[0]),q[1],q[2]] for q in Wd if q[0]!=490]
W+=[[484,11.5,12],[512,9.4,9.6],[540,9.2,9.4],[566,11,11],[600,12.3,12.3],[800,12.3,12.3],[860,15.5,15],
    [1740,13.4,13.4],[1775,13.8,13.8],[1783,17,17],[1810,29,27],[1842,31,29],[1872,26,25],[1898,15,14.5],[1930,13,13],[1965,13.5,13.5],[1994,13.5,13.5],
    [2310,12.8,12.8],[2350,12.3,12.3],[2535,12.3,12.3],[2580,14.5,14.5],[2620,15,14.5],[2658,13.6,13.6]]
W=sorted((q for q in W if q[0]!=2318),key=lambda q:q[0]); assert len({q[0] for q in W})==len(W),[q[0] for q in W]; rep(t,'const WIDTH = '+show(W)+';')
# ---- the short lists
rep('LOOP = 1980, LIPS = [345, 1077, 1713];','LOOP = 2970, LIPS = [345, 1447, 1775, 2703];')
rep('const CAVE = [882, 946];',"""const CAVE = [1252, 1316];
// Two forks: an island of rock stands in the bend. The wide way leads around it, the narrow way behind it is shorter. s: where the narrow way leaves, is furthest away, comes back and meets the wide one; g: on which side it runs
const FORKS = [{ s: [560, 655, 737, 832], g: 1 }, { s: [2306, 2401, 2483, 2578], g: -1 }], AWAY = 34.5, SLIM = 6.6, ROAD = 12; // metres: how far away, half the width of the narrow way, and of the wide way on this side
const side = (F, s) => AWAY * smooth((s - F.s[0]) / (F.s[1] - F.s[0])) * smooth((F.s[3] - s) / (F.s[3] - F.s[2]));
for (const F of FORKS) { const there = s => side(F, s) - SLIM > ROAD; F.a = F.s[0]; while (!there(F.a)) F.a += .05; F.b = F.s[3]; while (!there(F.b)) F.b -= .05; } // where the island begins and ends""")
t=re.search(r'const ARCHES = \[(.*?)\];',s).group(0); A=[(66,10,15.5,5.2,13),(528,7,15.5,4.6,11),(696,12,21,6,15),(612+L1,8,14,4,12),(762+L1,13,17,6.5,15),(1206+L1,11,18.5,5.5,15),(1318+L1,8,16,4.2,13),(1950,12,17,6,14),(1478+L1+L2,9,14.5,5,14),(2442,9,21,5,13),(1866+990,14,23,7.5,17)]
rep(t,'const ARCHES = ['+', '.join('{ s: %g, d: %g, h: %g, th: %g, e: %g }'%q for q in A)+'];')
t=re.search(r'const GATES = \[(.*?)\];',s).group(0); rep(t,'const GATES = [152, 233, 455, 545, 846, 932, 1091, 1178, 1326, 1551, 1716, 1892, 1985, 2096, 2254, 2594, 2673, 2830, 2942];')
t,T=lst('TOWERS'); T=[[q[0]+sh(q[0]),*q[1:]] for q in T]+[[1806,21,4.6,27],[1836,-22.5,5.4,35],[1866,19,3.8,21]]; rep(t,'const TOWERS = '+show(T)+';')
rep("X[i] += -7 - x * i / n; Z[i] += -300 - z * i / n;","X[i] += %g - x * i / n; Z[i] += %g - z * i / n;"%(round(b[4][0]),round(b[5][0])))
rep("for (let i = 1186; i < 1344; i++) { const f = s => { const t = (s - 1196) / 138; return t <= 0 || t >= 1 ? 0 : 1.35 * smooth(t * 6) * smooth((1 - t) * 6) * Math.sin(t * TAU * 2.75); }; HA[i] += f(i); HB[i] += f(i + 1); } // three humps",
    "for (const [a, l, n, up] of [[1566, 138, 2.75, 1.35], [2562, 90, 2, 1.1]]) for (let i = a - 10; i < a + l + 10; i++) { const f = s => { const t = (s - a) / l; return t <= 0 || t >= 1 ? 0 : up * smooth(t * 6) * smooth((1 - t) * 6) * Math.sin(t * TAU * n); }; HA[i] += f(i); HB[i] += f(i + 1); } // three humps, and two")
rep("smooth(Math.min(Math.abs(i - 882), Math.abs(i - 946), 30) / 30);","smooth(Math.min(Math.abs(i - CAVE[0]), Math.abs(i - CAVE[1]), 30) / 30);\n  for (const F of FORKS) for (let i = F.s[0]; i < F.s[3]; i++) { const A = WT[F.g > 0 ? 1 : 0], b = side(F, i) + SLIM, d = A[i] - b; A[i] = (A[i] + b + Math.sqrt(d * d + 6)) / 2; } // in a fork the wall makes room for the narrow way")
rep("const G = 8, GO = -480, GN = 121, near","const G = 8, GO = -560, GN = 141, near")
rep("return smooth((s - 356) / 20) * smooth((478 - s) / 24) + smooth((s - 1726) / 26) + smooth((44 - s) / 22) + .5 * smooth((s - 1120) / 30) * smooth((1345 - s) / 30); };",
    "return smooth((s - 356) / 20) * smooth((478 - s) / 24) + smooth((s - 1786) / 20) * smooth((1916 - s) / 24) + smooth((s - 2716) / 26) + smooth((44 - s) / 22) + .5 * smooth((s - 1490) / 30) * smooth((1715 - s) / 30); };")
rep("else if (s > 1074 && s < 1110) F.push","else if (s > 1444 && s < 1480) F.push")
rep("for (const [s, k] of [[345, 1], [1077, 1], [1713, 1]]) {","for (const s of LIPS) {")
rep("add(1080.5 + R() * 4, w, floor(1081, w) - .3,","add(1450.5 + R() * 4, w, floor(1451, w) - .3,")
rep("s > 1190 && s < 1340 && w < 8 ||","s > 1560 && s < 1710 && w < 8 || s > 2556 && s < 2658 && w < 8 || W < 11 || fork(s) && (e === 1) === (FORKS.find(F => s < F.s[3] + 8).g > 0) ||")
rep("const d = [27, 15, 29][k], t = d / 38;","const d = [27, 15, 27, 29][k], t = d / 38;")
# ---- the walls of rock in the forks
rep("  // ---------------- the walls. U:","""  // ---------------- the islands of rock in the forks. How far (s, w) is from them (less than 0: inside), and in FIN: which way leads out, along the course and to the side
  const bow = (F, s) => { const x = Math.min(s - F.a, F.b - s); return x <= 0 ? 0 : 1.2 * Math.exp(-x / 9) * Math.sqrt(Math.min(1, x / 1.5)); }; // both ends are a little rounder
  const edge = (F, s, far) => far ? side(F, s) - SLIM + bow(F, s) : ROAD - bow(F, s), FIN = { s: 0, w: 0 };
  function finGap(s, w) {
    for (const F of FORKS) {
      if (s < F.a - 25 || s > F.b + 25) continue; const v = w * F.g, m = Math.max(.35, 1 - K[s | 0] * w);
      if (s <= F.a || s >= F.b) { const a = (s <= F.a ? s - F.a : s - F.b) * m, b = v - ROAD, l = Math.hypot(a, b) || 1; FIN.s = a / l; FIN.w = b / l * F.g; return l; }
      const p = edge(F, s, 0), q = edge(F, s, 1), far = v > (p + q) / 2, d = clamp((edge(F, s + .5, far) - edge(F, s - .5, far)) / m, -2.4, 2.4), l = Math.hypot(1, d); FIN.s = (far ? -d : d) / l; FIN.w = (far ? 1 : -1) / l * F.g; return (far ? v - q : p - v) / l;
    } return 99;
  }
  const fork = s => FORKS.some(F => s > F.s[0] - 8 && s < F.s[3] + 8);
  // ---------------- the walls. U:""")
rep("if (Math.abs(w) > wallAt(s, w < 0 ? 0 : 1, y)) return true;\n","if (Math.abs(w) > wallAt(s, w < 0 ? 0 : 1, y) || finGap(s, w) < 0) return true;\n")
rep("const e = w < 0 ? 0 : 1, sg = e ? 1 : -1, k = Math.abs(w) - wallAt(s, e, y) + r; if (k <= 0) return null;","""const g = r - finGap(s, w); if (g > 0) { const a = FIN.s, b = FIN.w; PUSH.nx = a * tx - b * tz; PUSH.nz = a * tz + b * tx; PUSH.k = g; return PUSH; }
    const e = w < 0 ? 0 : 1, sg = e ? 1 : -1, k = Math.abs(w) - wallAt(s, e, y) + r; if (k <= 0) return null;""")
rep("p.x += sg * TZ[i] * k; p.z -= sg * TX[i] * k; }\n  }","p.x += sg * TZ[i] * k; p.z -= sg * TX[i] * k; }\n    const g = m + .4 - finGap(s, w); if (g > 0) { const i = Math.round(s) % LOOP; p.x += (FIN.s * TX[i] - FIN.w * TZ[i]) * g; p.z += (FIN.s * TZ[i] + FIN.w * TX[i]) * g; }\n  }")
rep("return far ? -9 : wallAt(s, w < 0 ? 0 : 1, floor(s, w) + 2) - Math.abs(w); };","return far ? -9 : Math.min(finGap(s, w), wallAt(s, w < 0 ? 0 : 1, floor(s, w) + 2) - Math.abs(w)); };")
rep("    // the cave: down the front,","""    // the islands of rock in the forks: around once, and up to a narrow top
    FORKS.forEach((F, q) => { const O = [], N = 1600, seed = 23 + q * 71, far = F.g > 0 ? 1 : 0; for (let k = 0; k <= N; k++) { const back = k > N / 2, x = back ? 2 - 2 * k / N : 2 * k / N, s = lerp(F.a, F.b, (1 - Math.cos(x * Math.PI)) * .12 + x * .76); O.push([s, F.g * edge(F, s, back ? 1 - far : far), back ? -1 : 1]); }
      const A = [0]; for (let k = 1; k <= N; k++) { const p = point(O[k - 1][0], O[k - 1][1]), r = point(O[k][0], O[k][1]); A.push(A[k - 1] + Math.hypot(p[0] - r[0], p[1] - r[1])); } const len = A[N], n = Math.round(len / 1.6) + 1, m = 25, E = []; for (let i = 0, k = 0; i < n; i++) { const a = len * i / (n - 1); while (k < N && A[k + 1] <= a + 1e-6) k++; E.push([k, a]); }
      L.push(sheet(n, m, 'rock', (i, j) => { const [k, a] = E[i], [s, w, g] = O[i === n - 1 ? 0 : k], mid = F.g * (edge(F, s, 0) + edge(F, s, 1)) / 2, half = Math.abs(w - mid), H = at(HW, s), t = j / (m - 1), up = Math.min(1, t / .86), end = t > .86 ? (t - .86) / .14 : 0, top = H + 37 + 5 * noise(s / 21 + seed, 3), led = H + 11 + 5 * noise(s / 17, seed), y0 = height(s) - 2.6, y = lerp(y0, top, up) + 2.6 * Math.sin(end * 1.57), u = a + seed, v = y + 11;
        const seam = smooth(Math.min(a, len - a) / 7), thick = smooth(half / 5), r = relief(u, v) * press(y, H) * .6 * seam * thick * (1 - end) + 1.1 * (1 - up) ** 5 - (1.2 * smooth((y - led) / 1.6) + 1.2 * up) * thick, o = Math.max(half * .6, half + r * smooth(half / 1.4)) * (end ? .06 + .94 * Math.sqrt(Math.max(0, 1 - end * end)) : 1), tip = Math.min(s - F.a, F.b - s), [x, z] = point(s + (s < (F.a + F.b) / 2 ? 1 : -1) * Math.exp(-tip / 5) * (1.6 * up + 2.2 * smooth((y - led) / 1.6) - 1.2 * (1 - up) ** 5), mid + g * o);
        return { p: [x, y, z], t: [u, v], c: tint(y, u, y - y0 - 2.6), at: s }; }, { name: 'tower', flip: true, box: box(430, 58) })); });
    // the cave: down the front,""")
# ---- crystals, stones, bushes
rep("    for (let k = 0; k < 9; k++) { const w = lerp(-11, 11,","""    for (const F of FORKS) for (let k = 0; k < 34; k++) { // around the islands in the forks: they show the fork from far away
      const tip = k < 16, s = tip ? k < 10 ? F.a - .3 + R() * 5 : F.b + .3 - R() * 5 : lerp(F.a + 6, F.b - 6, R()), far = R() < .5 ? 0 : 1, w = F.g * edge(F, clamp(s, F.a + .05, F.b - .05), far); finGap(clamp(s, F.a + .1, F.b - .1), w + F.g * (far ? .1 : -.1)); const o = .1 + R() * .5, a = s + FIN.s * o, b = w + FIN.w * o, p = point(a, b), q = point(a + FIN.s, b + FIN.w);
      L.push({ x: p[0], y: floor(a, b) - .35, z: p[1], size: (tip ? 1.7 : 1.1) * (.7 + R() * .9), yaw: Math.atan2(q[0] - p[0], q[1] - p[1]), tilt: .3 + R() * .35, hue: R() < .12 ? 0 : 1, s: a, w: b }); }
    for (let k = 0; k < 9; k++) { const w = lerp(-11, 11,""")
rep("if (nearLip(s, -3, 1)) continue; const p = point(s, e ? w : -w); L.push([p[0], p[1], z, R(), s, e ? w : -w]); }\n    return L;","if (nearLip(s, -3, 1) || finGap(s, e ? w : -w) < .2) continue; const p = point(s, e ? w : -w); L.push([p[0], p[1], z, R(), s, e ? w : -w]); }\n    for (const F of FORKS) for (let s = F.a; s < F.b; s += .13) { const far = R() < .5 ? 0 : 1, pile = round(s, 11, 93 + far); if (R() > .1 + 1.2 * pile * pile) continue; const t = R(), w = F.g * (edge(F, s, far) + (far ? 1 : -1) * (2.6 * t * t - .2)), z = .1 + .38 * R() ** 2.2 + (t < .4 ? .5 * R() ** 3 : 0), p = point(s, w); L.push([p[0], p[1], z, R(), s, w]); } // and at the foot of the islands\n    return L;")
rep("const w = W - .3 - (W - 8.4) * R() ** 1.8, v = e ? w : -w, p = point(s, v);","const w = W - .3 - (W - 8.4) * R() ** 1.8, v = e ? w : -w, p = point(s, v); if (finGap(s, v) < .8 || w < W - 1.6 && fork(s) && (e === 1) === (FORKS.find(F => s < F.s[3] + 8).g > 0)) continue;")
# ---- the short ways, metre by metre
rep("  const high = LIPS.map(","""  const cuts = FORKS.map(F => { const [a, , , d] = F.s, P = [], raw = []; for (let s = a; s <= d; s += .25) raw.push(point(s, F.g * side(F, s))); const A = [0]; for (let k = 1; k < raw.length; k++) A.push(A[k - 1] + Math.hypot(raw[k][0] - raw[k - 1][0], raw[k][1] - raw[k - 1][1])); const n = Math.round(A[A.length - 1]); for (let i = 0, k = 0; i <= n; i++) { const q = A[A.length - 1] * i / n; while (k < raw.length - 2 && A[k + 1] < q) k++; const t = (q - A[k]) / (A[k + 1] - A[k]); P.push([lerp(raw[k][0], raw[k + 1][0], t), lerp(raw[k][1], raw[k + 1][1], t)]); } return { a, b: d, P, n }; });
  const high = LIPS.map(""")
rep("return { free, lightMax: .8,","return { free, cuts, forks: FORKS, side, finGap, lightMax: .8,")
rep("const n = Math.round(clamp(a / Math.max(.35, 1 - K[i] * w), -9, 9)); if (!n) break;","const q = clamp(a / Math.max(.35, 1 - K[i] * w), -9, 9), n = Math.abs(q) < .501 ? 0 : Math.round(q); if (!n) break;")
open('canyon.src.js','w',encoding='utf-8').write(s); print('written',len(s))
import base64
D=np.load(S+'n15/py/wall.npz')['D'].astype(np.float32); Hh,Ww=D.shape; q=D.reshape(96,Hh//96,128,Ww//128).mean((1,3)); b8=np.clip((q+6)/9.9*255,0,255).round().astype(np.uint8)
assert s.count('@RELIEF@')==1; open('/home/user/wizard-repo/racing/canyon.js','w',encoding='utf-8').write(s.replace('@RELIEF@',base64.b64encode(b8.tobytes()).decode())); print('canyon.js written')
