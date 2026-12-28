# the sound of the film: everything calculated here except the three spoken lines (Kokoro voice)  -> film/f/mix.wav
import sys,math; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/film/py'); S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'
import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf, types
sys.modules.setdefault('bpy',types.ModuleType('bpy')); import motion as mo
SR=48000; L=int((mo.END+1.3)*SR); t=np.arange(L)/SR; rng=np.random.RandomState(4)
def bp(x,a,b,o=2): return sg.sosfilt(sg.butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2): return sg.sosfilt(sg.butter(o,a,'low',fs=SR,output='sos'),x)
def hp(x,a,o=2): return sg.sosfilt(sg.butter(o,a,'high',fs=SR,output='sos'),x)
def put(d,x,at,g=1.):
    i=int(at*SR); j=max(0,-i); i=max(i,0); n=min(len(x)-j,len(d)-i)
    if n>0: d[i:i+n]+=x[j:j+n]*g
def env(K): return np.interp(t,[k[0] for k in K],[k[1] for k in K])
def church(sec=3.4,seed=1): # the room: many late echoes, the high ones die first; left and right differ
    r=np.random.RandomState(seed); n=int(sec*SR); q=np.arange(n)/SR; o=[]
    for ch in range(2):
        x=np.zeros(n)
        for a,b,rt in((60,250,3.3),(250,1000,2.9),(1000,3000,2.1),(3000,8000,1.1)): x+=bp(r.randn(n),a,b)*np.exp(-6.9*q/rt)*(1.2 if a<300 else 1.)
        x*=np.clip(q/.035,0,1)**1.5
        for d,g in((.021,.8),(.034,.6),(.047,.5),(.063,.42),(.088,.35)): x[int((d+.003*ch)*SR)]+=g*9
        o.append(x/np.sqrt((x**2).sum()))
    return o
IR=church(); wet=lambda x:np.stack([sg.fftconvolve(x,h)[:L] for h in IR],1); dry=np.zeros(L); send=np.zeros(L); out=np.zeros((L,2))
def pan(x,p): a=(p+1)*math.pi/4; return np.stack([x*math.cos(a),x*math.sin(a)],1)*1.2
STEM={}; _o=[0,0,0]
def stem(n): # what was added since the last call
    a=out.sum(1)/2+dry+wet(send).sum(1)/2*.85; STEM[n]=a-_o[0]; _o[0]=a
# --- steps: heel, then sole, leather and a little metal
def step(k,soft=1.):
    n=int(.35*SR); q=np.arange(n)/SR; r=np.random.RandomState(100+k); f=68+6*r.rand(); th=np.sin(2*np.pi*(f*q+26*(1-np.exp(-q*42))/42*1.6))*np.exp(-q*24); cl=bp(r.randn(n),900,3600)*np.exp(-q*70)*.95; so=np.zeros(n); d=int((.075+.02*r.rand())*SR); so[d:]=bp(r.randn(n),260,1500)[:n-d]*np.exp(-q[:n-d]*30)*.55; sp=np.zeros(n); d=int(.02*SR); sp[d:]=(np.sin(2*np.pi*3150*q)+.6*np.sin(2*np.pi*4730*q))[:n-d]*np.exp(-q[:n-d]*60)*.018; return (th*.95+cl+so+sp)*soft
for k,(a,s,side) in enumerate(mo.FF):
    if a<-.3: continue
    last=k>=len(mo.FF)-2; near=.62+.38*min(1,max(0,a)/4.5); g=(.62 if last else 1.)*near; x=step(k); p=(-.22 if side==0 else .22); o=pan(x+hp(x,500)*.7,p); i=int(max(a,0)*SR); n=min(len(o),L-i); out[i:i+n]+=o[:n]*.40*g; put(send,x,a,.55*g)
