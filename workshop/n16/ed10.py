B='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/'
def edit(f,L):
    t=open(B+f).read()
    for a,b in L:
        assert t.count(a)==1,(f,t.count(a),a[:100]); t=t.replace(a,b)
    open(B+f,'w').write(t)
edit('cc/cube.cpp',[
 ("a<.93f?.062f:.098f","a<.95f?.054f:.078f"),
 ("if(m==STEEL){ V k=RGB(78,80,84)*mixf(.65f,1.15f,n2); k=mix(k,RGB(96,62,42),.45f*ss(.52f,.70f,n)); return k; }","if(m==STEEL){ V k=RGB(44,44,47)*mixf(.65f,1.15f,n2); k=mix(k,RGB(70,46,32),.55f*ss(.52f,.70f,n)); return k; }"),
 ("k=.06f+.62f*ss(.46f,.72f,ray); if(r>.50f&&r<.588f) k=.08f+.70f*br*br*br+.30f*ss(.50f,.72f,ray); if(r>.61f) k=(.12f+.75f*ss(.46f,.68f,ray))","k=.03f+.55f*ss(.48f,.72f,ray); if(r>.50f&&r<.588f) k=.05f+.60f*br*br*br+.26f*ss(.52f,.72f,ray); if(r>.61f) k=(.06f+.66f*ss(.48f,.70f,ray))"),
 ("return lit(.26f+.30f*ss(.46f,.64f,ray)","return lit(.20f+.24f*ss(.46f,.64f,ray)")])
edit('py/v_cube.py',[("vmats.glow('glow',3.4,.0),gem=lambda:vmats.litglass('gem',1.6)","vmats.glow('glow',2.7,.0),gem=lambda:vmats.litglass('gem',1.5)"),("*1.16,1.5,(.10,.80,1.),.16)","*1.16,1.2,(.10,.80,1.),.16)")])
edit('py/vmats.py',[("c1=g.mix(g.mul(g.ss(.60,.72,n3),.45),c1,(.20,.195,.185)); c1=g.mix(g.mul(w,.72),c1,(.34,.33,.31));","c1=g.mix(g.mul(g.ss(.58,.76,n3),.32),c1,(.17,.166,.158)); c1=g.mix(g.mul(w,.60),c1,(.27,.262,.248));"),
 ("c1=g.mix(g.mul(w,.85),c1,(.60,.62,.64)); c1=g.mix(g.mul(d,.92),c1,(.006,.005,.005)); r=g.add(rough,","c1=g.mix(g.mul(w,.75),c1,(.42,.41,.40)); c1=g.mix(g.mul(d,.92),c1,(.006,.005,.005)); r=g.add(rough+.08,")])
print('ok')
