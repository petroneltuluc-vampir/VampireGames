# pack.py INDIR OUTDIR WIDTH quality[,quality...] : photos -> track-*.webp, prints the sizes (in KB)
import sys, os, glob; from PIL import Image; from concurrent.futures import ProcessPoolExecutor
A, B, W, Q = sys.argv[1], sys.argv[2], int(sys.argv[3]), [int(q) for q in sys.argv[4].split(',')]; os.makedirs(B, exist_ok=True)
def one(f):
    n = os.path.basename(f)[:-4]; I = Image.open(f).convert('RGB').resize((W, W * 9 // 16), Image.LANCZOS); r = []
    for q in Q: o = f'{B}/track-{n}.webp' if len(Q) == 1 else f'{B}/{n}-{q}.webp'; I.save(o, quality=q, method=6); r.append(os.path.getsize(o) // 1024)
    return n, r
if __name__ == '__main__':
    with ProcessPoolExecutor(3) as P: R = list(P.map(one, sorted(glob.glob(A + '/*.png'))))
    for n, r in R: print(f'{n:15}', *[f'{x:5}' for x in r])
    print('all            ', *[f'{sum(r[i] for _, r in R):5}' for i in range(len(Q))])
