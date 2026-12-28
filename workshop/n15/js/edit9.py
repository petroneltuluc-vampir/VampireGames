p='canyon.src.js'; t=open(p).read()
old="  return { flag: true, free,"; assert t.count(old)==1
t=t.replace(old,"  return { flag: true, groups: { floor: BLOW, tabN: BTAB[0], tabS: BTAB[1] }, free,"); open(p,'w').write(t)
p='../py/compose.py'; t=open(p).read()
old="R=6. # texels of the big picture = 1.5 m\nfor q in J['sheets']:\n    a=np.frombuffer(open(S+'bake/%s.bin'%N,'rb').read(),np.float32,q['L'][1],q['L'][0]).reshape(-1,2); x0,x1=int(round(a[:,0].min()*W-.5)),int(round(a[:,0].max()*W+.5)); y0,y1=int(round(a[:,1].min()*H-.5)),int(round(a[:,1].max()*H+.5)); whole=x1-x0>=W-1; q['box']=(x0,y0,x1,y1)"
assert t.count(old)==1
new='''R=6. # texels of the big picture = 1.5 m
# several nets that share one part of the light picture (seen from above) are done together. Where no net lies, the nearest light is used
raw=open(S+'bake/%s.bin'%N,'rb').read(); from PIL import ImageDraw; J['sheets'],allq=[q for q in J['sheets'] if not q.get('group')],J['sheets']
for g,(bx,by,bw,bh) in J.get('groups',{}).items():
    m2=Image.new('L',(W2,H2)); m1=Image.new('L',(W//2,H//2)); d2,d1=ImageDraw.Draw(m2),ImageDraw.Draw(m1)
    for q in allq:
        if q.get('group')!=g: continue
        a=np.frombuffer(raw,np.float32,q['L'][1],q['L'][0]).reshape(-1,2); F=np.frombuffer(raw,np.int32,q['I'][1],q['I'][0]).reshape(-1,3)
        for tri in a[F]: d2.polygon([(float(u*W2-.5),float(v*H2-.5)) for u,v in tri],fill=1); d1.polygon([(float(u*W/2-.5),float(v*H/2-.5)) for u,v in tri],fill=1)
    J['sheets'].append({'name':g,'whole':(int(bx),int(by),int(np.ceil(bx+bw)),int(np.ceil(by+bh))),'m2':np.asarray(m2)>0,'m1':np.asarray(m1)>0})
for q in J['sheets']:
    if 'whole' in q: # fill the gaps first
        x0,y0,x1,y1=q['box']=q['whole']; x1=min(x1,W); y1=min(y1,H); q['box']=(x0,y0,x1,y1); whole=False
        s2=np.s_[y0*2:y1*2,x0*2:x1*2]; i=nd.distance_transform_edt(~q['m2'][s2],return_distances=False,return_indices=True); sun[s2]=sun[s2][i[0],i[1]]; nl[s2]=nl[s2][i[0],i[1]]
        s1=np.s_[y0//2:(y1+1)//2,x0//2:(x1+1)//2]; i=nd.distance_transform_edt(~q['m1'][s1],return_distances=False,return_indices=True); amb[s1]=amb[s1][i[0],i[1]]
    else: a=np.frombuffer(raw,np.float32,q['L'][1],q['L'][0]).reshape(-1,2); x0,x1=int(round(a[:,0].min()*W-.5)),int(round(a[:,0].max()*W+.5)); y0,y1=int(round(a[:,1].min()*H-.5)),int(round(a[:,1].max()*H+.5)); whole=x1-x0>=W-1; q['box']=(x0,y0,x1,y1)'''
t=t.replace(old,new); open(p,'w').write(t); print('ok')
