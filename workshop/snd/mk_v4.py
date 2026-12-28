import sys,subprocess,json,struct,os,glob,numpy as np,importlib.util
D=os.path.dirname(os.path.abspath(__file__))+'/'; SR=44100
sp=importlib.util.spec_from_file_location('an',D+'an.py'); an=importlib.util.module_from_spec(sp); sp.loader.exec_module(an)
rs=np.random.RandomState(3); O=D+'src/'; HU=O+'z10/sound-effects-pack/Owlish Media Sound Effects/Human/'
def L(p,a=None,b=None): f=glob.glob(glob.escape(O)+p if not p.startswith('/') else glob.escape(p)); assert f,p; x=an.load(sorted(f)[0],SR).astype(float); return x if a is None else x[int(a*SR):int(b*SR)]
def shape(x,g): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X*g(f),len(x))
def rate(x,r): n=int(len(x)/r); return np.interp(np.arange(n)*r,np.arange(len(x)),x)
def trim(x,th=.025):
    n=len(x)//220; e=np.sqrt((x[:n*220].reshape(n,220)**2).mean(1)); on=np.flatnonzero(e>e.max()*th); return x[max(0,on[0]*220-220):(on[-1]+3)*220]
def fin(x,lvl,hp=90,fo=.05,tr=True):
    x=shape(np.pad(x,(0,2000)),lambda f:1/(1+(hp/np.maximum(f,1))**4)); x=trim(x) if tr else x; n=int(.004*SR); x[:n]*=np.linspace(0,1,n); n=min(int(fo*SR),len(x)//2); x[-n:]*=np.linspace(1,0,n)
    k=1102; m=max(1,len(x)//k); e=np.sqrt((x[:m*k].reshape(m,-1)**2).mean(1)) if len(x)>k else np.array([np.sqrt((x**2).mean())]); x=x*lvl/np.sort(e)[-max(1,m//4):].mean(); return np.tanh(x*1.05)*.95
def hiss(T,lo,am,seed): # breath through an open mouth with teeth
    r=np.random.RandomState(seed); n=int(T*SR); t=np.arange(n)/SR/T
    def band(c): return shape(r.normal(size=n),lambda f:sum(a*np.exp(-((f-c*q)/(c*w))**2) for q,w,a in((1,.22,1),(1.75,.25,.8),(2.9,.35,.6),(4.1,.4,.35)))+.02*(f>800))
    x=band(2100*lo)*(1-t)+band(2700*lo)*t; ro=shape(r.normal(size=n),lambda f:np.exp(-((f-42)/16)**2)); ro/=ro.std(); x/=x.std(); env=np.minimum(t/.10,1)**1.5*np.minimum((1-t)/.55,1)**1.3; return x*env*np.clip(1+am*ro,0.1,3)
def mix(*a): n=max(len(x) for x in a); return sum(np.pad(x,(0,n-len(x))) for x in a)
nz=lambda x:x/np.sort(np.abs(x))[-len(x)//10:].mean()
Z=lambda i:L(f'z12/zombies-sound-pack/zombies/zombies/zombie-{i}.wav'); C={}
C['zgrowl']=[fin(Z(i),.22) for i in(1,15,18,20,21,23)]; C['zmoan']=[fin(rate(Z(i),.88),.20) for i in(16,17,19)]; C['zattack']=[fin(Z(i),.25) for i in(10,12,8,14)]; C['zhurt']=[fin(Z(i),.24) for i in(5,6,13,7)]; C['zdie']=[fin(mix(rate(Z(i),.8),.0*Z(i)),.24,fo=.25) for i in(9,2,4)]
sc=O+'z9/female-high-pitched-scream-sfx/screams_0.ogg'
C['screamF']=[fin(L('z8/female-scream-1/*.ogg'),.22,150,.2),fin(L(sc,.05,1.2),.17,150,.1),fin(L(sc,1.78,2.8),.17,150,.1),fin(L(HU+'SCREAM.wav'),.17,150,.1)]
U='z9/unleeched-sound-effects-pack/*/'; C['screamM']=[fin(L(U+f'{k}.wav'),.21,110,.2) for k in('scientist-scream1','scientist-scream2','scientist-scream3','military-scream1','military-scream3')]
ph='z8/please-help-somebody/*.ogg'; C['help']=[fin(L(ph,a,b),.20,130,.06) for a,b in((.36,2.0),(2.43,2.97),(3.37,4.95),(6.44,8.0),(8.32,8.9),(9.2,11.1))]
C['whimper']=[fin(L(HU+'scared-breathing.wav',a,b),.15,150,.08) for a,b in((.68,1.7),(2.02,3.5),(3.5,5.05),(9.65,11.28))]
fg='z8/female-hurt-grunts-groans/*.ogg'; C['biteF']=[fin(L(fg,a,b),.20,130,.1) for a,b in((.47,1.1),(2.07,2.7),(4.94,6.1),(7.33,8.1))]
C['biteM']=[fin(L(f'z12/15-vocal-male-strainhurtpainjump-sounds/slightscreams/slightscream-{i}.flac'),.20,110) for i in('05','06','10','14')]
sn=[nz(L(f'z9/gorilla-sounds/gorilla/ogg/gorilla_snarl_0{i}.ogg')) for i in(1,2,3,4)]
C['hiss']=[fin(mix(hiss(1.25,1,.35,1),.10*rate(sn[3],.95)),.20,250),fin(mix(hiss(.95,1.12,.45,2),.12*rate(sn[0],1.05)),.20,250),fin(mix(hiss(1.45,.92,.40,3),.10*rate(sn[2],1)),.20,250)]
C['snarl']=[fin(mix(nz(sn[i]),.35*nz(hiss(.7,1.05,.5,9+i))),.24,120) for i in(0,1,3)]
C['vdie']=[fin(mix(rate(nz(L('z6/various-sound-effects-0/snd_enemyscream.wav')),.82),.5*nz(hiss(1.5,.9,.5,20))),.21,150,.3)]
wb=lambda i:L(f'z8/fleshy-bone-breaksnap-sfx/wet_breaks/Wet Break {i}.wav')
C['claw']=[fin(wb(i),.24,120,.1) for i in(1,2,5,9)]; C['bite']=[fin(mix(nz(L('z9/unleeched-sound-effects-pack/*/leech-bite.wav')),.6*nz(L('z9/7-eating-crunches/*/crunch.5.ogg'))),.24,120),fin(mix(nz(wb(4)),.5*nz(L('z9/7-eating-crunches/*/crunch.2.ogg'))),.24,120)]
sw='z11/liquid-bottle-drink-set/*/*/swallow-0'; C['gulp']=[fin(np.concatenate([nz(L(sw+'5.flac')),nz(L(sw+'1.flac'))]),.22,70),fin(L(HU+'drink-sip-and-swallow.wav',1.5,2.2),.22,70)]
kc='rj/sounds/lavender-cc0-sounds/kenney_impactsounds/Audio/footstep_concrete_00'; C['step']=[fin(L(kc+f'{i}.ogg'),.20,60,.03) for i in range(5)]
wf='z9/large-wings-flap/wings_flap_large/*.ogg'; C['flap']=[fin(rate(L(wf,a,a+.42),1.35),.20,90,.08) for a in(.0,1.05,2.1)]
w=L('z3/windy-ambient-noise/*.ogg',40,54.0); n=2*SR; a=w[:-n].copy(); t=np.linspace(0,1,n); a[:n]=a[:n]*np.sqrt(t)+w[-n:]*np.sqrt(1-t); C['wind']=[a/np.sqrt((a**2).mean())*.12]
os.makedirs(D+'out',exist_ok=True); H=[]; blob=b''; allw=[]
for k,v in C.items():
    for i,x in enumerate(v):
        p=D+f'out/{k}{i}'; q=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ar','32000','-ac','1','-c:a','libmp3lame','-b:a','56k' if k!='wind' else '40k','-write_xing','1',p+'.mp3'],input=x.astype(np.float32).tobytes()); assert q.returncode==0; b=open(p+'.mp3','rb').read(); H.append([k,len(blob),len(b)]); blob+=b
    print(k,[round(len(x)/SR,2) for x in v],'peak',round(max(np.abs(x).max() for x in v),2)); allw.append((k,v))
h=json.dumps(H,separators=(',',':')).encode(); h+=b' '*(-len(h)%4); open('/home/user/wizard-repo/vampire-sounds.bin','wb').write(struct.pack('<I',len(h))+h+blob); print(len(H),'clips',4+len(h)+len(blob))
from PIL import Image,ImageDraw # spectrum pictures, to look at what I cannot hear
W=Image.new('L',(1500,1240)); d=ImageDraw.Draw(W); 
for r,(k,v) in enumerate(allw):
    x=0; d.text((2,r*62+2),k,fill=255)
    for c in v[:5]:
        c=c[:int(1.7*SR)]; m=max(1,(len(c)-1024)//300); F=np.stack([np.abs(np.fft.rfft(np.pad(c[i*300:i*300+1024],(0,max(0,1024-len(c[i*300:i*300+1024]))))*np.hanning(1024)))[:232] for i in range(m)],1)[::-1]; F=np.clip((20*np.log10(F+1e-3)+20)*4.5,0,255).astype(np.uint8); W.paste(Image.fromarray(F).resize((max(4,m),58)),(70+x,r*62+2)); x+=int(1.7*SR/300)+14
W.save(D+'spec.png')
