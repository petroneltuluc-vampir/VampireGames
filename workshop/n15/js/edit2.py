p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n15/js/canyon.src.js'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("  const round = (s, len, k) =>","""  // the walls follow the floor in one smooth line, also where the floor falls off a cliff
  const HW = new Float32Array(LOOP); { const M = new Float32Array(LOOP), r = 9; for (let i = 0; i < LOOP; i++) { let m = -99; for (let k = -7; k <= 7; k++) m = Math.max(m, HA[(i + k + LOOP) % LOOP]); M[i] = m; } for (let i = 0; i < LOOP; i++) { let a = 0, b = 0; for (let k = -r * 2; k <= r * 2; k++) { const w = Math.exp(-k * k / (r * r)); a += w * M[(i + k + LOOP) % LOOP]; b += w; } HW[i] = Math.max(a / b, HA[i]); } }
  const round = (s, len, k) =>""")
rep("const b = clamp(inBasin(s), 0, 1), H = height(s),","const b = clamp(inBasin(s), 0, 1), H = at(HW, s),")
rep("y0 = Math.min(q.H, height(s - 3), height(s + 3)) - 2.6","y0 = Math.min(height(s), height(s - 3), height(s + 3)) - 2.6")
rep("const wallAt = (s, e, y) => { const H = height(s), W = wide(s, e);","const wallAt = (s, e, y) => { const H = at(HW, s), W = wide(s, e);")
rep("smooth((c[1] - height(COLS[i]) - 5) / 7)","smooth((c[1] - at(HW, COLS[i]) - 5) / 7)")
open(p,'w').write(s)
