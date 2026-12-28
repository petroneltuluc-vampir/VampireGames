# old | new | difference (8 times stronger) for some pictures: mont.py <dir> <out> <scale> name...
import sys, os; import numpy as np; from PIL import Image
D, out, k = sys.argv[1], sys.argv[2], float(sys.argv[3]); rows = []
for n in sys.argv[4:]:
    a, b = [Image.open(f'{D}/{t}-{n}.png').convert('RGB') for t in ('old', 'new')]; d = np.abs(np.asarray(a).astype(int) - np.asarray(b).astype(int)).max(2); d = Image.fromarray(np.clip(d * 8, 0, 255).astype('uint8')).convert('RGB')
    w, h = int(a.width * k), int(a.height * k); r = Image.new('RGB', (w * 3 + 8, h)); [r.paste(m.resize((w, h), Image.LANCZOS), (i * (w + 4), 0)) for i, m in enumerate((a, b, d))]; rows.append(r)
W = Image.new('RGB', (rows[0].width, sum(r.height + 4 for r in rows)), '#f0f'); y = 0
for r in rows: W.paste(r, (0, y)); y += r.height + 4
W.save(out); print(W.size)
