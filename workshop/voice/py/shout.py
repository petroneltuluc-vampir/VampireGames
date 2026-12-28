# from a calm free voice to an angry old vampire lord: new timing, new melody, bigger throat, rough edge, church echo
import numpy as np, soundfile as sf, pyworld as pw, sys
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly,fftconvolve
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/voice/'
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def filt(y,fs,lo=None,hi=None,o=2): 
    if lo: y=sosfilt(butter(o,lo,'highpass',fs=fs,output='sos'),y)
    if hi: y=sosfilt(butter(o,hi,'lowpass',fs=fs,output='sos'),y)
    return y
def shelf(y,fs,f0,db): # more of what lies above f0
    h=sosfiltfilt(butter(1,f0,'highpass',fs=fs,output='sos'),y); return y+h*(10**(db/20)-1)
def line(src,warp,f0,throat=.9,bright=9.,rough=.4,breath=.22,low=.35,drive=3.,seed=1,gain=None,uv=None):
    """warp: [(time in the take, time in the film)]; f0: [(film time, Hz)]; throat <1: a bigger body; bright: dB for the shouting range; rough: strength of the growl"""
    y,fs=sf.read(S+'raw/'+src+'.wav'); y=y.astype(float); rng=np.random.RandomState(seed); q,t=pw.harvest(y,fs,f0_floor=60,f0_ceil=420,frame_period=5.); q=pw.stonemask(y,q,t,fs); sp=pw.cheaptrick(y,q,t,fs); ap=pw.d4c(y,q,t,fs)
    a=np.array(warp,float); T=np.arange(0,a[-1,1],.005); ti=np.interp(T,a[:,1],a[:,0]); k=ti/.005; i=np.clip(k.astype(int),0,len(t)-2); w=np.clip(k-i,0,1)[:,None]; SP=np.exp(np.log(sp[i]+1e-16)*(1-w)+np.log(sp[i+1]+1e-16)*w); AP=ap[i]*(1-w)+ap[i+1]*w; vo=(q[i]>0)|(q[i+1]>0)
    if uv is not None:
        for b,c in uv[0]: vo[(T>=b)&(T<c)]=True
        for b,c in uv[1]: vo[(T>=b)&(T<c)]=False
    c=np.array(f0,float); F=np.exp(np.interp(T,c[:,0],np.log(c[:,1]))); n=np.cumsum(rng.randn(len(T)))*.004; n-=np.convolve(np.pad(n,20,'edge'),np.ones(41)/41,'valid'); F=F*(1+n+.010*rng.randn(len(T))); fr=np.linspace(0,fs/2,sp.shape[1])
    def warpf(X,r): return np.stack([np.interp(fr/r,fr,x) for x in X]) # r<1: formants move down
    G=bright*ss(700,1700,fr)*(1-.9*ss(4200,7500,fr))-3*ss(400,120,fr); SPs=np.exp(warpf(np.log(SP),throat))*10**(G/10)[None]; APs=np.clip(np.maximum(warpf(AP,throat),breath*ss(900,3500,fr)[None]),0,1); f_=np.where(vo,F,0.)
    o=pw.synthesize(f_.copy(order='C'),SPs.copy(order='C'),APs.copy(order='C'),fs,5.); N=len(o); tt=np.arange(N)/fs; f1=np.interp(tt,T,F); ph=2*np.pi*np.cumsum(f1)/fs; v1=np.interp(tt,T,vo.astype(float))
    # the growl: every second swing of the vocal folds is weaker, and the whole voice trembles roughly
    r1=np.interp(tt,T,np.convolve(rng.rand(len(T)),np.ones(5)/5,'same')); am=1-rough*v1*(.5-.5*np.cos(ph/2+.6*np.sin(ph/7)))*(.55+.9*r1); am*=1-.35*rough*v1*(.5+.5*np.sin(2*np.pi*np.cumsum(62+22*r1)/fs)); o=o*am
    sub=pw.synthesize(np.where(vo,F*.5,0.).copy(order='C'),(np.exp(warpf(np.log(SP),throat*.86))*10**((-6*ss(1500,4000,fr))/10)[None]).copy(order='C'),APs.copy(order='C'),fs,5.)[:N]; sub=np.pad(sub,(0,N-len(sub))); rm=lambda x:np.sqrt((x**2).mean())+1e-9; o=o/rm(o)+low*sub/rm(sub)
    if gain is not None: g=np.array(gain,float); o=o*10**(np.interp(tt,g[:,0],g[:,1])/20)
    e=np.sqrt(np.convolve(o**2,np.ones(int(fs*.03))/int(fs*.03),'same'))+1e-3; o=o/e**.45 # evens out the loudness, as a shout does
    o=o/np.abs(o).max(); p=np.append(o[0],o[1:]-.55*o[:-1]); p=np.tanh(drive*p/np.abs(p).max()*1.6+.15)-np.tanh(.15); from scipy.signal import lfilter; d=lfilter([1.],[1.,-.55],p); d=filt(d,fs,75.); d=.78*d/rm(d)+.30*o/rm(o); d=shelf(d,fs,2200,2.); d=resample_poly(d,2,1); m=int(48000*.004); d[:m]*=np.linspace(0,1,m); d[-m*4:]*=np.linspace(1,0,m*4); return d/np.abs(d).max(),48000
