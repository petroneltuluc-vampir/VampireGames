p='canyon.src.js'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
sub("  const PUSH = { nx: 0, nz: 0, k: 0 };\n  function wall(x, z, y, r) { const { d, u, i, nx, nz } = loc(x, z); if (d > 8 || TOP[i] < y - .4 || d < -6) return null;",
"""  const crest = (x, z, d, i, ring) => d < 0 && !rings[ring].outer ? top(x, z) : TOP[i], PUSH = { nx: 0, nz: 0, k: 0 }; // how high the rock is here: on a table the ground itself, beside it the edge
  function wall(x, z, y, r) { const { d, u, i, nx, nz, ring } = loc(x, z); if (d > 8 || d < -6 || crest(x, z, d, i, ring) < y - .4) return null;""")
sub("{ d, u, i, nx, nz } = loc(x, z), b = m + Math.max(0, stick(u, y, i)); if (d >= b || TOP[i] < y - .8) continue;","{ d, u, i, nx, nz, ring } = loc(x, z), b = m + Math.max(0, stick(u, y, i)); if (d >= b || crest(x, z, d, i, ring) < y - .8) continue;")
sub("    const { d, u, i, nx, nz } = loc(p.x, p.z); if (d > 9 || TOP[i] < p.y - .8 || d < -8) return;","    const { d, u, i, nx, nz, ring } = loc(p.x, p.z); if (d > 9 || d < -8 || crest(p.x, p.z, d, i, ring) < p.y - .8) return;")
open(p,'w').write(t); print('ok')
