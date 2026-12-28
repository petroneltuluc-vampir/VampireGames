import sys
from PIL import Image
B=sys.argv[1][:-4]+'-'; a=Image.open(B+'ls.png').convert('RGB'); b=Image.open(B+'ph.png').convert('RGB'); c=Image.open(B+'pc.png').convert('RGB'); o=Image.new('RGB',(2480,1700),(20,20,20)); o.paste(a,(0,0)); o.paste(b,(1700,0)); o.paste(c.resize((1366,768)),(0,800)); o.resize((1240,850),Image.LANCZOS).save(B+'all.png')
