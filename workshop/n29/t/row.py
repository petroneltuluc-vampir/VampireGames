# row.py OUT.png height picture... : pictures side by side in the same height
import sys; from PIL import Image
o, h, F = sys.argv[1], int(sys.argv[2]), sys.argv[3:]; A = [Image.open(f).convert('RGB') for f in F]; A = [a.resize((round(a.width * h / a.height), h), Image.LANCZOS) for a in A]; O = Image.new('RGB', (sum(a.width + 8 for a in A), h), (130, 130, 130)); x = 0
for a in A: O.paste(a, (x, 0)); x += a.width + 8
O.save(o); print(o.split('/')[-1], O.size)
