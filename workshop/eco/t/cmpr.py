# compares pictures point by point: cmp.py <tagA> <tagB>
import sys, glob, os; import numpy as np; from PIL import Image
S = os.environ['S']; A, B = sys.argv[1:3]
for f in sorted(glob.glob(f'{S}/eco/out/cmpr/{A}-*.png')):
    g = f.replace(f'/{A}-', f'/{B}-'); 
    if not os.path.exists(g): print(os.path.basename(f), 'missing'); continue
    a, b = [np.asarray(Image.open(x).convert('RGB')).astype(int) for x in (f, g)]
    if a.shape != b.shape: print(os.path.basename(f), 'different size', a.shape, b.shape); continue
    d = np.abs(a - b).max(axis=2); print(f'{os.path.basename(f)[len(A)+1:-4]:24s} {a.shape[1]}x{a.shape[0]}  average difference {np.abs(a-b).mean():.3f} of 255 | points that differ by more than 3: {(d>3).mean()*100:.2f} %, more than 12: {(d>12).mean()*100:.3f} % | largest {d.max()}')
