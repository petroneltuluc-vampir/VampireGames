# how much softer is an in-between picture than a calculated one? high frequencies in the church and in the man
import sys,os,time; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/'; sys.path.insert(0,S+'film/py'); F=[int(x) for x in sys.argv[1:]]; sys.argv=['x',S+'film/f/z','/tmp/none','0','1','1']; import comp,mid,numpy as np,cv2
hf=lambda a,k: (a-cv2.GaussianBlur(a,(0,0),k))
for f in F:
    t=time.time(); r=comp.calm(f); D,m,M,fv=comp.load(f)[1:]; p=mid.between((comp.calm(f-1),)+tuple(comp.load(f-1)[1:]),(comp.calm(f+1),)+tuple(comp.load(f+1)[1:])); g=comp.lum; man=m>.9; ch=m<.05
    for nm,q in(('church',ch),('man',man)):
        e=lambda a,k:float(np.sqrt((hf(g(a),k)[q]**2).mean())); print(f,nm,'0.9px: real %.5f mid %.5f ratio %.3f   2px: ratio %.3f'%(e(r,.9),e(p[0],.9),e(p[0],.9)/e(r,.9),e(p[0],2.)/e(r,2.)),end=' | ')
        for a in(.2,.35,.5): z=p[0]+a*(p[0]-cv2.GaussianBlur(p[0],(0,0),.9)); print('SH%.2f %.3f'%(a,e(z,.9)/e(r,.9)),end=' ')
        print()
    print('time %.1f'%(time.time()-t),flush=True)
