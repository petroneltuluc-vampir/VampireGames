import sys; sys.path.insert(0,'..'); from pam import load; from PIL import Image
m=load(sys.argv[1]); W=Image.new('RGB',m.size,sys.argv[3] if len(sys.argv)>3 else '#2b2560'); W.paste(m,(0,0),m); W.save(sys.argv[2])
