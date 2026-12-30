import json, math, sys
from plan import *
def build(gr, gl, open_, back, m1=9.5, m2=8.5, h=6.4):
    at2 = at; ra, rb = at(gr, h), at(gr, -h); la, lb = at(gl, h), at(gl, -h)
    tr, tl = T(gr), T(gl)
    # the main wall leaves each gate at a right angle to the road for a while
    r_in, r_out = (ra, rb) if ra[0] < rb[0] else (rb, ra); l_in, l_out = (la, lb) if la[0] > lb[0] else (lb, la)
    nr = (-tr[1], tr[0]) if ra[0] < rb[0] else (tr[1], -tr[0]); nl = (-tl[1], tl[0]) if la[0] > lb[0] else (tl[1], -tl[0])
    west = [(-405, 6), (-340, 4), (l_out[0] - nl[0] * 20, l_out[1] - nl[1] * 20), l_out]; mid = [l_in, (l_in[0] + nl[0] * 24, l_in[1] + nl[1] * 24), (-190, -6), (-80, 6), (0, 9), (80, 6), (190, -8), (r_in[0] + nr[0] * 24, r_in[1] + nr[1] * 24), r_in]; east = [r_out, (r_out[0] - nr[0] * 24, r_out[1] - nr[1] * 24), (405, -20)]
    def wing(s, e, L, m): k = max(2, round(abs(L) / 6)); return [at(s + L * i / k, e * (h + (m - h) * i / k)) for i in range(k + 1)]
    return [west, mid, east], [wing(gr, e, -open_, m1) for e in (1, -1)] + [wing(gr, e, back, m2) for e in (1, -1)] + [wing(gl, e, -open_, m1) for e in (1, -1)] + [wing(gl, e, back, m2) for e in (1, -1)]
if __name__ == '__main__':
    main, wings = build(92, 1508, 30, 18); lines = main + wings; json.dump(dict(main=main, wings=wings), open(D + 'lines.json', 'w'))
    for L in main: print([(round(x), round(z)) for x, z in L])
    R, L = field(P(92), lines), field(P(1508), lines); print('gate to gate', round(val(R, *P(1508))))
    for s in list(range(940, 1080, 20)) + list(range(2360, 2520, 20)): x, z = P(s); print(s, (round(x), round(z)), 'right', round(val(R, x, z)), 'left', round(val(L, x, z)), 'clear', C[round((x - O) / 4), round((z - O) / 4)])
    for a in (980, 1000, 1020, 1040):
        for b in (2380, 2400, 2420, 2440, 2460): p, q = P(a), P(b); print(a, b, 'over the right gate', round(val(R, *p) + val(R, *q)), 'over the left gate', round(val(L, *p) + val(L, *q)), end=' | ')
        print()
