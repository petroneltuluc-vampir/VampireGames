# all house fronts as drawings -> cpic/<name>.png, and the finished small pictures for the game: ct/cx/<name>-<w>x<h>.npz    comic4.py [name ...]
import sys,os; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/ct/py'); from comic import *; import comic2,layers
WALL={0:'#b75243',1:'#a9a2b0',2:'#c99a4e',3:'#6b4152',4:'#b8a98b',5:'#6f7a86'}
def picture(n):
    if n in comic2.J: return comic2.J[n]()
    if n=='shutter': # the slats: a few thin lines
        p=front(n,tile=False); h,w=p['d'].shape; y,x=np.mgrid[0:h,0:w]/p['ppm']; m=(np.abs((y%.30)-.02)<.004)&(x>.29)&(x<2.71)&(y>.80)&(y<h/p['ppm']-.12); p['d']=np.minimum(p['d'],edt(~m).astype(np.float32)-.2); return p
    if n.startswith('shop'): return front(n,tile=False,sat=1.38)
    q=n[-1]; w=WALL[int(q)] if n[:-1] in('win','wall','edge') else None; t=n.startswith(('win','wall','tower','edge','plinth')); return front(n,wall=w,tile=t)
def make(n,w,h,look=False):
    p=picture(n); A,g=sheet(p,w,h); np.savez(S+f'cx/{n}-{w}x{h}.npz',A=(A*255+.5).astype(np.uint8),M=(np.clip(g,0,1)*255+.5).astype(np.uint8))
    if look: from PIL import Image; Image.fromarray((np.clip(preview(A,2),0,1)*255).astype(np.uint8)).save(S+f'cpic/{n}.png')
    print('front',n,w,h,flush=True)
if __name__=='__main__':
    want=set(sys.argv[1:])
    for _,items in layers.L:
        for n,(x0,y0,x1,y1) in items:
            if not want or n in want: make(n,x1-x0,y1-y0,True)
