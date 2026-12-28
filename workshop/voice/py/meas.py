import soundfile as sf, numpy as np, pyworld as pw, sys
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/voice/raw/'
for v in 'fenrir onyx michael adam daniel fable george lewis alex nicola'.split():
    o=[v.ljust(8)]
    for k in 'bcdf':
        y,fs=sf.read(S+v+'-'+k+'.wav'); y=y.astype(float); f,t=pw.harvest(y,fs,f0_floor=50,f0_ceil=400); q=f[f>0]; Y=np.abs(np.fft.rfft(y))**2; fr=np.fft.rfftfreq(len(y),1/fs); b=lambda a,c:10*np.log10(Y[(fr>=a)&(fr<c)].sum()+1e-9); o.append('%s: %.2fs f0 %3.0f (%3.0f-%3.0f) tilt %5.1f'%(k,len(y)/fs,np.median(q),np.percentile(q,5),np.percentile(q,95),b(1000,4000)-b(80,1000)))
    print(' | '.join(o))
