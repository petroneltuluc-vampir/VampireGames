# landmap.py IN.json OUT.png [scale] : map of a world from above, z up on the page
import json, sys, math
from PIL import Image, ImageDraw, ImageFont
r = json.load(open(sys.argv[1])); k = float(sys.argv[3]) if len(sys.argv) > 3 else 1.6; H = 420
W = int(2 * H * k); im = Image.new('RGB', (W, W), '#e9c9a0'); d = ImageDraw.Draw(im); at = lambda x, z: ((x + H) * k, (H - z) * k)
G = r['G']; lo = min(map(min, G)); hi = max(map(max, G))
for i, L in enumerate(G):
    for j, h in enumerate(L):
        x, z = -420 + i * 10, -420 + j * 10; t = min(1, (h - lo) / (14)); c = (int(200 + 40 * t), int(160 + 50 * t), int(110 + 60 * t)); a, b = at(x - 5, z + 5); d.rectangle([a, b, a + 10 * k, b + 10 * k], fill=c)
X, Z = r['X'], r['Z']; n = len(X)
d.line([at(X[i % n], Z[i % n]) for i in range(0, n + 2)], fill='#fff3dd', width=int(15 * k), joint='curve')
for C in r['cuts']: d.line([at(*p) for p in C['P']], fill='#fff3dd', width=int(9 * k), joint='curve')
for D in r['decks']:
    for p in D['P']:
        x, z, y, w, u, lo_ = p; a, b = at(x, z); q = w * k; t = min(1, (y - lo_) / 18); d.ellipse([a - q, b - q, a + q, b + q], fill=(int(190 - 110 * t), int(110 - 70 * t), int(90 - 40 * t)))
for c in r['coll']:
    x, z, q = c[0], c[1], c[2]; a, b = at(x, z); q = max(.8, q) * k; d.ellipse([a - q, b - q, a + q, b + q], fill='#7a2f22')
f = ImageFont.load_default(size=max(11, int(8 * k)))
for i in range(0, n, 100):
    a, b = at(X[i], Z[i]); d.ellipse([a - 3, b - 3, a + 3, b + 3], fill='#1548d0'); d.text((a + 5, b - 6), str(i), fill='#1030a0', font=f, stroke_width=2, stroke_fill='#ffffff')
for R in (370,): a, b = at(-R, R); d.ellipse([a, b, a + 2 * R * k, b + 2 * R * k], outline='#444')
for v in range(-400, 401, 100):
    a, b = at(v, -412); d.text((a, b - 10), 'x' + str(v), fill='#333', font=f); a, b = at(-418, v); d.text((a, b), 'z' + str(v), fill='#333', font=f)
im.save(sys.argv[2])
