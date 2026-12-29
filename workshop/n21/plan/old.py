import sys; sys.path.insert(0,'/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n21/plan'); from course import *
sin,cos=np.sin,np.cos; th=np.linspace(0,2*np.pi,8001)[:-1]
F={'mushroom':292+50*sin(4*th+.9)+25*sin(7*th+2)+7*sin(12*th+.5),'mega':272+44*sin(2*th+.4)+30*sin(3*th+2)+8*sin(8*th+1),'desert':262+58*sin(2*th+1.1)+24*sin(5*th+.3)+8*sin(11*th+2.2),'forest':262+54*sin(3*th+.4)+20*sin(5*th+1.3)+7*sin(9*th+2)}
for n,r in F.items():
    X,L=resample(np.stack([cos(th)*r,sin(th)*r],1),1.); N=len(X); T=tangent(X); A=np.arctan2(T[:,0],T[:,1]); d=np.degrees(np.abs(np.angle(np.exp(1j*(np.roll(A,-24)-A)))))
    G=[(round(float(d[g+10:g+130].max()),1),g) for g in range(140,N-190,150)]; G.sort(); took=[]
    for b,g in G:
        if len(took)<5 and all(abs(g-t[1])>160 for t in took): took.append((b,g))
    print(n,N,'taken for ramps [largest bend in 24 m, gate]',took,'| all',sorted(b for b,g in G))
