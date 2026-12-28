# exact replacements: every old text must stand in the file exactly once
import sys
F='/home/user/wizard-repo/vampire.html'
class Ed:
    def __init__(s): s.t=open(F,encoding='utf-8').read(); s.n=0; s.bad=[]
    def r(s,a,b,count=1):
        c=s.t.count(a)
        if c!=count: s.bad.append((c,a[:110])); return
        s.t=s.t.replace(a,b); s.n+=1
    def block(s,a,b,new,keep=True): # everything from a (included) up to b; keep: b stays
        i=s.t.find(a); j=s.t.find(b,i+len(a)) if i>=0 else -1
        if i<0 or j<0 or s.t.count(a)!=1: s.bad.append((s.t.count(a),'block '+a[:80]+' .. '+b[:40])); return
        s.t=s.t[:i]+new+s.t[j if keep else j+len(b):]; s.n+=1
    def done(s):
        if s.bad:
            for c,a in s.bad: print('NOT %d times but %d: %s'%(1,c,a))
            sys.exit(1)
        open(F,'w',encoding='utf-8').write(s.t); print(s.n,'changes written')
