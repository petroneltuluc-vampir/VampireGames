# the needle fighter, long version: writes cc/needle.cpp from cc/needle-1116.cpp
B='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/cc/'; t=open(B+'needle-1116.cpp').read()
def ed(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:140]); t=t.replace(a,b)
def line(start,new): # replaces a whole line by its beginning
    global t
    L=t.split('\n'); k=[i for i,l in enumerate(L) if l.startswith(start)]; assert len(k)==1,(len(k),start); L[k[0]]=new; t='\n'.join(L)
line('// ---- the needle fighter','// ---- the needle fighter, long: 8.3 long, 2.9 wide. A very long dark needle, a pale shell like bone, a black drop of glass, long lobes behind the cockpit, swept wings of web between thorns.  part 0: the ship, part 1: the wings')
line('static float wy(','static float wy(float x){ float a=max(x-.45f,0.f); return .024f-.025f*a-.105f*a*a; } // the wings bend down')
line('static const Hull BODY(','static const Hull BODY(.30f,{{5.40f,.000f,.0070f,.0070f,.35f,.15f,-.15f,.35f},{4.85f,.000f,.031f,.029f,.35f,.15f,-.15f,.35f},{4.15f,.001f,.060f,.054f,.35f,.15f,-.15f,.35f},{3.45f,.004f,.090f,.077f,.35f,.15f,-.15f,.35f},{2.85f,.008f,.120f,.096f,.35f,.15f,-.15f,.35f},{2.25f,.014f,.162f,.115f,.4f,.15f,-.2f,.35f},{1.70f,.012f,.245f,.150f,.45f,.15f,-.2f,.35f},{1.15f,.004f,.332f,.182f,.5f,.15f,-.2f,.35f},{.55f,.000f,.378f,.196f,.5f,.15f,-.2f,.35f},{-.05f,.004f,.366f,.196f,.5f,.15f,-.2f,.35f},{-.70f,.018f,.322f,.190f,.45f,.15f,-.2f,.35f},{-1.35f,.036f,.270f,.180f,.4f,.15f,-.2f,.35f},{-1.85f,.055f,.225f,.165f,.4f,.15f,-.2f,.35f},{-2.12f,.070f,.175f,.138f,.4f,.15f,-.2f,.35f}});')
line('static const Hull CAN(','static const Hull CAN(.30f,{{3.15f,.066f,.008f,.008f,.3f,.2f,-.2f,.3f},{2.70f,.100f,.072f,.046f,.3f,.2f,-.2f,.3f},{2.22f,.136f,.150f,.098f,.3f,.2f,-.2f,.3f},{1.74f,.166f,.224f,.158f,.3f,.2f,-.2f,.3f},{1.30f,.186f,.278f,.208f,.3f,.2f,-.2f,.3f},{.92f,.194f,.302f,.242f,.3f,.2f,-.2f,.3f},{.55f,.196f,.304f,.250f,.3f,.2f,-.2f,.3f},{.25f,.196f,.296f,.246f,.3f,.2f,-.2f,.3f}});')
line('static const Hull SEAT(','static const Hull SEAT(.040f,{{.84f,.078f,.140f,.030f,.8f,.3f,-.4f,.9f},{.60f,.068f,.192f,.044f,.8f,.3f,-.4f,.95f},{.28f,.078f,.192f,.050f,.8f,.3f,-.4f,.95f},{.14f,.100f,.178f,.050f,.8f,.3f,-.4f,.95f}});')
line('static const Tube F1(','static const Tube F1({V(.010f,.020f,4.30f),V(.034f,.044f,3.62f),V(.080f,.076f,2.98f),V(.168f,.116f,2.38f),V(.276f,.156f,1.80f),V(.350f,.186f,1.25f),V(.374f,.204f,.70f),V(.350f,.220f,.15f),V(.288f,.246f,-.45f),V(.232f,.284f,-1.05f),V(.212f,.332f,-1.60f),V(.240f,.378f,-2.08f),V(.296f,.412f,-2.52f),V(.360f,.424f,-2.98f)});')
line('static const Tube F2(','static const Tube F2({V(.018f,-.013f,4.05f),V(.056f,-.018f,3.34f),V(.122f,-.018f,2.68f),V(.226f,-.012f,2.08f),V(.336f,.000f,1.52f),V(.418f,.012f,1.02f),V(.470f,.020f,.60f),V(.503f,.023f,.30f),V(.530f,.022f,.14f)});')
line('static const Tube F2B(','static const Tube F2B({V(.436f,.014f,.90f),V(.500f,.022f,.34f),W(.590f,-.12f),W(.722f,-.54f),W(.880f,-.93f),W(1.040f,-1.24f),W(1.185f,-1.42f),W(1.325f,-1.43f),W(1.430f,-1.20f)});')
line('static const Tube F3(','static const Tube F3({V(.236f,.066f,-1.22f),V(.360f,.046f,-1.44f),W(.510f,-1.68f,.01f),W(.720f,-1.94f),W(.950f,-2.16f),W(1.165f,-2.42f),W(1.310f,-2.72f),W(1.400f,-3.06f)});')
line('static const Tube F4(','static const Tube F4({W(1.290f,-1.440f),W(1.190f,-1.690f),W(1.145f,-1.950f),W(1.160f,-2.190f),W(1.215f,-2.480f)});')
line('static const Tube R1(','static const Tube R1({W(.455f,-.28f),W(.680f,-.84f),W(.950f,-1.34f),W(1.200f,-1.66f)}),R2({W(.425f,-.68f),W(.640f,-1.20f),W(.900f,-1.67f),W(1.145f,-1.97f)}),R3({W(.395f,-1.06f),W(.590f,-1.49f),W(.840f,-1.89f),W(1.160f,-2.20f)});')
line('static const Tube KEEL(','static const Tube KEEL({V(0,-.110f,1.15f),V(0,-.172f,.55f),V(0,-.212f,-.30f),V(0,-.248f,-1.05f),V(0,-.312f,-1.72f),V(0,-.400f,-2.32f)});')
ed('RF1[]={.012f,.032f,.050f,.064f,.074f,.066f,.040f,.003f},RF2[]={.010f,.026f,.042f,.054f,.058f,.054f,.050f,.046f},RFB[]={.050f,.052f,.048f,.042f,.036f,.032f,.022f,.003f},RF3[]={.050f,.052f,.046f,.040f,.034f,.030f,.020f,.003f}','RF1[]={.009f,.028f,.046f,.060f,.066f,.058f,.036f,.003f},RF2[]={.008f,.022f,.036f,.048f,.052f,.050f,.046f,.043f},RFB[]={.046f,.048f,.045f,.040f,.034f,.029f,.020f,.003f},RF3[]={.046f,.048f,.043f,.037f,.032f,.027f,.018f,.003f}')
line('static const float WEB[]','static const float WEB[]={.420f,.72f,.500f,.34f,.590f,-.12f,.722f,-.54f,.880f,-.93f,1.040f,-1.24f,1.185f,-1.42f,1.300f,-1.435f,1.190f,-1.69f,1.145f,-1.95f,1.160f,-2.19f,1.215f,-2.49f,.950f,-2.16f,.720f,-1.94f,.510f,-1.68f,.350f,-1.42f};')
ed('sdPoly(x,z,WEB,15)','sdPoly(x,z,WEB,16)')
line('static float bowl(','static float bowl(V p){ return ell(p,V(0,.335f,.55f),V(.296f,.312f,.60f)); }')
line('static const V EC(','static const V EC(0,.080f,-2.06f); // the engine')
line('static const float ER=','static const float ER=.264f;')
ed('rX(p-V(0,.350f,-.612f),.30f)','rX(p-V(0,.296f,.090f),.34f)',2)
ed('box(V(o.x*wd,o.y,o.z-.5f*o.x*o.x),V(0,-.04f,-.050f),V(.186f,.232f,.030f),.028f)','box(V(o.x*wd,o.y,o.z-.5f*o.x*o.x),V(0,-.04f,-.050f),V(.180f,.206f,.030f),.028f)')
line('static float eye(','static float eye(V q){ V o=q-V(.386f,.216f,-1.04f); o=rY(o,-.085f); o=rZ(o,-.62f); return ell(o,V(),V(.040f,.064f,.400f)); }')
ed('float a=seg2(x,z,1.30f,-1.50f,1.52f,-1.62f),b=seg2(x,z,.80f,-1.28f,1.25f,-1.46f),c=seg2(x,z,1.36f,-.52f,1.55f,-.47f);','float a=seg2(x,z,.98f,-2.14f,1.17f,-2.38f),b=seg2(x,z,.62f,-1.77f,.93f,-2.08f),c=seg2(x,z,1.12f,-1.40f,1.26f,-1.47f);')
ed('float u=x*1.0f+.22f*(z+.6f)','float u=x*1.08f+.42f*(z+.6f)')
ed('float e=min(min(seg2(x,z,.60f,.02f,1.43f,-.47f),seg2(x,z,.64f,-1.21f,1.58f,-1.72f)),min(seg2(x,z,1.60f,-.40f,1.45f,-1.0f),seg2(x,z,1.45f,-1.0f,1.57f,-1.70f)));','float e=min(min(min(seg2(x,z,.50f,.34f,.88f,-.93f),seg2(x,z,.88f,-.93f,1.25f,-1.43f)),seg2(x,z,.51f,-1.68f,1.21f,-2.48f)),min(seg2(x,z,1.29f,-1.44f,1.145f,-1.95f),seg2(x,z,1.145f,-1.95f,1.21f,-2.46f)));')
ed('float yy=(q.y-(.095f+.035f*sinf((q.z-.35f)*2.2f)))/.098f,zz=(q.z-.36f)/.72f;','float yy=(q.y-(.084f+.030f*sinf((q.z-1.20f)*1.5f)))/.086f,zz=(q.z-1.22f)/1.12f;')
# the body
ed('float lobe=ell(q,V(.285f,.150f,-.86f),V(.238f,.232f,.64f)); float d=smin(b,lobe,.14f); if(fine&&z<-.30f&&d<.10f){ V o=q-V(.285f,.150f,-.86f); float a=atan2f(o.y,o.x)+(z+.86f)*1.15f; float f=mod1(a*1.75f/PI*2.f+.15f*sinf(z*5.f)); d+=.016f*ss(.16f,.0f,min(f,1-f))*ss(-.30f,-.52f,z)*ss(-1.50f,-1.28f,z); }',
   'float lobe=ell(q,V(.246f,.128f,-1.10f),V(.206f,.196f,1.04f)); float d=smin(b,lobe,.13f); if(fine&&z<-.20f&&d<.10f){ V o=q-V(.246f,.128f,-1.10f); float a=atan2f(o.y,o.x)+(z+1.10f)*.70f; float f=mod1(a*1.75f/PI*2.f+.15f*sinf(z*3.2f)); d+=.015f*ss(.16f,.0f,min(f,1-f))*ss(-.22f,-.52f,z)*ss(-2.10f,-1.80f,z); }')
