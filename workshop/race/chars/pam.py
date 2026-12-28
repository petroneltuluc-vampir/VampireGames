import sys; from PIL import Image
def load(f):
    b=open(f,'rb').read(); i=b.index(b'ENDHDR\n')+7; h=dict(l.split(' ') for l in b[:i].decode().split('\n')[1:-2]); return Image.frombytes('RGBA',(int(h['WIDTH']),int(h['HEIGHT'])),b[i:])
if __name__=='__main__':
    cols=int(sys.argv[2]); L=[load(f) for f in sys.argv[3:]]; w,h=L[0].size; W=Image.new('RGB',(cols*w,-(-len(L)//cols)*h),'#3a3350')
    for i,im in enumerate(L): W.paste(im,((i%cols)*w,i//cols*h),im)
    W.save(sys.argv[1])