stem('steps')
# --- cape and coat: rustle with every stride, a long sweep when he turns
sp=np.array([float(mo.dist(x+.01)-mo.dist(x-.01))/.02 for x in t[::480]])/mo.V; sp=np.interp(t,t[::480],sp); ru=bp(rng.randn(L),500,3800)*(.35+.65*np.abs(np.sin(np.pi*(t-.2)/mo.TS+.6))**2)*sp; tr=np.exp(-((t-7.05)/.55)**2)*1.35+np.exp(-((t-5.7)/.28)**2)*.8+.5*np.exp(-((t-mo.NOW-.05)/.14)**2); sw=bp(rng.randn(L),260,2100)*tr; dry+=ru*.022+sw*.06; send+=ru*.012+sw*.045
stem('cloth')
# --- candles: many small crackles; at the end the wind that blows them out
cr=np.zeros(L); 
for _ in range(150): a=rng.uniform(0,mo.DARK); n=int(rng.uniform(.002,.007)*SR); put(cr,rng.randn(n)*np.exp(-np.arange(n)/n*4),a,rng.uniform(.1,1.)**2)
dry+=hp(cr,1500)*.05; send+=hp(cr,1500)*.02
g=env([(0,0),(mo.NOW-.15,0),(mo.DARK+.12,1.),(mo.DARK+.55,.75),(mo.DARK+1.3,.18),(99,.05)]); fl=1+.5*np.interp(t,np.arange(0,99,.045),rng.uniform(-1,1,2200)); w1=bp(rng.randn(L),110,520)*g*fl; w2=bp(rng.randn(L),500,1500)*g**1.6*fl; out+=np.stack([w1*.20+w2*.10,np.roll(w1,900)*.20+np.roll(w2,700)*.10],1); send+=w1*.14
stem('candles')
# --- wind outside and the breath of the room
wi=lp(bp(rng.randn(L),70,330),300)+bp(rng.randn(L),430,620)*(.25+.75*np.interp(t,np.arange(0,99,.9),rng.uniform(0,1,110))**2)*.75; wi*=.6+.4*np.interp(t,np.arange(0,99,1.3),rng.uniform(0,1,77)); out+=np.stack([wi,np.roll(wi,5000)],1)*.055
stem('wind')
# --- organ: deep pipes, first a fifth, then the devil's interval; it stops when the last word is out
def pipe(f,det=0,br=.5):
    o=np.zeros(L); 
    for k,a in((1,1.),(2,.60),(3,.42),(4,.36),(5,.20),(6,.20),(8,.16),(12,.05)): o+=a*(br if k>2 else 1)*np.sin(2*np.pi*f*k*(1+det)*t+rng.uniform(0,6.28))
    return o*(1+.02*np.sin(2*np.pi*5.1*t+f))
org=np.zeros((L,2))
for f,K,p in((36.71,[(0,0),(1.2,.9),(6,1.),(mo.NOW,1.15),(mo.NOW+.12,0)],0),(55.,[(0,0),(1.4,.55),(5.6,.6),(6.4,0)],-.4),(73.42,[(0,0),(2.,.5),(8.,.62),(mo.NOW,.7),(mo.NOW+.1,0)],.3),(87.31,[(0,0),(3.2,0),(5.0,.34),(mo.NOW,.42),(mo.NOW+.1,0)],-.5),(103.83,[(0,0),(5.9,0),(7.6,.42),(mo.NOW,.62),(mo.NOW+.1,0)],.5),(146.83,[(0,0),(6.6,0),(8.1,.20),(8.6,.12),(11.6,.12),(mo.NOW,.34),(mo.NOW+.1,0)],-.2),(207.65,[(0,0),(9.6,0),(10.2,.13),(11.7,.06),(mo.NOW,.26),(mo.NOW+.1,0)],.2)):
    for d in(-.0011,.0013): x=pipe(f,d)*env(K)*.5; org+=pan(x,p+(d*150))
# the upper stops: what a small speaker can carry
hi=np.zeros((L,2))
for f,K,p in((220.,[(0,0),(1.4,.5),(5.4,.6),(6.4,0)],.35),(293.66,[(0,0),(2.6,.35),(6.,.5),(mo.NOW,.6),(mo.NOW+.1,0)],-.35),(349.23,[(0,0),(3.4,0),(5.,.42),(6.6,.3),(7.6,0)],.5),(415.3,[(0,0),(6.,0),(7.7,.55),(8.4,.4),(11.6,.4),(mo.NOW,.8),(mo.NOW+.1,0)],-.5),(587.33,[(0,0),(6.6,0),(8.,.30),(8.5,.18),(mo.T3,.2),(mo.NOW,.55),(mo.NOW+.1,0)],.2),(622.25,[(0,0),(9.7,0),(10.4,.20),(11.8,.12),(mo.NOW,.5),(mo.NOW+.1,0)],-.1)):
    for d in(-.0016,.0019): x=pipe(f,d,.35)*env(K)*.5; hi+=pan(x,p+(d*120))
