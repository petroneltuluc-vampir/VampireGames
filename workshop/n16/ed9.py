B='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/veh/'
p=B+'cc/cube.cpp'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
# signs: bigger, on a smooth sunken field
sub("float si=sign_(k,su*1.05f,sv*1.05f)/1.05f; float fr=max(fabsf(su),fabsf(sv)); d+=.013f*ss(.004f,-.003f,si); d+=.009f*bump(.003f,.005f,fr-.098f)*(m>.6f); }","float si=sign_(k,su*.72f,sv*.72f)/.72f; float fr=max(fabsf(su),fabsf(sv)); calm=max(calm,ss(.125f,.100f,fr)); d+=.018f*ss(.005f,-.004f,si); d+=.012f*bump(.004f,.006f,fr-.112f)*(m>.6f); }")
sub("static float stone(V p){ bool fine=FAT==0;","static float stone(V p){ bool fine=FAT==0; float calm=0;")
sub("d+=.020f*n+.012f*n2-.006f*ss(.0f,.35f,c2.e)+.004f; float pit=ss(.30f,.12f,vor(p*13.f+V(5,1,2),1.f).f1); d+=.012f*pit*ss(.50f,.66f,fbm(p*6.f+V(7,7,1))); }","float k=1-.75f*calm; d+=(.022f*n+.015f*n2)*k+.004f; d+=.010f*k*ss(.09f,.0f,c2.e)*ss(.44f,.60f,fbm(p*4.f+V(1,6,3))); Cell c3=vor(p*4.6f+V(2,8,5)+V(n2,-n2,n2)*.5f,1.f); d+=.017f*ss(.045f,.0f,c3.e)*ss(.40f,.52f,fbm(p*2.6f+V(3,3,8))); float pit=ss(.30f,.12f,vor(p*13.f+V(5,1,2),1.f).f1); d+=.014f*k*pit*ss(.48f,.64f,fbm(p*6.f+V(7,7,1))); }")
# glass plates between the iron ones, a step higher; they turn too
sub("      // arms that hold the plates on the stone ring","      { float b4=per(a+.35f*s+PI/3,S3); float w4=.40f+.14f*sinf(s*1.3f+floorf((a+.35f*s+PI/3)/S3+.5f)*1.9f); float en4=(fabsf(b4)-w4)*r; A.add(GEM,ext(max(fabsf(r-.6200f)-.0300f,en4),fabsf(z-.8300f)-.0070f,.004f)); A.add(GEM,ext(max(fabsf(r-.5480f)-.0260f,(fabsf(b4)-w4*.72f)*r),fabsf(z-.8060f)-.0060f,.004f)); if(fabsf(b4)<.05f) A.add(STEEL,ext(max(fabsf(b4*r)-.0100f,fabsf(r-.5100f)-.1000f),fabsf(z-.7930f-.10f*max(0.f,r-.50f))-.0070f,.003f)); }\n      // arms that hold the plates on the stone ring")
# the light: dark deep turquoise, bright lines
i=t.index("  if(m==GLOW||m==HOT){"); j=t.index("  if(m==STEEL)",i)
t=t[:i]+"""  if(m==GLOW||m==GEM){ int s=0; float zz=-9; for(int i=0;i<6;i++){ float u,v,z=face(i,p,u,v); if(z>zz){ zz=z; s=i; } } float u,v; face(s,p,u,v); float r=sqrtf(u*u+v*v),a=atan2f(v,u); static const V DEEP(.0010f,.0230f,.0330f),TUR(.0060f,.2300f,.2900f),BRI(.0900f,.8200f,.8800f),WHI(.80f,1.f,1.f); MSK=V(1,1,0);
    auto lit=[&](float k){ V o=mix(DEEP,TUR,cl(k*2)); o=mix(o,BRI,cl(k*2-1)); return mix(o,WHI,cl(k-1)); }; float ray=fbm(V(cosf(a)*7.f,sinf(a)*7.f,r*1.6f+s*4.f)),fib=.5f+.5f*sinf(a*46.f+6.f*n2);
    if(m==GEM){ float e=fabsf(r-(r>.585f?.6200f:.5480f))/(r>.585f?.030f:.026f); return lit(.26f+.30f*ss(.46f,.64f,ray)+.55f*ss(.80f,.96f,e)); }
    if(zz>.785f&&r<.70f&&r>.27f) return lit(1.05f); // the small lamps on the rings
    float k;
    if(r<.262f){ k=.12f+.42f*fib*ss(.07f,.16f,r)*ss(.255f,.19f,r)+.30f*ss(.45f,.65f,ray); k=mixf(k,1.75f,ss(.100f,.040f,r)); k*=1-.80f*bump(.006f,.006f,r-.150f); k=max(k,1.15f*bump(.004f,.006f,r-.232f)); }
    else { float SG=2*PI/12; int id=(int)floorf(a/SG+12.f); float br=h1(id*3.3f+s*17.f); k=.06f+.62f*ss(.46f,.72f,ray); if(r>.50f&&r<.588f) k=.08f+.70f*br*br*br+.30f*ss(.50f,.72f,ray); if(r>.61f) k=(.12f+.75f*ss(.46f,.68f,ray))*ss(.715f,.64f,r); k=max(k,1.20f*max(bump(.004f,.006f,r-.488f),bump(.0045f,.006f,r-.664f))); k=max(k,.8f*bump(.003f,.005f,r-.318f)); }
    return lit(k); }
"""+t[j:]
sub("V k=RGB(62,60,60)*mixf(.60f,1.25f,n); k=mix(k,RGB(104,100,94),.65f*ss(.54f,.70f,n2)); k=mix(k,RGB(40,46,40),.55f*ss(.52f,.70f,fbm(p*2.3f+V(9,2,4))));","V k=RGB(48,47,48)*mixf(.55f,1.25f,n); k=mix(k,RGB(84,82,78),.60f*ss(.54f,.72f,n2)); k=mix(k,RGB(34,42,34),.60f*ss(.52f,.70f,fbm(p*2.3f+V(9,2,4))));")
sub("{DARK,STEEL,GLOW});","{DARK,STEEL,GLOW,GEM});")
open(p,'w').write(t)
p=B+'py/v_cube.py'; t=open(p).read()
sub("glow=lambda:vmats.glow('glow',7.5,.0))","glow=lambda:vmats.glow('glow',3.4,.0),gem=lambda:vmats.litglass('gem',1.6))")
sub("g=vmats.glass('lens',alpha=.05,tint=(.70,1.,.98)); L=[cap('lens%d'%i,(0,.42,0),x,g) for i,x in enumerate(((0,0,1),(1,0,0),(0,1,0)))]","L=[]")
sub("*1.16,3.2,(.18,.95,1.),.16)","*1.16,1.5,(.10,.80,1.),.16)")
sub("mir=dict(dark=.10,steel=.45)","mir=dict(dark=.10,steel=.45,gem=0.)")
open(p,'w').write(t)
p=B+'py/vmats.py'; t=open(p).read()
if 'def litglass(' not in t:
    new='''def litglass(name='gem',k=1.6):
    "glass with light inside: shines a little, and mirrors"
    g=G(name); c=g.attr('Col'); return g.out(g.pbr(base=g.mix(1.,c,(.35,.35,.35),'MULTIPLY'),metal=0.,rough=.06,coat=1.,coatrough=.03,spec=.6,emit=c,estr=k))
'''
    i=t.index("def standard(**k):"); t=t[:i]+new+t[i:]; open(p,'w').write(t)
print('ok')
