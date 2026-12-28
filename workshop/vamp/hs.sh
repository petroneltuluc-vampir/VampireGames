timeout 60 node st30.js; ../city/venv/bin/python -c "
from PIL import Image
W=Image.new('RGB',(1800,1200))
for i,n in enumerate(['f','q','s','b','full']): W.paste(Image.open('h_'+n+'.png'),(i%3*600,i//3*600))
W.save('w.png')"