duck=1-.45*env([(0,0),(mo.T1-.1,0),(mo.T1,1),(mo.T1+1.2,1),(mo.T1+1.5,0),(mo.T2-.1,0),(mo.T2,1),(mo.T2+1.5,1),(mo.T2+1.8,0),(mo.T3-.1,0),(mo.T3,1),(mo.NOW+1.,1)]); org=np.stack([lp(org[:,i],1500) for i in(0,1)],1)*duck[:,None]; out+=org*.034; send+=org.mean(1)*.026; hi=np.stack([lp(hi[:,i],2600) for i in(0,1)],1)*duck[:,None]; out+=hi*.016; send+=hi.mean(1)*.026
stem('organ')
# --- heart: slow, two beats, louder as he turns; twice more in the dark
def heart(): return (lambda x:x+bp(np.tanh(x*3.2),150,900)*1.15+heartk(len(x)))(heart0())
def heartk(n): q=np.arange(n)/SR; r=np.random.RandomState(9); f=lambda d,a:np.where(q>d,np.exp(-(q-d)*46)*np.clip((q-d)/.004,0,1)*a,0); return bp(r.randn(n),240,760)*(f(0,.9)+f(.19,.6))
def heart0(): n=int(.5*SR); q=np.arange(n)/SR; b=lambda d,f,a:np.where(q>d,np.sin(2*np.pi*(f*(q-d)+14*(1-np.exp(-(q-d)*30))/30))*np.exp(-(q-d)*17)*a,0); return b(0,46,1.)+b(.19,40,.7)
for a,g in((5.95,.35),(6.95,.55),(7.80,.75),(mo.DARK+1.05,.95),(mo.DARK+1.95,.75),(mo.DARK+2.85,.5)): put(dry,heart(),a,g*.75)
stem('heart')
# --- the blow on the last word
n=int(2.6*SR); q=np.arange(n)/SR; bo=np.sin(2*np.pi*(33*q+60*(1-np.exp(-q*9))/9))*np.exp(-q*1.9)+lp(rng.randn(n),150)*np.exp(-q*3.2)*1.6; bo*=np.clip(q/.004,0,1); put(dry,bo,mo.NOW+.02,.50); put(send,bo,mo.NOW+.02,.32); r=np.random.RandomState(31); cr_=bp(r.randn(n),240,1500)*(np.exp(-q*7)+.35*np.exp(-q*2.2))*np.clip(q/.003,0,1)+sum(np.sin(2*np.pi*f*q+f)*np.exp(-q*(2.2+f/500)) for f in(196.,233.1,311.1,466.2,554.4,739.9))*.20; put(dry,cr_,mo.NOW+.02,.24); put(send,cr_,mo.NOW+.02,.17)
stem('blow')
rv=wet(send); out+=np.stack([dry,dry],1)+rv*.85
# --- the voice: near and dry in front, the church behind it
vo=np.zeros((L,2)); vs=np.zeros(L)
for i,(a,gd,gw) in enumerate(((mo.T1,.92,.20),(mo.T2,1.,.34),(mo.T3,1.,.40)),1):
    r,x=wf.read(S+'voice/line%d.wav'%i); x=x.astype(float)/(32768. if x.dtype==np.int16 else 1.); x=x if x.ndim==1 else x.mean(1); x=x/np.abs(x).max(); x=x+lp(x,170)*.5; x/=np.abs(x).max(); o=np.stack([x,x],1)*gd; k=int(a*SR); vo[k:k+len(o)]+=o[:L-k]; put(vs,x,a,gw)
out=out*env([(0,1.75),(7.6,1.75),(8.3,1.3),(mo.T2,1.1),(mo.DARK,1.1),(mo.DARK+1.2,1.5),(99,1.5)])[:,None]+vo*.80+wet(vs)*1.35
STEM['voice']=(vo*.80+wet(vs)*1.35).sum(1)/2
end=env([(0,0),(.25,1),(mo.END-.2,1),(mo.END+1.2,0)]); out*=end[:,None]; pk=np.abs(out).max(); print('peak before',pk.round(2))
x=out/pk*1.7; x=np.tanh(x)/np.tanh(1.7); x=sg.sosfilt(sg.butter(2,28,'high',fs=SR,output='sos'),x,axis=0); x*=.93/np.abs(x).max(); wf.write(S+'film/f/mix.wav',SR,(x*32767).astype(np.int16)); 
for a in np.arange(0,mo.END,1.): s=x[int(a*SR):int((a+1)*SR)]; print('%4.1f rms %.1f dB'%(a,20*np.log10(np.sqrt((s**2).mean())+1e-9)),end='  ')
print()

for n,x_ in STEM.items():
    h=hp(hp(x_,420),420); q=[20*np.log10(np.sqrt((h[int(a*SR):int((a+2)*SR)]**2).mean())+1e-9) for a in range(0,17,2)]; f=[20*np.log10(np.sqrt((x_[int(a*SR):int((a+2)*SR)]**2).mean())+1e-9) for a in range(0,17,2)]; print('%-8s on a phone %s   | full %s'%(n,' '.join('%4.0f'%v for v in q),' '.join('%4.0f'%v for v in f)))
