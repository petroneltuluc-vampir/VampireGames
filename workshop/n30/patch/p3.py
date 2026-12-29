# the cliffs of the race canyon, from below: a wall like the others (before, a vehicle flew into it and was set back in every fourth step). Of cliff, island and side wall the nearest one counts
C='/home/user/vampiregames/racing/canyon.js'; c=open(C).read()
a=c.index("    const { s, w, far } = loc(x, z); if (far) return null; const i = Math.round(s) % LOOP, tx = TX[i], tz = TZ[i];"); b=c.index("    const d = clamp((wallAt(s + 2.5, e, y)",a)
c=c[:a]+"""    const { s, w, far } = loc(x, z); if (far) return null; const i = Math.round(s) % LOOP, tx = TX[i], tz = TZ[i], e = w < 0 ? 0 : 1, sg = e ? 1 : -1;
    const k = Math.abs(w) - wallAt(s, e, y) + r, g = r - finGap(s, w); let l0 = 0; // how deep it is in the side wall, in an island, in a cliff that it meets from below. The deepest counts
    for (const c of LIPS) if (s < c + r && s > c - 9 && y < floor(Math.min(s, c - .01), w) - .6) l0 = c - s + r;
    if (l0 > 0 && l0 >= k && l0 >= g) { PUSH.nx = tx; PUSH.nz = tz; PUSH.k = l0; return PUSH; }
    if (g > 0 && g >= k) { const a = FIN.s, b = FIN.w; PUSH.nx = a * tx - b * tz; PUSH.nz = a * tz + b * tx; PUSH.k = g; return PUSH; }
    if (k <= 0) return null;
"""+c[b:]
open(C,'w').write(c); print('ok')
