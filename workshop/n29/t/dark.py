# dark.py DIR... : which pictures of a film are (nearly) one colour = a flash; and how much the picture changes from one to the next after 900 ms
import sys, glob, os, numpy as np
from PIL import Image
for d in sys.argv[1:]:
    L = sorted(glob.glob(d + '/*.jpg')); A = [np.asarray(Image.open(f).convert('RGB').resize((190, 90))).astype(float) for f in L]; T = [int(os.path.basename(f)[4:-4]) for f in L]
    flat = [(t, round(float(a.std(axis=(0, 1)).mean()), 1)) for t, a in zip(T, A) if a.std(axis=(0, 1)).mean() < 9]; diff = [(T[i], round(float(np.abs(A[i] - A[i - 1]).mean()), 2), round(float(np.abs(A[i] - A[i - 1]).max()))) for i in range(1, len(A)) if T[i] > 900]
    print(d.split('/')[-1], len(L), 'pictures; one colour:', flat or 'none', '; change after 900 ms (time, mean, most):', diff)
