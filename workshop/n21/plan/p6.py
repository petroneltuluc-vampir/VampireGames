import sys,json; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n21/plan'); from choose import *; import p5
from concurrent.futures import ProcessPoolExecutor
F=[(345,-203,60),(345,185,80),(170,325,68),(50,160,56),(165,20,54),(20,-45,58),(-70,190,60),(-60,340,62),(-250,285,70),(-195,75,58),(-345,20,70),(-335,-205,80),(-150,-335,70),(-105,-110,58),(40,-150,56),(75,-335,66),(240,-338,58),(208,-190,42)]
D=[(335,-205,58),(335,220,75),(185,320,58),(110,60,48),(5,60,48),(45,335,58),(-270,285,65),(-105,90,46),(-340,0,60),(-300,-255,70),(-120,-335,58),(-95,-60,48),(15,-50,48),(50,-335,60),(205,-330,55),(195,-180,44)]
W=(('mushroom',p5.M,3282),('megaliths',p5.G,2732),('forest',F,2790),('desert',D,2760))
def one(w):
    n,C,t=w; E,m=fit(C,t); X,L,bad=course(E); v,sel=choose(X,titan=n=='megaliths'); return n,E,X,bad,v,sel,gates(len(X),sel)
def show(R,file,scale=.9,cols=2):
    W=int(860*scale); ims=[]
    for n,E,X,bad,v,sel,G in R:
        st,t20=stats(X); f=lambda p:(W/2+p[0]*scale*1.02,W/2+p[1]*scale*1.02); im=Image.new('RGB',(W,W),(24,28,36)); d=ImageDraw.Draw(im); q=370*scale*1.02; d.ellipse([W/2-q,W/2-q,W/2+q,W/2+q],outline=(70,80,100)); T=tangent(X)
        for i in range(len(X)): v2=min(1,t20[i]/36); d.line([f(X[i]),f(X[(i+1)%len(X)])],fill=(int(70+120*v2),int(130-40*v2),110),width=int(15*scale))
        for k,q in sel:
            if k=='cut': d.line([f(p) for p in bez(X[q[0]],T[q[0]],X[q[1]],T[q[1]],q[2])],fill=(80,170,255),width=int(9*scale)); p=f(bez(X[q[0]],T[q[0]],X[q[1]],T[q[1]],q[2])[30]); d.text((p[0]+6,p[1]-4),f'-{q[3]} m, r {q[5]}',fill=(160,210,255))
            else: d.line([f(X[i]) for i in range(q[0]-(40 if k=='titan' else 0),q[0]+(60 if k=='jump' else 40 if k=='titan' else 120))],fill=(255,170,40) if k=='jump' else (255,90,90) if k=='titan' else (200,110,255),width=int(15*scale)); p=f(X[q[0]+30]); d.text((p[0]+9,p[1]-4),f'{k} {q[1]}',fill=(255,220,150))
        for g in G: a,b=X[g]+np.array([-T[g][1],T[g][0]])*11,X[g]-np.array([-T[g][1],T[g][0]])*11; d.line([f(a),f(b)],fill=(255,255,255),width=2); d.text((f(b)[0]+3,f(b)[1]),str(g),fill=(230,230,230))
        a,b=X[30]+np.array([-T[30][1],T[30][0]])*13,X[30]-np.array([-T[30][1],T[30][0]])*13; d.line([f(a),f(b)],fill=(255,80,80),width=4)
        d.text((10,8),n+' '+str({k:st[k] for k in ('len','r','half','p90','max','near','nearAt')}),fill=(255,255,255)); d.text((10,24),f'{len(G)} gates, '+', '.join(f'{sum(k==z for k,_ in sel)} {z}' for z in ('jump','pass','cut'))+(' too tight '+str(bad) if bad else ''),fill=(255,220,150)); ims.append(im)
    c=min(cols,len(ims)); r=(len(ims)+c-1)//c; o=Image.new('RGB',(W*c,W*r))
    for i,m in enumerate(ims): o.paste(m,(i%c*W,i//c*W))
    o.save(file)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(one,W))
    for n,E,X,bad,v,sel,G in R: print('==',n,len(X),'value',round(v,1),bad); [print('  ',k,q) for k,q in sel]; print('   gates',G)
    show(R,sys.argv[1])
