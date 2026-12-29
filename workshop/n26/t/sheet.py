# sheet.py OUT.jpg columns width pic...
import sys; from PIL import Image
o, c, w, F = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]; I = [Image.open(f).convert('RGB') for f in F]; h = int(w * I[0].size[1] / I[0].size[0]); s = Image.new('RGB', (c * w, h * ((len(I) + c - 1) // c)))
for i, m in enumerate(I): s.paste(m.resize((w, h), Image.LANCZOS), (i % c * w, i // c * h))
s.save(o, quality=90)