def church(fs,rt=(4.6,3.4,1.5),n=5.5,seed=4):
    "the answer of a high stone room, left and right"
    rng=np.random.RandomState(seed); N=int(fs*n); t=np.arange(N)/fs; o=[]
    for c in range(2):
        x=np.zeros(N)
        for (a,b),r in zip(((60,500),(500,2600),(2600,9000)),rt): u=rng.randn(N)*np.exp(-6.9*t/r); x+=sosfilt(butter(2,(a,b),'bandpass',fs=fs,output='sos'),u)*{60:1.,500:.85,2600:.42}[a]
        x*=ss(.012,.07,t)
        for d,g in ((.019,.9),(.031,.7),(.043,.62),(.058,.5),(.079,.42),(.171,.30),(.236,.2)): x[int(fs*(d+.003*c*rng.rand()))]+=g*9*(1 if rng.rand()<.6 else -1)
        o.append(x/np.sqrt((x**2).sum()))
    return np.stack(o,1)
L={ # the three lines; times of the takes read from the sound pictures
 1:dict(src='fenrir-c',warp=[(.03,0),(.085,.10),(.20,.34),(.29,.50),(.33,.56),(.44,.72),(.46,.76),(.58,1.02),(.69,1.18),(.80,1.30)],f0=[(0,92),(.12,104),(.34,112),(.55,96),(.74,108),(.85,112),(1.18,78),(1.3,70)],throat=.86,bright=4.,rough=.55,breath=.30,low=.55,drive=2.2,seed=3),
 2:dict(src='fenrir-c',warp=[(.03,0),(.085,.09),(.20,.34),(.29,.50),(.33,.55),(.44,.70),(.46,.74),(.56,1.15),(.67,1.42),(.80,1.58)],f0=[(0,150),(.10,185),(.30,232),(.50,205),(.72,226),(.86,262),(1.15,238),(1.42,168),(1.58,130)],throat=.93,bright=10.,rough=.40,breath=.20,low=.34,drive=4.,seed=5),
 3:dict(src='h4',warp=[(.045,0),(.12,.05),(.22,.15),(.30,.23),(.36,.31),(.46,.48),(.535,.56),(.60,.65),(.66,.77),(.75,.90),(.81,.97),(.835,1.00),(.98,1.28),(1.11,1.48),(1.18,1.57),(1.32,1.72),(1.475,1.86),(1.61,1.98),(1.71,2.38),(1.80,2.62),(1.92,2.92),(2.02,3.10),(2.12,3.28)],f0=[(0,170),(.08,198),(.24,208),(.42,238),(.58,200),(.70,232),(.88,204),(.97,215),(1.08,272),(1.28,252),(1.50,170),(1.84,190),(1.98,262),(2.14,304),(2.48,286),(2.84,226),(3.08,165),(3.28,118)],throat=.94,bright=10.5,rough=.40,breath=.18,low=.30,drive=4.2,seed=8)}
if __name__=='__main__':
    from hear import hear
    ir=church(48000)
    for k,a in L.items():
        d,fs=line(**a); sf.write(S+'line%d.wav'%k,d*.9,fs); w=np.stack([fftconvolve(d,ir[:,c]) for c in(0,1)],1); w/=np.sqrt((w**2).mean()); m=np.zeros_like(w); m[:len(d)]+=(d/np.sqrt((d**2).mean()))[:,None]; m+=w*.30; m/=np.abs(m).max(); sf.write(S+'wet%d.wav'%k,m*.9,fs); q,t=pw.harvest(d[::2].copy(),fs/2,f0_floor=50,f0_ceil=420); print(k,'%.2f s'%(len(d)/fs),'f0 %.0f'%np.median(q[q>0]),'| dry:',hear(d,fs),'| in the church:',hear(m,fs),flush=True)