ed('if(z>1.55f&&fine){ float a=ang(x,y); d-=.006f*ss(1.6f,1.9f,z)*ss(3.0f,2.5f,z)*(sinf(z*13.f+1.5f*sinf(z*4.1f))+.6f*sinf(z*31.f))*.5f; d+=.0075f*ss(1.55f,1.9f,z)*ss(3.2f,2.6f,z)*ss(.35f,.95f,fabsf(cosf(a*3+.7f*sinf(z*3.f)))); }',
   'if(z>2.60f&&fine){ float a=ang(x,y); d-=.0052f*ss(2.7f,3.3f,z)*ss(4.9f,4.2f,z)*(sinf(z*8.f+1.5f*sinf(z*2.6f))+.6f*sinf(z*21.f))*.5f; d+=.0070f*ss(2.6f,3.1f,z)*ss(5.0f,4.2f,z)*ss(.35f,.95f,fabsf(cosf(a*3+.7f*sinf(z*2.f)))); }')
ed('if(in(q,V(.36f,-.12f,.40f),V(.60f,.10f,1.1f))){ float gt; float gu=bez(q,V(.520f,.004f,.30f),V(.500f,-.006f,.72f),V(.470f,-.018f,1.06f),.036f,.046f,&gt,8)-.012f*ss(.80f,1.f,gt); d=smin(d,gu,.050f); d=smax(d,-ell(q,V(.468f,-.018f,1.105f),V(.037f,.037f,.150f)),.014f); }',
   'if(in(q,V(.30f,-.12f,.80f),V(.54f,.10f,2.02f))){ float gt; float gu=bez(q,V(.462f,.004f,.80f),V(.436f,-.008f,1.42f),V(.392f,-.018f,1.96f),.032f,.040f,&gt,8)-.010f*ss(.80f,1.f,gt); d=smin(d,gu,.045f); d=smax(d,-ell(q,V(.389f,-.018f,2.01f),V(.032f,.032f,.170f)),.012f); }')
