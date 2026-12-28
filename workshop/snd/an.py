import subprocess,sys,numpy as np,glob,re,concurrent.futures as cf
def load(f,sr=22050): 
    r=subprocess.run(['ffmpeg','-v','error','-nostdin','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32)
def an(f):
    x=load(f); 
    if len(x)<800: return f,None
    n=len(x)//441; e=np.sqrt((x[:n*441].reshape(n,441)**2).mean(1)); pk=e.max(); on=e>pk*.12; seg=np.flatnonzero(np.diff(np.r_[0,on,0])); 
    k=int(e.argmax())*441; w=x[max(0,k-2048):k+2048]; w=np.pad(w,(0,4096-len(w)))*np.hanning(4096); P=np.abs(np.fft.rfft(w)); fr=np.fft.rfftfreq(4096,1/22050); cen=(P*fr).sum()/P.sum(); ac=np.fft.irfft(np.abs(np.fft.rfft(w,8192))**2); lo,hi=22050//900,22050//55; j=lo+ac[lo:hi].argmax(); flat=np.exp(np.log(P[20:]+1e-9).mean())/P[20:].mean()
    return f,(len(x)/22050,on.sum()*.02,np.abs(x).max(),pk,cen,22050/j,ac[j]/ac[0],flat,len(seg)//2)
if __name__=='__main__':
    pat=re.compile(sys.argv[1]); fs=[f for f in sorted(glob.glob('src/z*/**/*.*',recursive=True)) if pat.search(f) and re.search(r'\.(ogg|wav|flac|mp3)$',f)]
    with cf.ThreadPoolExecutor(4) as ex:
        for f,a in ex.map(an,fs): print('/'.join([f.split('/')[1],f.split('/')[2][:22],f.split('/')[-1][:44]]),'-' if a is None else 'len %.2f on %.2f peak %.2f rms %.3f cen %d f0 %d per %.2f flat %.2f seg %d'%a)
