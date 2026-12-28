p='canyon.src.js'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
sub("for (const q of SPANS) { const n = 27, m = 21, seed = q.k * 3.7 + 1, ends = q.k < 2; // flat above, round below. The ends dive into the tables",
    "for (const q of SPANS) { const n = 27, m = 21, seed = q.k * 3.7 + 1; // flat above, round below. Where an end lies on a table, it goes down into the sand; the far ends of the two arches are in the outer wall")
sub("out = ends ? 1 - smooth((Math.min(a, q.l - a) - 4) / 5) : 0, th = spanTh(q, a), y1 = spanTop(q, a) - out * .7, f = j / (m - 1) * TAU - Math.PI / 2,",
    "out = 1 - smooth(((q.k < 2 ? Math.min(a, q.l - a) : a) - 4) / 5), th = spanTh(q, a), y0 = spanTop(q, a), f = j / (m - 1) * TAU - Math.PI / 2,")
sub("bump = relief(u, y1 + j * 1.1) * .16;","bump = relief(u, y0 + (j < m - 1 ? j : 0) * 1.1) * .16;")
sub("const o = pw(cs, .55) * (wide + (sn < .5 ? bump : 0)), y = sn > 0","const o = pw(cs, .55) * (wide + (sn < .5 ? bump : 0)), x = q.ax + q.tx * a - q.tz * o, z = q.az + q.tz * a + q.tx * o, y1 = lerp(y0, Math.min(y0, top(x, z)) - 1.1, out), y = sn > 0")
sub("return { p: [q.ax + q.tx * a - q.tz * o, y, q.az + q.tz * a + q.tx * o], o, y, u }; };","return { p: [x, y, z], o, y, u }; };")
open(p,'w').write(t); print('ok')