ed('if(in(q,V(0,.10f,-1.30f),V(.10f,.42f,-.60f))) for(int i=0;i<5;i++){ float zz=-.68f-.125f*i; d=smin(d,ell(rX(q-V(0,.232f-.004f*i,zz),-.5f),V(),V(.060f-.004f*i,.030f,.066f)),.022f); }',
   'if(in(q,V(0,.08f,-1.92f),V(.10f,.40f,-.12f))) for(int i=0;i<9;i++){ float zz=-.26f-.180f*i; d=smin(d,ell(rX(q-V(0,.206f+.003f*i,zz),-.36f),V(),V(.056f-.003f*i,.027f,.092f)),.022f); }')
ed('if(len(o)<.8f) d=smin(d,torus(o,V(0,0,.165f),V(0,0,1),.262f,.058f),.075f);','if(len(o)<.8f) d=smin(d,torus(o,V(0,0,.150f),V(0,0,1),.236f,.052f),.070f);')
# light behind the openings
ed('if(in(q,V(.30f,.10f,-1.1f),V(.5f,.34f,-.55f))){ V o=rY(q-V(.365f,.198f,-.82f),-.16f); A.add(GLOW,ell(o,V(),V(.045f,.040f,.200f))); float rb=1e9; for(int i=-2;i<3;i++) rb=min(rb,torus(o,V(0,0,.082f*i),V(0,0,1),.078f,.011f)); A.add(DARK,rb); }',
   'if(in(q,V(.24f,.08f,-1.46f),V(.46f,.32f,-.62f))){ V o=rY(q-V(.318f,.166f,-1.04f),-.085f); A.add(GLOW,ell(o,V(),V(.040f,.036f,.330f))); float rb=1e9; for(int i=-3;i<4;i++) rb=min(rb,torus(o,V(0,0,.092f*i),V(0,0,1),.069f,.0100f)); A.add(DARK,rb); }')
