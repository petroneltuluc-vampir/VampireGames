# puts pictures together:  sheet.py OUT COLUMNS WIDTH_OF_ONE files...
import sys
from PIL import Image
out, cols, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); ims = [Image.open(f).convert('RGB') for f in sys.argv[4:]]
ims = [m.resize((w, round(m.height * w / m.width)), Image.LANCZOS) for m in ims]; h = max(m.height for m in ims); rows = -(-len(ims) // cols)
o = Image.new('RGB', (cols * w + (cols - 1) * 8, rows * h + (rows - 1) * 8), '#d00')
for i, m in enumerate(ims): o.paste(m, ((i % cols) * (w + 8), (i // cols) * (h + 8)))
o.save(out)
