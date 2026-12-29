# the engine at a steady speed: last second only
import sys; sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0])
from loud import *
for p in sys.argv[1:]:
    r, x = wavfile.read(p); x = x.astype(float)[int(-1.2 * r):]; m = measure(x, r); print(p.split('/')[-1], 'peak %.1f  full %.1f  phone %.1f' % (m[0], m[3], m[6]))
