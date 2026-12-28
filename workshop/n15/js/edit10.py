import re
p='canyon.src.js'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
# a steeper end of the tables: at normal speed a vehicle clears a gorge
sub("+ 3.9 * r * clamp(1 - (g + .5) / 25, 0, 1); }; // it rises towards the gorges: from there vehicles jump","+ 4.7 * r * clamp(1 - (g + .5) / 25, 0, 1) ** 1.25; }; // it rises towards the gorges: from there vehicles jump")
# whoever is far below the top of a table is not on it
sub("function floorAt(x, z, y) { let g = ground(x, z);","function floorAt(x, z, y) { let g = ground(x, z); if (y < g - 1.2 && LOC.d < 0) g = low(x, z); // whoever is far below the top of a table is not on it\n   ")
sub("if (d > 8 || TOP[i] < y - .6 || d < -6) return null;","if (d > 8 || TOP[i] < y - .4 || d < -6) return null;")
a=t.index("  function keep(p, m) { const { d, u, i, nx, nz } = loc(p.x, p.z); if (d > 9"); b=t.index("\n",a)
t=t[:a]+"""  // the camera stays in the open. from: the vehicle. The wall that stands between the two pushes the camera back, and up a little
  function keep(p, m, from) {
    if (from) for (let pass = 0; pass < 2; pass++) { let hit = false; for (let k = 1; k <= 9; k++) { const f = k / 9, x = lerp(from.x, p.x, f), y = lerp(from.y, p.y, f), z = lerp(from.z, p.z, f), { d, u, i, nx, nz } = loc(x, z), b = m + Math.max(0, stick(u, y, i)); if (d >= b || TOP[i] < y - .8) continue; const out = b - d - ((p.x - x) * nx + (p.z - z) * nz); if (out > .01) { p.x += nx * out; p.z += nz * out; p.y += Math.min(2.5, out * .25); hit = true; } break; } if (!hit) break; }
    const { d, u, i, nx, nz } = loc(p.x, p.z); if (d > 9 || TOP[i] < p.y - .8 || d < -8) return; const k = m - d + Math.max(0, stick(u, p.y, i)); if (k > 0) { p.x += nx * k; p.z += nz * k; }
  }"""+t[b:]
sub("{ name: 'wall', flip: false }), box((n - 1) * STEP","{ name: 'cliff', flip: false }), box((n - 1) * STEP")
sub("roads: ROADS, high,","roads: ROADS, high, orange: true,")
open(p,'w').write(t)
p='../py/bake.py'; t=open(p).read(); sub("hc=np.array([[.42,.10,1.],[.05,.25,1.]])","hc=np.array([[.42,.10,1.],[.05,.25,1.],[1.,.36,.05]])"); open(p,'w').write(t); print('ok')
