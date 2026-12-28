# baroque scrolls drawn as height maps: 0 low, 255 high
import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
class Art:
    def __init__(s,w=2048,h=2048): s.w,s.h=w,h; s.im=Image.new('L',(w,h),0); s.d=ImageDraw.Draw(s.im)
    def dot(s,x,y,r,v=255): s.d.ellipse([x-r,y-r,x+r,y+r],fill=v)
    def path(s,P,W,v=255):
        for (x,y),w in zip(P,W): s.dot(x,y,max(w,1),v)
    def leaf(s,x,y,a,l,w,bend=.5,v=255):
        n=40; P=[];W=[]; A=a; px,py=x,y
        for i in range(n): t=i/(n-1); A+=bend/n; px+=math.cos(A)*l/n; py+=math.sin(A)*l/n; P.append((px,py)); W.append(w*math.sin(math.pi*min(1,t*1.0+.05))**.8*(1-.25*t))
        s.path(P,W,v)
    def scroll(s,x,y,a,size,hand,w,depth=2,leaves=True,curl=1.,rng=None):
        "a stem that rolls up (Euler spiral), side stems the other way round, leaves on the outside"
        n=int(260*max(.5,size/300)); L=size*3.3; ds=L/n; A=a; P=[];W=[];H=[]; px,py=x,y
        for i in range(n):
            t=i/(n-1); k=hand*(.25+7.6*curl*t**1.7)/size; A+=k*ds; px+=math.cos(A)*ds; py+=math.sin(A)*ds; P.append((px,py)); W.append(w*(1-.55*t)); H.append(A)
        s.path(P,W); s.dot(px,py,w*1.35)
        if leaves:
            for q,l in ((.12,.34),(.24,.36),(.36,.32),(.48,.26),(.60,.20)):
                i=int(q*n); s.leaf(*P[i],H[i]-hand*.75,size*l,w*1.15,bend=hand*1.1)
        if depth>0:
            for q,z in ((.20,.62),(.46,.40)):
                i=int(q*n); s.scroll(*P[i],H[i]-hand*.55,size*z,-hand,w*.8,depth-1,leaves,curl)
    def mirror(s): 
        a=np.array(s.im); s.im=Image.fromarray(np.maximum(a,a[:,::-1])); s.d=ImageDraw.Draw(s.im)
    def bat(s,cx,cy,k,v=255):
        P=[(20,15),(17,9),(15.6,15),(10,9),(1,13),(5,16),(6,24),(9.5,21),(13.5,24.5),(16,22),(18,25),(20,31)]; R=[(40-x,y) for x,y in P[::-1]]; s.d.polygon([((x-20)*k+cx,(y-18)*k+cy) for x,y in P+R],fill=v)
    def done(s,f,blur=5,bevel=True,prev=None):
        a=s.im.filter(ImageFilter.GaussianBlur(1.5)); b=np.array(s.im.filter(ImageFilter.GaussianBlur(blur))).astype(float)/255; b=np.clip((b-.30)/.62,0,1)**.8*255; o=Image.fromarray(b.astype(np.uint8))
        with open(f,'wb') as q: np.array([s.w,s.h],np.int32).tofile(q); np.array(o).tofile(q)
        if prev: o.resize((s.w//4,s.h//4)).save(prev)
        return o
def chest():
    "breastplate, centre in the middle: a bat over a stone, scrolls to both sides"
    A=Art(2048,1536); c=1024
    A.scroll(c+60,1180,-.95,330,-1,17,2); A.scroll(c+150,700,-.35,250,1,15,2); A.scroll(c+240,980,.10,260,-1,14,2); A.scroll(c+30,1420,-.25,240,1,13,1); A.scroll(c+620,560,.5,170,-1,12,1); A.scroll(c+560,1240,-.4,190,1,12,1)
    A.mirror(); return A
def lame():
    "a strip for shoulder plates, runs on in u"
    A=Art(2048,512)
    for i in range(5):
        x=i*410+20; A.scroll(x,300,-.55,120,1,10,1); A.scroll(x+205,212,.55,120,-1,10,1)
    A.d.rectangle([0,470,2048,500],fill=255); A.d.rectangle([0,10,2048,28],fill=255); return A
def brocade():
    "cloth pattern, repeats"
    A=Art(1024,1024)
    for ox,oy in ((0,0),(512,512),(-512,512),(512,-512),(-512,-512),(1024,0),(0,1024),(1024,1024)):
        for sg in (1,-1):
            cx=256+ox; 
            for a,sz in ((-1.2,120),(-.3,95),(.7,80)): 
                A.scroll(cx+sg*8,300+oy,(a if sg>0 else math.pi-a),sz,sg,9,1)
        A.leaf(256+ox,330+oy,-math.pi/2,190,26,0); A.leaf(256+ox,300+oy,math.pi/2,120,20,0); A.dot(256+ox,310+oy,22)
    return A
if __name__=='__main__':
    O='../cc/'; chest().done(O+'chest.tex',5,prev='../o1.png'); lame().done(O+'lame.tex',4,prev='../o2.png'); brocade().done(O+'brocade.tex',4,prev='../o3.png')
    W=Image.new('L',(1100,400)); W.paste(Image.open('../o1.png'),(0,0)); W.paste(Image.open('../o2.png'),(540,0)); W.paste(Image.open('../o3.png').resize((256,256)),(540,140)); W.save('../orn.png')
