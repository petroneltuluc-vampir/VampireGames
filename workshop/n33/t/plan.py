# distances over land between bases and entrances, with a wall across the land. numpy + heapq on a 4 m grid
import json, sys, heapq, math
import numpy as np
D = '/tmp/claude-0/s/419743353919/scratchpad/n33/out/'; r = json.load(open(D + 'race.json')); X, Z, TX, TZ = r['X'], r['Z'], None, None; n = len(X)
C = np.array(json.load(open(D + 'clear.json'))).reshape(193, 193); O = -384; N = 193
P = lambda s: (X[s % n], Z[s % n])
def T(s): a, b = P(s - 2), P(s + 2); l = math.hypot(b[0] - a[0], b[1] - a[1]); return ((b[0] - a[0]) / l, (b[1] - a[1]) / l)
def at(s, w): x, z = P(round(s)); t = T(round(s)); return (x - t[1] * w, z + t[0] * w)
def seg(px, pz, a, b): dx, dz = b[0] - a[0], b[1] - a[1]; t = np.clip(((px - a[0]) * dx + (pz - a[1]) * dz) / (dx * dx + dz * dz + 1e-9), 0, 1); return np.hypot(px - a[0] - dx * t, pz - a[1] - dz * t)
gx, gz = np.meshgrid(np.arange(N) * 4 + O, np.arange(N) * 4 + O, indexing='ij')
def field(goal, lines):
    w = np.full((N, N), 1e9)
    for L in lines:
        for a, b in zip(L, L[1:]): w = np.minimum(w, seg(gx, gz, a, b))
    g = np.minimum(C, w); cost = np.where(np.hypot(gx, gz) > 366, 0, np.where(g < 2.4, 0, np.where(g < 4, 1.6, np.where(g < 6, 1.25, 1.0))))
    d = np.full((N, N), 1e9); i, j = round((goal[0] - O) / 4), round((goal[1] - O) / 4); best = None
    for a in range(i - 3, i + 4):
        for b in range(j - 3, j + 4):
            if cost[a, b] and (best is None or math.hypot(a - i, b - j) < best[0]): best = (math.hypot(a - i, b - j), a, b)
    d[best[1], best[2]] = 0; Q = [(0, best[1], best[2])]
    while Q:
        e, a, b = heapq.heappop(Q)
        if e > d[a, b]: continue
        for p, q, l in ((1, 0, 4), (-1, 0, 4), (0, 1, 4), (0, -1, 4), (1, 1, 5.657), (1, -1, 5.657), (-1, 1, 5.657), (-1, -1, 5.657), (2, 1, 8.94), (1, 2, 8.94), (-2, 1, 8.94), (-1, 2, 8.94), (2, -1, 8.94), (1, -2, 8.94), (-2, -1, 8.94), (-1, -2, 8.94)):
            u, v = a + p, b + q
            if 0 <= u < N and 0 <= v < N and cost[u, v]:
                if p and q and not (cost[a + (p > 0) - (p < 0), b] and cost[a, b + (q > 0) - (q < 0)]): continue
                f = e + l * (cost[u, v] + cost[a, b]) / 2
                if f < d[u, v]: d[u, v] = f; heapq.heappush(Q, (f, u, v))
    return d
val = lambda d, x, z: min(d[a, b] for a in range(round((x - O) / 4) - 1, round((x - O) / 4) + 2) for b in range(round((z - O) / 4) - 1, round((z - O) / 4) + 2))
if __name__ == '__main__':
    gr, gl = 84, 1503; h = 5.5
    # course direction: at the right gate north (s grows with z), at the left gate south. w > 0: to the left of the direction... at() uses -tz, +tx
    ra, rb = at(gr, h), at(gr, -h); la, lb = at(gl, h), at(gl, -h); print('right gate', P(gr), T(gr), ra, rb, 'left gate', P(gl), T(gl), la, lb)
    west = [(-420, 0), min(la, lb)]; mid = [max(la, lb), (-200, 4), (-60, 8), (60, 8), (200, -10), min(ra, rb)]; east = [max(ra, rb), (420, -28)]
    wing = lambda s, e, L, m: [at(s, e * h), at(s + L, e * m)]
    lines = [west, mid, east] + [wing(gr, e, -29, 9.5) for e in (1, -1)] + [wing(gr, e, 21, 9) for e in (1, -1)] + [wing(gl, e, -29, 9.5) for e in (1, -1)] + [wing(gl, e, 21, 9) for e in (1, -1)]
    json.dump(lines, open(D + 'lines.json', 'w'))
    R, L = field(P(gr), lines), field(P(gl), lines)
    print('gate to gate', round(val(R, *P(gl))))
    for s in range(0, n, 20):
        x, z = P(s); a, b = val(R, x, z), val(L, x, z); print(s, (round(x), round(z)), 'to right', round(a), 'to left', round(b), 'diff', round(a - b)) if abs(a - b) < 130 else None