# engine
ed('float nb=ell(o,V(0,0,-.40f),V(.185f,.185f,.235f));','float nb=ell(o,V(0,0,-.365f),V(.168f,.168f,.215f));')
ed('A.add(HOT,max(ell(o,V(0,0,-.215f),V(.165f,.165f,.050f)),-1.f)); A.add(STEEL,torus(o,V(0,0,-.258f),V(0,0,1),.186f,.011f));','A.add(HOT,max(ell(o,V(0,0,-.195f),V(.150f,.150f,.046f)),-1.f)); A.add(STEEL,torus(o,V(0,0,-.234f),V(0,0,1),.169f,.010f));')
ed('float c=bez(f,V(0,.300f,.170f),V(0,.385f,-.160f),V(0,.170f,-.520f),.044f,.005f,&t,10);','float c=bez(f,V(0,.272f,.160f),V(0,.355f,-.200f),V(0,.150f,-.640f),.040f,.004f,&t,10);')
ed('if(in(p,EC-V(.40f,.40f,.55f),EC+V(.40f,.40f,.40f)))','if(in(p,EC-V(.38f,.38f,.68f),EC+V(.38f,.38f,.38f)))')
# needles in the guns
ed('if(in(q,V(.40f,-.08f,.85f),V(.54f,.05f,1.5f))){ A.add(HORN,cone(q,V(.468f,-.018f,.96f),V(.452f,-.022f,1.52f),.0165f,.0020f)); A.add(GLOW,torus(q,V(.468f,-.018f,1.012f),V(0,0,1),.026f,.0065f)); }',
   'if(in(q,V(.32f,-.08f,1.75f),V(.46f,.05f,2.72f))){ A.add(HORN,cone(q,V(.389f,-.018f,1.86f),V(.372f,-.022f,2.74f),.0150f,.0018f)); A.add(GLOW,torus(q,V(.389f,-.018f,1.915f),V(0,0,1),.0225f,.0060f)); }')
# the glass
ed('if(in(q,V(0,.0f,-.1f),V(.36f,.55f,1.75f))){ float c=CAN.d(p); float cut=(.020f+.62f*(y-.22f))-z;','if(in(q,V(0,.0f,.60f),V(.36f,.52f,3.20f))){ float c=CAN.d(p); float cut=(.800f+.70f*(y-.205f))-z;')
ed('((y<.16f)?1.f:0.f)','((y<.145f)?1.f:0.f)')
ed('A.add(DARK,ell(p,V(0,.250f,.62f),V(.215f,.085f,.17f))); if(fine) for(int i=0;i<4;i++) A.add(GLOW,ball(q,V(.024f+.048f*i,.316f-.006f*i*i*.6f,.505f),.0125f)); A.add(HORN,cone(q,V(.155f,.20f,.40f),V(.165f,.37f,.28f),.020f,.016f)); A.add(GEM,ball(q,V(.166f,.386f,.268f),.030f));',
   'A.add(DARK,ell(p,V(0,.222f,1.46f),V(.196f,.078f,.20f))); if(fine) for(int i=0;i<4;i++) A.add(GLOW,ball(q,V(.022f+.044f*i,.282f-.006f*i*i*.6f,1.325f),.0115f)); A.add(HORN,cone(q,V(.150f,.170f,1.12f),V(.158f,.325f,1.00f),.019f,.015f)); A.add(GEM,ball(q,V(.159f,.341f,.988f),.028f));')
