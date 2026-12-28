B='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/'
def ed(p,R):
    t=open(B+p).read()
    for a,b in R: assert t.count(a)==1,(p,t.count(a),a[:110]); t=t.replace(a,b)
    open(B+p,'w').write(t)
# ---------------- moon: ear spikes sit on the head, the man's skin a little lighter
ed('cc/moon.cpp',[
 ("EA2=Petal(V(.60f,8.30f,.26f),V(.60f,.10f,-.95f),V(.86f,-.04f,.52f),&Pea2,.14f,-.7f); EA3=Petal(V(.56f,8.14f,.18f),V(.50f,-.24f,-.90f),V(.88f,-.02f,.46f),&Pea3,.18f,-.8f);",
  "EA2=Petal(onto(H,V(.95f,8.30f,.24f),-.055f),V(.60f,.12f,-.95f),V(.86f,-.04f,.52f),&Pea2,.14f,-.7f); EA3=Petal(onto(H,V(.95f,8.16f,.14f),-.055f),V(.54f,-.20f,-.90f),V(.88f,-.02f,.46f),&Pea3,.18f,-.8f); printf(\"ears %.3f %.3f %.3f  %.3f %.3f %.3f\\n\",EA2.o.x,EA2.o.y,EA2.o.z,EA3.o.x,EA3.o.y,EA3.o.z);"),
 ("EA2=Petal(V(.60f,8.34f,.24f),V(.56f,-.06f,-.95f),V(.86f,.0f,.52f),&Pea2,.12f,-.7f); EA3=Petal(V(.56f,8.17f,.16f),V(.46f,-.38f,-.90f),V(.88f,.0f,.46f),&Pea3,.16f,-.8f);",
  "EA2=Petal(onto(H,V(.95f,8.34f,.22f),-.055f),V(.58f,.02f,-.95f),V(.86f,.0f,.52f),&Pea2,.12f,-.7f); EA3=Petal(onto(H,V(.95f,8.19f,.12f),-.055f),V(.52f,-.30f,-.90f),V(.88f,.0f,.46f),&Pea3,.16f,-.8f); printf(\"ears %.3f %.3f %.3f  %.3f %.3f %.3f\\n\",EA2.o.x,EA2.o.y,EA2.o.z,EA3.o.x,EA3.o.y,EA3.o.z);"),
 ("k=mix(RGB(140,137,152),RGB(94,90,110),ss(.36f,.66f,f));","k=mix(RGB(156,152,168),RGB(108,103,124),ss(.36f,.66f,f));"),
])
ed('py/moon.py',[
 ("'.17' if F_ else '.19'","'.16' if F_ else '.13'"),("L.energy=1.6;","L.energy=.9;"),("kf=.55,kr=1.30,ks=.72)","kf=.75 if F_ else 1.0,kr=1.25,ks=.78 if F_ else 1.0)"),("s.lashes(hair_mat('hairb',G,melanin=.98,red=.1,rnd=.1,rough=.3),up=.150,low=.045,n=120,r=.0022)","s.lashes(hair_mat('hairb',G,melanin=1.,red=.0,rnd=.05,rough=.5),up=.105,low=.0,n=110,r=.0030)"),
 ("2.6 if not F_ else 3.0)","2.6 if not F_ else 7.0)"),
])
# ---------------- stars: helmet with an angry edge, blades, thorns
ed('cc/star.cpp',[
 ("Y[]={8.60f,8.68f,8.87f,8.97f,8.88f,8.64f,8.36f,8.60f,8.60f,8.12f,7.66f,7.60f,7.58f,7.46f,7.38f,7.34f}; return tab(az,X,Y,16); }","Y[]={8.40f,8.49f,8.61f,8.75f,8.93f,9.00f,8.44f,8.02f,8.52f,8.12f,7.66f,7.60f,7.58f,7.46f,7.38f,7.34f}; return tab(az,X,Y,16); }"),
 ("static Blade FI2; static V side(V p)","static std::vector<Blade> BL,BS; static std::vector<Wire> HS; static Blade FI2; static V side(V p)"),
 ("if(!FEM&&!LO&&p.y>8.5f){ d=smin(d,FIN.d(p),.09f); d=smin(d,FI2.d(side(p)),.06f); } return d; }","if(!LO&&p.y>8.5f){ for(auto&b:BL) d=smin(d,b.d(p),.07f); if(!BS.empty()){ V s=side(p); for(auto&b:BS) d=smin(d,b.d(s),.05f); } } return d; }"),
 ("if(!FEM&&!LO&&p.y>8.9f){ float t,ph,v,rz; float b=FIN.d(p,&t,&ph,&v,&rz); float e=smax(fabsf(v+.03f*rz)-.57f*rz,(fabsf(t-.53f)-.33f)*2.9f,.05f); if(fabsf(b)<.15f){ A.add(SHIRT,smax(b-.012f,e,.012f)); A.add(GOLD,rnd(e,b-.008f,.021f)); } b=FI2.d(side(p),&t,&ph,&v,&rz); e=smax(fabsf(v+.02f*rz)-.52f*rz,(fabsf(t-.53f)-.30f)*2.3f,.04f); if(fabsf(b)<.12f){ A.add(CAPE,smax(b-.010f,e,.010f)); A.add(GOLD,rnd(e,b-.006f,.017f)); } }",
  "if(!LO&&p.y>8.8f){ float t,ph,v,rz; auto inl=[&](const Blade&B,V u,float w){ float b=B.d(u,&t,&ph,&v,&rz); if(fabsf(b)>.10f) return; float e=smax(fabsf(v)-w*rz,(fabsf(t-.56f)-.34f)*1.2f,.03f); A.add(SHIRT,smax(b-.009f,e,.010f)); A.add(GOLD,rnd(e,b-.005f,.013f)); }; for(auto&B:BL) inl(B,p,.50f); if(!BS.empty()){ V s=side(p); for(auto&B:BS) inl(B,s,.46f); } } for(auto&w:HS) A.add(METAL,w.d(q),.03f);"),
 ("FI2=Blade({V(0,9.00f,.96f),V(0,9.28f,.60f),V(0,9.46f,-.02f),V(0,9.46f,-.66f),V(0,9.34f,-1.24f)},{.024f,.038f,.042f,.032f,.020f,.005f},{.03f,.16f,.23f,.20f,.11f,.012f},80);",
  """FI2=Blade({V(0,9.00f,.96f),V(0,9.28f,.60f),V(0,9.46f,-.02f),V(0,9.46f,-.66f),V(0,9.34f,-1.24f)},{.024f,.038f,.042f,.032f,.020f,.005f},{.03f,.16f,.23f,.20f,.11f,.012f},80);
  { auto bl=[&](std::vector<Blade>&T,float y,float z,float y1,float z1,float w,float th){ V a(0,y,z),c(0,y1,z1),m=(a+c)*.5f+V(0,.10f,.09f)*len(c-a); T.push_back(Blade({a,m,c},{th,th*.72f,.004f},{w,w*.62f,.006f},22)); }; // a comb of blades
    if(!FEM){ bl(BL,9.02f,1.02f,9.72f,.98f,.150f,.040f); bl(BL,9.22f,.74f,10.22f,.44f,.190f,.046f); bl(BL,9.32f,.34f,10.58f,-.24f,.220f,.050f); bl(BL,9.32f,-.12f,10.50f,-1.00f,.210f,.048f); bl(BL,9.18f,-.52f,10.05f,-1.52f,.180f,.042f); bl(BS,9.10f,.62f,9.72f,.34f,.110f,.030f); bl(BS,9.16f,.22f,9.94f,-.24f,.130f,.034f); bl(BS,9.12f,-.22f,9.82f,-.84f,.120f,.032f); } }"""),
 # brow blades with a spike at the temple; cheek guards
 ("W(WG,{V(.62f,8.56f,1.02f),","W(WM,{V(.035f,8.53f,1.6f),V(.17f,8.70f,1.55f),V(.40f,8.88f,1.35f),V(.62f,9.05f,1.0f),V(.72f,9.16f,.74f)},.060f,.012f,.55f,.9f); HS.push_back(strand({onto(H,V(.72f,9.16f,.74f),-.01f),V(.86f,9.34f,.44f),V(FEM?.94f:1.02f,FEM?9.62f:9.72f,-.02f)},{.054f,.040f,.005f},20)); W(WG,{V(.62f,8.56f,1.02f),"),
 # ears: fins with long points in place of scallops
 ("float l=fabsf(sinf(3.1416f*i/M)); float R=(1.f-.16f*(t/1.32f)*(t/1.32f))*(1-.055f*(1-l))*(FEM?.98f:.86f);","float l=fabsf(cosf(3.1416f*i/M)); float R=(.66f+.62f*l*l*l)*(1.f+.16f*cosf((t-.10f)*1.2f)-.10f*(t/1.32f)*(t/1.32f))*(FEM?.94f:.92f);"),
 # the woman's star: a crown of rays
 ("Pstar={0,1.22f,.125f,.145f,.58f,0,.120f,-.125f,0,-.46f,-.120f,-.125f,-.58f,0,-.125f,.145f};","{ const float A[]={0,.46f,.94f,1.5708f,2.45f,3.14159f},L[]={1.42f,1.12f,.86f,.62f,.30f,.44f}; std::vector<V> h; for(int i=0;i<6;i++){ h.push_back(V(sinf(A[i])*L[i],cosf(A[i])*L[i],0)); if(i<5){ float a=(A[i]+A[i+1])*.5f,r=.175f; h.push_back(V(sinf(a)*r,cosf(a)*r,0)); } } Pstar.clear(); for(auto&v:h){ Pstar.push_back(v.x); Pstar.push_back(v.y); } for(int i=(int)h.size()-2;i>0;i--){ Pstar.push_back(-h[i].x); Pstar.push_back(h[i].y); } }"),
 ("Sdr=Seat(sk,V(0,8.45f,2.f),V(0,1,0),.006f);","(void)sk; Sdr=Seat(H,V(0,8.60f,2.f),V(0,1,0),.006f);"),
 # collars with thorns
 ("Pcol=FEM?joinP({{V(-.4f,8.72f),V(0,8.74f),V(.55f,8.68f),V(1.08f,8.44f),V(1.52f,7.98f),V(1.84f,7.40f),V(2.18f,6.84f),V(2.62f,6.34f),V(3.0f,5.95f)},{V(3.0f,5.95f),V(1.5f,5.75f),V(-.4f,5.75f)},{V(-.4f,5.75f),V(-.4f,8.72f)}},6):joinP({{V(-.4f,7.66f),V(0,7.68f),V(.60f,7.70f),V(1.10f,7.86f),V(1.50f,8.26f)},{V(1.50f,8.26f),V(1.74f,7.62f),V(2.06f,7.02f),V(2.46f,6.50f),V(2.95f,6.00f)},{V(2.95f,6.00f),V(1.5f,5.75f),V(-.4f,5.75f)},{V(-.4f,5.75f),V(-.4f,7.66f)}},6);",
  """{ std::vector<std::vector<V>> L; auto sp=[&](std::vector<V> K){ for(size_t i=0;i+2<K.size();i+=2){ V a=K[i],v=K[i+1],b=K[i+2]; L.push_back({a,V(mixf(a.x,v.x,.62f),mixf(a.y,v.y,.72f),0),v}); L.push_back({v,V(mixf(v.x,b.x,.38f),mixf(v.y,b.y,.28f),0),b}); } }; // tip, valley, tip ...
    if(FEM){ sp({V(-.52f,9.10f),V(-.26f,8.30f),V(0,9.30f),V(.26f,8.30f),V(.52f,9.10f),V(.80f,8.12f),V(1.06f,8.86f),V(1.32f,7.86f),V(1.56f,8.42f)}); L.push_back({V(1.56f,8.42f),V(1.76f,7.50f),V(2.10f,6.86f),V(2.60f,6.34f),V(3.0f,5.95f)}); L.push_back({V(3.0f,5.95f),V(1.5f,5.75f),V(-.52f,5.75f)}); L.push_back({V(-.52f,5.75f),V(-.52f,9.10f)}); }
    else { sp({V(-.40f,8.10f),V(0,7.60f),V(.40f,8.10f),V(.72f,7.66f),V(1.02f,8.56f),V(1.28f,7.86f),V(1.58f,9.02f)}); L.push_back({V(1.58f,9.02f),V(1.76f,7.90f),V(2.06f,7.08f),V(2.46f,6.50f),V(2.95f,6.00f)}); L.push_back({V(2.95f,6.00f),V(1.5f,5.75f),V(-.40f,5.75f)}); L.push_back({V(-.40f,5.75f),V(-.40f,8.10f)}); } Pcol=joinP(L,6); }"""),
 ("if(p.y<5.7f||p.y>9.2f) return;","if(p.y<5.7f||p.y>9.6f) return;"),
 # colours: cold white plates, everything between them dark
 ("V k=mix(RGB(232,236,246),RGB(198,208,228),ss(.38f,.66f,f)); return k*mixf(.90f,1.05f,g); }","V k=mix(RGB(226,232,246),RGB(172,184,212),ss(.38f,.66f,f)); return k*mixf(.86f,1.05f,g); }"),
 ("return mix(RGB(150,192,236),RGB(96,146,214),ss(.35f,.65f,f)); if(m==SUIT) return mix(RGB(206,212,226),RGB(164,174,200),g);","return mix(RGB(46,84,186),RGB(16,28,88),ss(.35f,.65f,f)); if(m==SUIT) return mix(RGB(66,76,112),RGB(26,32,60),g);"),
])
ed('py/star.py',[
 ("AY=[8.60,8.68,8.87,8.97,8.88,8.64,8.36,8.60,8.60,8.12,","AY=[8.40,8.49,8.61,8.75,8.93,9.00,8.44,8.02,8.52,8.12,"),
 ("yaw=float(E.get('YAW','.34' if F_ else '-.34')); pose=make_pose(yaw=yaw,pitch=.03 if F_ else .035,roll=-.045 if F_ else .03,body=-.12 if F_ else .12)","yaw=float(E.get('YAW','.28' if F_ else '-.30')); pose=make_pose(yaw=yaw,pitch=float(E.get('PITCH','.13')),roll=-.05 if F_ else .04,body=-.13 if F_ else .13)"),
 ("[8.10,8.14,8.21,8.33,8.52]","[8.05,8.12,8.22,8.38,8.62]"),("up=np.interp(x,[0,.10,.32,.55,.80],[.26,.18,.22,.24,.24])","up=np.interp(x,[0,.10,.32,.55,.80],[.34,.30,.32,.30,.20])"),("[.42,.36,.20,.24,.16,.12]","[.40,.30,.17,.20,.13,.05]"),("return ss(1.15,.35,u)*f","return ss(1.06,.74,u)*f"),
 ("col=col*(1-m*.72)+np.array(rgb('2a5cc8'))*m*.72","col=col*(1-m*.94)+np.array(rgb('0b1a58'))*m*.94"),
 ("col=col*(1-lid*.86)+np.array(rgb('0a1650'))*lid*.86","col=col*(1-lid*.92)+np.array(rgb('02040e'))*lid*.92"),
 ("rgb('6673dc') if F_ else rgb('98a6d6')","rgb('161a5c') if F_ else rgb('333d6c')"),
 ("rgb('f1f4fb') if F_ else rgb('e6ecf8')","rgb('e2e8f5') if F_ else rgb('d2dbee')"),
 ("(0,7.8,30.),rgb('2a72ff')","(.10,8.15,30.),rgb('2a72ff')"),("iris_r=.60,pupil=.30,inner=rgb('9fe0ff'),dark=rgb('030a34'),sclera=(.72,.82,1.),glow=1.0","iris_r=.62,pupil=.20,inner=rgb('d8f2ff'),dark=rgb('030a34'),sclera=(.010,.018,.060),glow=3.2"),
 ("lights(np.array([0,8.0,.5]),flip=F_);","""lights(np.array([0,8.0,.5]),flip=F_,kf=.60,kr=1.30,ks=.72)
for sd in 'lr': # the glowing eyes light the lids and the nose a little
    c,R=b.eyes[sd]; q=pose((c+np.array([0,-.03,R*1.9]))[None])[0]; L=bpy.data.lights.new('eye'+sd,'POINT'); L.energy=.8; L.color=(.35,.65,1.); L.shadow_soft_size=.05; o=bpy.data.objects.new('eye'+sd,L); o.location=q; bpy.context.collection.objects.link(o); o.visible_camera=False
"""),
])
