import sys; from PIL import Image
im=Image.open(sys.argv[1]).convert('RGBA'); b=Image.new('RGBA',im.size,(74,34,40,255)); b.alpha_composite(im); b.convert('RGB').save(sys.argv[2])