ed('if(in(q,V(0,.05f,-.80f),V(.25f,.62f,.2f)))','if(in(q,V(0,.00f,-.12f),V(.25f,.56f,.92f)))')
ed('V(0,-.02f,0),V(.172f,.195f,.040f),.040f)','V(0,-.02f,0),V(.166f,.172f,.040f),.040f)')
# wings
ed('if(grp(1)&&in(q,V(.36f,-.30f,-2.1f),V(1.86f,.15f,.52f)))','if(grp(1)&&in(q,V(.34f,-.34f,-3.12f),V(1.50f,.15f,.98f)))')
ed('d=smin(d,cone(q,W(1.16f,-.450f),W(1.250f,-.300f,-.01f),.026f,.002f),.035f); d=smin(d,cone(q,W(1.02f,-1.41f),W(1.120f,-1.590f,-.01f),.026f,.002f),.035f);','d=smin(d,cone(q,W(.760f,-.640f),W(.900f,-.500f,-.01f),.026f,.002f),.035f); d=smin(d,cone(q,W(.800f,-2.02f),W(.875f,-2.27f,-.01f),.025f,.002f),.035f);')
# paint
ed('float t=ss(1.05f,2.00f,p.z+1.25f*(n2-.5f));','float t=ss(2.05f,3.55f,p.z+1.7f*(n2-.5f));')
ed('if(q.x>.6f&&p.z<.2f){ float e=max(ss(1.56f,1.76f,q.x),0.f);','if(q.x>.6f&&p.z<.2f){ float e=max(ss(1.20f,1.37f,q.x),0.f);')
ed('if(p.z<-1.35f&&p.y>.42f&&q.x>.2f){ float e=ss(-1.62f,-2.0f,p.z);','if(p.z<-2.12f&&p.y>.33f&&q.x>.2f){ float e=ss(-2.34f,-2.84f,p.z);')
ed('if(p.z<-1.5f&&q.x<.38f&&p.y<.42f){ float e=ss(-1.62f,-1.88f,p.z);','if(p.z<-2.12f&&q.x<.31f&&p.y<.33f){ float e=ss(-2.26f,-2.60f,p.z);')
ed('if(p.y<-.26f){ float e=ss(-1.15f,-1.5f,p.z);','if(p.y<-.25f&&q.x<.3f){ float e=ss(-1.75f,-2.15f,p.z);')
ed('if(bo<.03f&&p.y<.36f&&p.z>-.72f&&p.z<.5f&&q.x<.36f)','if(bo<.03f&&p.y<.32f&&p.z>-.04f&&p.z<1.25f&&q.x<.34f)')
ed('if(m==SKIN2){ float e=ss(1.30f,1.62f,q.x);','if(m==SKIN2){ float e=ss(1.00f,1.26f,q.x);')
ed('V(-1.90f,-.52f,-2.26f),V(1.90f,.72f,3.46f)','V(-1.50f,-.50f,-3.12f),V(1.50f,.62f,5.46f)')
# the horns are whole, a slim hump behind the seat runs down to the spine, no dark paint on the back of the seat
ed('if(b<.6f){ float lobe','if(b<1.15f){ float lobe')
ed('d=smin(d,seatback(p),.050f); ','d=smin(d,seatback(p),.050f); if(in(q,V(0,.12f,-1.70f),V(.24f,.56f,.06f))){ float ht; float hb=bez(V(p.x*.60f,p.y,p.z),V(0,.372f,-.125f),V(0,.380f,-.60f),V(0,.215f,-1.50f),.104f,.020f,&ht,12); d=smin(d,hb,.115f); }')
ed('float bo=bowl(p); if(bo<.03f&&','float bo=bowl(p); V os=rX(p-V(0,.296f,.090f),.34f); if(bo<.03f&&os.z>-.046f&&')
open(B+'needle.cpp','w').write(t); print('written',len(t))
