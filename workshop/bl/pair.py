import sys
from PIL import Image
o=sys.argv[1]; a=[Image.open(f).convert('RGBA') for f in sys.argv[2:]]; h=max(x.height for x in a); W=Image.new('RGBA',(sum(x.width for x in a),h),(38,36,44,255)); X=0
for x in a: W.alpha_composite(x,(X,0)); X+=x.width
W.convert('RGB').save(o)
