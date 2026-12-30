# zoom.py IN.json OUT.png x0 x1 z0 z1 scale : a piece of the map, large, with a 10 m grid
import json, sys
from PIL import Image, ImageDraw, ImageFont
r = json.load(open(sys.argv[1])); x0, x1, z0, z1, k = map(float, sys.argv[3:8]); im = Image.new('RGB', (int((x1 - x0) * k), int((z1 - z0) * k)), '#dcb98c'); d = ImageDraw.Draw(im); at = lambda x, z: ((x - x0) * k, (z1 - z) * k); f = ImageFont.load_default(size=13)
X, Z = r['X'], r['Z']; n = len(X)
d.line([at(X[i % n], Z[i % n]) for i in range(0, n + 2)], fill='#fff3dd', width=int(15 * k), joint='curve')
for C in r['cuts']: d.line([at(*p) for p in C['P']], fill='#fff3dd', width=int(9.2 * k), joint='curve')
for D in r['decks']:
    P = D['P']
    for i in range(len(P) - 1):
        a, b = P[i], P[i + 1]; tx, tz = b[0] - a[0], b[1] - a[1]; l = (tx * tx + tz * tz) ** .5 or 1; tx /= l; tz /= l
        for w, shade in ((a[3], 1), (min(a[3], D['hw']), 0)):
            t = min(1, max(0, (a[2] - a[5]) / 18)); c = (int(190 - 110 * t) - 25 * shade, int(110 - 70 * t) - 20 * shade, int(90 - 40 * t) - 20 * shade)
            d.polygon([at(a[0] - tz * w, a[1] + tx * w), at(b[0] - tz * w, b[1] + tx * w), at(b[0] + tz * w, b[1] - tx * w), at(a[0] + tz * w, a[1] - tx * w)], fill=c)
for v in range(int(x0) // 10 * 10, int(x1) + 1, 10):
    d.line([at(v, z0), at(v, z1)], fill='#00000022' if v % 50 else '#555', width=1); d.text((at(v, z0)[0] + 2, at(v, z0)[1] - 16), str(v), fill='#222', font=f)
for v in range(int(z0) // 10 * 10, int(z1) + 1, 10):
    d.line([at(x0, v), at(x1, v)], fill='#c9a67a' if v % 50 else '#555', width=1); d.text((2, at(x0, v)[1] - 14), str(v), fill='#222', font=f)
for c in r['coll']:
    a, b = at(c[0], c[1]); q = max(.6, c[2]) * k; d.ellipse([a - q, b - q, a + q, b + q], fill='#7a2f22')
for i in range(0, n, 10):
    a, b = at(X[i], Z[i]); 
    if 0 < a < im.width and 0 < b < im.height: d.ellipse([a - 3, b - 3, a + 3, b + 3], fill='#1548d0'); d.text((a + 5, b - 7), str(i), fill='#1030a0', font=f)
im.save(sys.argv[2])
