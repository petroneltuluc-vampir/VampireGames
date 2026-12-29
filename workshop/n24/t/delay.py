# time from pressing (0.05 s in the recording) to the sound: first 10 % of the peak, first 50 %
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from loud import *
for p in sys.argv[1:]:
    r, x = wavfile.read(p); x = np.abs(x.astype(float)); t0 = round(.05 * r / 128) * 128; pk = x[:int(.28 * r)].max(); a = np.argmax(x > .1 * pk); b = np.argmax(x > .5 * pk); print(f'{os.path.basename(p)[:-4]:12} {1000 * (a - t0) / r:6.1f} ms   {1000 * (b - t0) / r:6.1f} ms')
