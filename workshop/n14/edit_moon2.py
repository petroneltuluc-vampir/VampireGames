p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/cc/moon.cpp'; t=open(p).read()
R=[
# spikes of the brows: broader, swept back. Hollow cheeks deeper. The woman's mouth: cold, not grumpy
("B(V(.77f,9.27f,.80f),V(.86f,9.43f,.52f),V(.95f,9.74f,.18f),.036f*w,.004f,.05f,10);","B(V(.72f,9.22f,.86f),V(.88f,9.40f,.50f),V(1.00f,9.72f,.02f),.054f*w,.004f,.055f,12);"),
("V(.36f,7.97f+up,1.47f),.080f*w,.052f*w,0,8),.10f);","V(.36f,7.97f+up,1.47f),.100f*w,.056f*w,0,8),.085f);"),
("V(.285f,7.86f+up*.3f,1.330f),.018f,.008f,0,6),.030f); }","FEM?V(.262f,7.92f,1.390f):V(.285f,7.86f,1.330f),FEM?.012f:.018f,.006f,0,6),.030f); }"),
# ears: longer, two more spikes under them
("static Petal EAR; static std::vector<Petal> SH;","static Petal EAR,EA2,EA3; static Poly Pea2,Pea3; static std::vector<Petal> SH;"),
# light in the cracks of the skull
("stone(A,St,q,.105f,.165f,.030f,.30f);","if(fabsf(hd)<.20f) for(auto&w:WS) A.add(GLOW,w.d(q)+.0125f); spikes(A,q); stone(A,St,q,.105f,.165f,.030f,.30f);"),
("for(auto&w:WG) A.add(GOLD,w.d(q)); for(auto&w:VI) A.add(GOLD,w.d(p));","if(fabsf(hd)<.20f) for(auto&w:WS) A.add(GLOW,w.d(q)+.0125f); spikes(A,q); for(auto&w:WG) A.add(GOLD,w.d(q)); for(auto&w:VI) A.add(GOLD,w.d(p));"),
("static void falxMap(Acc&A,V p){","""static void spikes(Acc&A,V q){ for(const Petal*e:{&EA2,&EA3}){ float c,z; V u; if(e->at(q,c,z,u)){ float L=e->R; float th=.044f*(1-.6f*cl(u.y/L)); A.add(SKIN,smax(fabsf(z)-th,c,.04f)*.8f,.05f); A.add(SKIN2,smax(fabsf(z-th*.7f)-.024f,c+.045f,.03f)*.8f); A.add(GOLD,rnd(c+.020f,z-th*.95f,.017f*(1-.5f*cl(u.y/L)))*.8f); } else A.add(SKIN,c+.2f); } }
static C2 EB1({V(.115f,8.690f),V(.33f,8.770f),V(.56f,8.92f),V(.84f,9.24f)},.128f,.55f,.04f),ST1({V(.42f,8.64f),V(.47f,8.42f),V(.36f,8.12f),V(.29f,7.80f)},.040f,.9f,.10f),ST2({V(.58f,8.80f),V(.645f,8.52f),V(.56f,8.22f)},.028f,.8f,.10f),MO1({V(-.215f,8.045f),V(-.10f,8.085f),V(0,8.095f),V(.10f,8.085f),V(.215f,8.045f)},.010f,.3f,.3f);
// war paint in front view: 1 in the dark places round the eyes and in the stripes on the cheeks
static float war(V q,float n){ if(q.z<.35f) return 0; float up=FEM?-.045f:0.f,r,e=EB1.d(q.x,q.y-up,&r); float m=ss(.022f,-.030f,e-r*1.02f+.05f*(n-.5f)); e=ST1.d(q.x,q.y-up,&r); m=max(m,.94f*ss(.012f,-.012f,e-r+.03f*(n-.5f))); e=ST2.d(q.x,q.y-up,&r); m=max(m,.90f*ss(.010f,-.010f,e-r+.03f*(n-.5f))); return m*ss(.35f,.60f,q.z); }
static void falxMap(Acc&A,V p){"""),
# ---- paint of the man
("k=mix(k,RGB(40,28,62),.88f*ss(.23f,.13f,dd)*ss(.9f,1.1f,p.z)); float lip=","(void)dd; k=mix(k,RGB(20,13,34),.93f*war(q,g)); float lip="),
("k=mix(RGB(150,146,158),RGB(112,106,124),ss(.36f,.66f,f));","k=mix(RGB(140,137,152),RGB(94,90,110),ss(.36f,.66f,f));"),
("k=mix(k,RGB(92,72,92),.75f*lip);","k=mix(k,RGB(52,38,58),.85f*lip);"),
("if(m==SUIT){ V k=mix(RGB(176,170,186),RGB(136,128,150),ss(.34f,.66f,f)); return k*mixf(.85f,1.08f,g); } if(m==GOLD) return RGB(226,168,96)","if(m==SUIT){ V k=mix(RGB(92,86,112),RGB(48,43,64),ss(.34f,.66f,f)); return k*mixf(.80f,1.12f,g); } if(m==GOLD) return RGB(226,168,96)"),
# ---- paint of the woman
("k=mix(k,RGB(74,40,116),.80f*ss(.205f,.105f,dd)*ss(.9f,1.1f,p.z)); float lip=","(void)dd; k=mix(k,RGB(34,14,60),.93f*war(q,g)); float lip="),
("k=mix(k,RGB(112,42,98),.88f*lip);","k=mix(k,RGB(58,14,54),.93f*lip);"),
("if(m==SHIRT){ float h=ss(6.3f,8.1f,p.y); V k=mix(RGB(98,62,158),RGB(204,196,222),h*.9f+.1f*g); return k*mixf(.85f,1.08f,g); } if(m==EYE){ float n=fbm((p-PE)*9.f+V(2,5,1)); return mix(RGB(236,232,250),RGB(150,146,196),ss(.42f,.62f,n)); }","if(m==SHIRT){ float h=ss(6.3f,8.6f,p.y); V k=mix(RGB(52,30,92),RGB(150,136,184),ss(.0f,.55f,h)*.9f+.1f*g); k=mix(k,RGB(26,12,44),.92f*ss(.62f,.98f,h)); return k*mixf(.82f,1.10f,g); } if(m==EYE) return RGB(9,6,16);"),
("if(m==SUIT){ V k=mix(RGB(204,196,216),RGB(164,152,190),ss(.34f,.66f,f)); return k*mixf(.88f,1.08f,g); }","if(m==SUIT){ V k=mix(RGB(116,102,146),RGB(62,50,88),ss(.34f,.66f,f)); return k*mixf(.82f,1.12f,g); }"),
# ---- the crescent: sharper horns; between them a black moon in a burning ring
("A.add(EYE,ball(p,PE,.150f)); }","A.add(EYE,ball(p,PE,.172f)); A.add(GLOW,torus(p,PE,nrm(V(0,.10f,1.f)),.186f,.0125f)); }"),
("const float R=.60f,Cy=10.66f; for(int i=0;i<=6;i++){ float a=2.42f*i/6;","const float R=.66f,Cy=10.72f; for(int i=0;i<=6;i++){ float a=2.52f*i/6;"),
("{.33f,.325f,.29f,.225f,.15f,.075f,.009f}); CI=","{.33f,.325f,.285f,.205f,.122f,.056f,.006f}); CI="),
("{.205f,.20f,.165f,.115f,.060f,.020f,.004f}); PE=V(0,10.84f,CZ0+CT*(10.84f-CY0)); }","{.205f,.20f,.160f,.100f,.045f,.012f,.003f}); PE=V(0,10.86f,CZ0+CT*(10.86f-CY0)); }"),
("Pear=symP({V(0,-.12f),V(.15f,.02f),V(.205f,.25f),V(.17f,.55f),V(.09f,.92f),V(0,1.30f)},8); EAR=Petal(V(.61f,8.46f,.38f),V(.62f,.52f,-.92f),V(.86f,-.08f,.52f),&Pear,.10f,-.55f);",
 "Pear=symP({V(0,-.12f),V(.15f,.02f),V(.200f,.25f),V(.155f,.60f),V(.080f,1.06f),V(0,1.62f)},8); EAR=Petal(V(.61f,8.46f,.38f),V(.62f,.52f,-.92f),V(.86f,-.08f,.52f),&Pear,.10f,-.55f); Pea2=scaleP(Pear,.62f,.66f); Pea3=scaleP(Pear,.44f,.56f); EA2=Petal(V(.60f,8.30f,.26f),V(.60f,.10f,-.95f),V(.86f,-.04f,.52f),&Pea2,.14f,-.7f); EA3=Petal(V(.56f,8.14f,.18f),V(.50f,-.24f,-.90f),V(.88f,-.02f,.46f),&Pea3,.18f,-.8f);"),
# the collar: seven long blades in place of petals
("Plot=symP({V(0,-.30f),V(.36f,-.05f),V(.55f,.42f),V(.50f,.92f),V(.26f,1.34f),V(0,1.66f)},8); VC={C2({V(.0f,-.30f),V(.0f,.6f),V(.0f,1.66f)},.022f,.9f,.4f),C2({V(.04f,-.25f),V(.22f,.20f),V(.25f,.80f),V(.0f,1.66f)},.018f,.9f,.4f)};",
 "Plot=symP({V(0,-.30f),V(.30f,-.05f),V(.415f,.42f),V(.33f,.98f),V(.165f,1.58f),V(0,2.26f)},8); VC={C2({V(.0f,-.30f),V(.0f,.8f),V(.0f,2.26f)},.024f,.9f,.3f),C2({V(.04f,-.25f),V(.17f,.24f),V(.165f,.98f),V(.0f,2.26f)},.016f,.9f,.3f)};"),
("CO={Petal(V(.0f,6.45f,-.50f),V(0,1,-.10f),V(0,.10f,1),&Plot,-.03f,.30f),Petal(V(.62f,6.42f,-.42f),V(.42f,1,-.14f),V(-.22f,.12f,1),&Plot,-.04f,.32f),Petal(V(1.10f,6.34f,-.26f),V(.92f,.96f,-.16f),V(-.42f,.15f,1),&Plot,-.05f,.34f)}; }",
 "CO={Petal(V(.0f,6.45f,-.52f),V(0,1,-.10f),V(0,.10f,1),&Plot,-.02f,.40f),Petal(V(.44f,6.44f,-.47f),V(.24f,1,-.12f),V(-.14f,.11f,1),&Plot,.02f,.42f),Petal(V(.84f,6.38f,-.36f),V(.56f,1.f,-.14f),V(-.30f,.13f,1),&Plot,.05f,.44f),Petal(V(1.18f,6.28f,-.20f),V(1.02f,.90f,-.16f),V(-.46f,.16f,1),&Plot,.07f,.46f)}; }"),
# ---- the man's crest, ears and shoulder shells: longer and sharper, barbs on the outer edge, three on each side
("V(0,10.66f,-1.06f),V(0,11.06f,-.90f),V(0,11.24f,-.48f)},{.52f,.44f,.25f,.130f,.062f,.008f},{.62f,.60f,.44f,.27f,.135f,.010f},120); EAR=Petal(V(.60f,8.52f,.36f),V(.60f,.30f,-.95f),V(.86f,.05f,.52f),&Pear,.085f,-.55f);",
 "V(0,10.68f,-1.08f),V(0,11.12f,-.88f),V(0,11.34f,-.30f)},{.52f,.44f,.25f,.125f,.055f,.006f},{.62f,.60f,.43f,.26f,.125f,.007f},120); EAR=Petal(V(.60f,8.52f,.36f),V(.60f,.34f,-.95f),V(.86f,.05f,.52f),&Pear,.085f,-.55f); Pea2=scaleP(Pear,.60f,.62f); Pea3=scaleP(Pear,.42f,.52f); EA2=Petal(V(.60f,8.34f,.24f),V(.56f,-.06f,-.95f),V(.86f,.0f,.52f),&Pea2,.12f,-.7f); EA3=Petal(V(.56f,8.17f,.16f),V(.46f,-.38f,-.90f),V(.88f,.0f,.46f),&Pea3,.16f,-.8f);"),
("Pear=symP({V(0,-.12f),V(.17f,.02f),V(.235f,.28f),V(.19f,.62f),V(.10f,1.05f),V(0,1.52f)},8);","Pear=symP({V(0,-.12f),V(.17f,.02f),V(.225f,.28f),V(.175f,.68f),V(.090f,1.24f),V(0,1.90f)},8);"),
("Pcr=joinP({{V(-.46f,-.10f),V(-.20f,-.42f),V(.20f,-.46f),V(.56f,-.22f),V(.74f,.28f),V(.62f,.86f),V(.28f,1.32f),V(-.30f,1.66f)},{V(-.30f,1.66f),V(-.02f,1.26f),V(.08f,.86f),V(-.04f,.46f),V(-.46f,-.10f)}},6);",
 "Pcr=joinP({{V(-.46f,-.10f),V(-.20f,-.42f),V(.20f,-.46f),V(.58f,-.22f),V(.74f,.24f),V(1.02f,.70f)},{V(1.02f,.70f),V(.70f,.72f),V(.60f,.98f),V(.74f,1.40f)},{V(.74f,1.40f),V(.42f,1.34f),V(.20f,1.72f),V(-.06f,2.02f),V(-.52f,2.34f)},{V(-.52f,2.34f),V(-.16f,1.80f),V(.02f,1.28f),V(.02f,.80f),V(-.12f,.36f),V(-.46f,-.10f)}},6);"),
("VS={C2({V(.0f,-.40f),V(.34f,.20f),V(.36f,.80f),V(-.30f,1.66f)},.026f,.9f,.4f),C2({V(-.24f,-.36f),V(.14f,.24f),V(.22f,.80f),V(-.30f,1.66f)},.018f,.9f,.4f)};",
 "VS={C2({V(.0f,-.40f),V(.34f,.24f),V(.34f,1.00f),V(.10f,1.66f),V(-.52f,2.34f)},.026f,.9f,.3f),C2({V(.36f,.10f),V(.62f,.42f),V(1.02f,.70f)},.018f,.7f,.3f),C2({V(.36f,.72f),V(.50f,1.04f),V(.74f,1.40f)},.016f,.7f,.3f)};"),
("SK={1.f,.78f}; Pcr2=scaleP(Pcr,.78f); SH={Petal(V(1.34f,6.62f,-.24f),V(.20f,1.f,-.16f),V(.34f,.06f,.92f),&Pcr,.07f,-.38f),Petal(V(1.98f,6.52f,-.10f),V(.56f,1.f,-.14f),V(.22f,.05f,.95f),&Pcr2,.06f,-.40f)};",
 "SK={1.f,.80f,.60f}; Pcr2=scaleP(Pcr,.80f); static Poly Pcr3; Pcr3=scaleP(Pcr,.60f); SH={Petal(V(1.30f,6.62f,-.26f),V(.16f,1.f,-.18f),V(.34f,.06f,.92f),&Pcr,.05f,-.38f),Petal(V(1.92f,6.52f,-.12f),V(.50f,1.f,-.16f),V(.22f,.05f,.95f),&Pcr2,.05f,-.40f),Petal(V(2.42f,6.28f,.02f),V(.98f,.86f,-.12f),V(.10f,.05f,.98f),&Pcr3,.06f,-.42f)};"),
# the woman's cracks glow too: export
("{SKIN,SKIN2,EYE,SUIT,SHIRT,CAPE,DARK,GOLD,GEM},\"out/\"+n,NAMES); return 0; }","{SKIN,SKIN2,EYE,SUIT,SHIRT,CAPE,DARK,GOLD,GEM,GLOW},\"out/\"+n,NAMES); return 0; }"),
]
for a,b in R: assert t.count(a)==1,(t.count(a),a[:110]); t=t.replace(a,b)
open(p,'w').write(t)
