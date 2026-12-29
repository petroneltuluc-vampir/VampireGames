# several recordings side by side: sheet.py OUT COLUMNS from-to wav ...
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from look import *
out, c, ab, *ps = sys.argv[1:]; c = int(c); a, b = map(float, ab.split('-')); W = 1960 // c - 10; I = [draw(p, W, a, b)[0] for p in ps]; H = Image.new('RGB', ((W + 10) * c, 430 * -(-len(I) // c)), (200, 0, 0)); [H.paste(im, ((W + 10) * (i % c), 430 * (i // c))) for i, im in enumerate(I)]; H.save(out)
