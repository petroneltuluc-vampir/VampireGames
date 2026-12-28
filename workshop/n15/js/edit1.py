p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n15/js/canyon.src.js'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# columns with their own shift of the picture, so that it is not stretched where the wall steps back
rep("function column(s, e) { // [to the side, height, height on the picture, light row]\n    const q = look(s, e), R = [], u = along(s, e),","function column(s, e, du) { // [to the side, height, height on the picture, light row, along the picture]; du: a shift of the picture for every row\n    const q = look(s, e), R = [], u0 = along(s, e),")
rep("const v = y + (o - q.W) * .7 + lift(e), d = relief(u, v) * press(y, q.H) * k; R.push([Math.min(o - d, Math.max(lim, q.W + 2)), y, v, l]);","const u = u0 + (du ? (e ? -1 : 1) * du[R.length] : 0), v = y + (o - q.W) * .7 + lift(e), d = du ? relief(u, v) * press(y, q.H) * k : 0; R.push([Math.min(o - d, Math.max(lim, q.W + 2)), y, v, l, u]);")
rep("  // how much room there is up to the wall for something at the height y; W2.e: which side\n","""  const COLS = []; for (let s = 0; s < LOOP; s += 1.5) COLS.push(s);
  const shifts = e => { // how much longer the way along each row is than along the foot of the wall; only the quick changes count
    const n = COLS.length, sg = e ? 1 : -1, B = COLS.map(s => column(s, e)), P = B.map((c, i) => c.map(r => point(COLS[i], sg * r[0]))), D = new Float32Array(n * NR), E = new Float64Array(n), r = 13;
    for (let j = 0; j < NR; j++) { let a = 0; for (let i = 0; i < n; i++) { E[i] = a; const k = (i + 1) % n, h = Math.hypot(P[k][j][0] - P[i][j][0], P[k][j][1] - P[i][j][1]), u = U[e][k ? COLS[k] | 0 : LOOP] - U[e][COLS[i] | 0] || 1.5; a += Math.min(h, 14) - Math.abs(u); }
      const lin = a / n; for (let i = 0; i < n; i++) E[i] -= lin * i; let m = 0; for (let k = -r; k <= r; k++) m += E[(k + n) % n]; for (let i = 0; i < n; i++) { const c = B[i][j]; D[i * NR + j] = (E[i] - m / (2 * r + 1)) * smooth((c[1] - height(COLS[i]) - 5) / 7); m += E[(i + r + 1) % n] - E[(i - r + n) % n]; } }
    return D;
  };
  // how much room there is up to the wall for something at the height y; W2.e: which side
""")
rep("""const L = [], cols = []; for (let s = 0; s < LOOP; s += 1.5) cols.push(s); cols.push(LOOP);
    for (const e of [0, 1]) { const C = cols.map(s => column(s, e)), sg""","""const L = [], cols = [...COLS, LOOP];
    for (const e of [0, 1]) { const D = shifts(e), C = cols.map((s, i) => column(s, e, D.subarray((i % COLS.length) * NR, (i % COLS.length + 1) * NR))), sg""")
rep("(i, j) => { const s = cols[i], [o, y, v, l] = C[i][j], [x, z] = point(s, sg * o), u = i === cols.length - 1 ? along(0, e) + (e ? -1 : 1) * U[e][LOOP] : along(s, e);","(i, j) => { const s = cols[i], [o, y, v, l, a] = C[i][j], [x, z] = point(s, sg * o), u = i === cols.length - 1 ? a + (e ? -1 : 1) * U[e][LOOP] : a;")
# towers: the seam of the picture looks away from the road
rep("half = Math.PI * r * .9; L.push(","round_ = TAU * r * .9, back = Math.atan2(...(p => [p[1] - cz, p[0] - cx])(point(s, w * 1.3))); L.push(")
rep("const a = i / (n - 1) * TAU, u = q * 13 + Math.abs(i / (n - 1) * 2 - 1) * half, t = j / (m - 1),","const f = i / (n - 1), a = back + f * TAU, u = q * 13 + f * round_, t = j / (m - 1), seam = smooth(Math.min(f, 1 - f) * 7),")
rep("relief(u, y + q * 7) * .17 * (t > .9 ? 0 : 1)","relief(u, y + q * 7) * .17 * seam * (t > .9 ? 0 : 1)")
# lighter, more cream than red
rep("const w = y + 2.6 * (noise(u / 38 + seed * 9, seed) - .5) * 2, b = noise(w / 7.5, 41), c = noise(w / 2.6 + 9, 57), k = lerp(.88, 1.1, b) * lerp(.95, 1.05, c), red = smooth((noise(w / 11 + 5, 83) - .5) * 4)","const w = y + 2.6 * (noise(u / 38 + seed * 9, seed) - .5) * 2, b = noise(w / 7.5, 41), c = noise(w / 2.6 + 9, 57), k = lerp(1, 1.24, b) * lerp(.95, 1.05, c), red = smooth((noise(w / 11 + 5, 83) - .5) * 4)")
open(p,'w').write(s)
# the floor: finer tracks, fewer painted stones
p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n15/py/floor.py'; s=open(p).read()
rep("p=np.exp(-(dw/.24)**4)*m; trk=np.maximum(trk,p); h+=-.05*p+.022*m*np.exp(-((np.abs(dw)-.34)/.09)**2); h+=.009*p*np.sign(np.sin(X*2*np.pi*round(LX/.24)/LX+np.abs(dw)*9))","p=np.exp(-(dw/.17)**4)*m*(.45+.55*ss(.3,.6,noise(5,30,33,2))); trk=np.maximum(trk,p); h+=-.026*p+.012*m*np.exp(-((np.abs(dw)-.25)/.07)**2); h+=.0034*p*np.sin(X*2*np.pi*round(LX/.21)/LX+np.abs(dw)*11)")
rep("sand=mixc(sand,hx('#c39c72'),trk*.62)","sand=mixc(sand,hx('#cfab80'),trk*.5)")
rep("put(900,.09,.2,","put(620,.09,.17,"); rep("put(130,.2,.46,","put(34,.17,.26,"); rep("put(300,.09,.2,lambda q:1); put(26,.2,.42,lambda q:1)","put(210,.09,.17,lambda q:1); put(10,.17,.25,lambda q:1)")
rep("shade*1.15,0,.62)*1)","shade*.9,0,.42)*1)"); rep("hx('#8a5f45'),np.clip(crack,0,1)*.8)","hx('#9a7153'),np.clip(crack,0,1)*.6)")
open(p,'w').write(s)
