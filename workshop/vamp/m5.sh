../city/venv/bin/python -c "
from PIL import Image
import sys
L=sys.argv[1:]; W=Image.new('RGB',(1700,390*((len(L)+1)//2)))
for i,n in enumerate(L):
    try: W.paste(Image.open('k_'+n+'.png').resize((850,390)),((i%2)*850,i//2*390))
    except Exception as e: print(e)
W.save('w.png')" "$@"
