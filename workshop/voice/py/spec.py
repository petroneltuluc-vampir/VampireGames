# spectrogram pictures with pitch, to see where the sounds are: spec.py out.png a.wav b.wav ...
import soundfile as sf, numpy as np, pyworld as pw, sys, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fs_=sys.argv[2:]; f,ax=plt.subplots(len(fs_),1,figsize=(13,3.1*len(fs_)),squeeze=False)
for a,p in zip(ax[:,0],fs_):
    y,fs=sf.read(p); y=(y.mean(1) if y.ndim>1 else y).astype(float); a.specgram(y,NFFT=512,Fs=fs,noverlap=440,cmap='magma',vmin=-120,vmax=-20); q,t=pw.harvest(y,fs,f0_floor=50,f0_ceil=500); a.plot(t,np.where(q>0,q*8,np.nan),'c',lw=1.6); a.set_ylim(0,6000); a.set_xticks(np.arange(0,len(y)/fs,.1)); a.tick_params(labelsize=7); a.set_title(p.split('/')[-1],fontsize=8)
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=70)
