B='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/'
def ed(p,R):
    t=open(B+p).read()
    for a,b in R: assert t.count(a)==1,(p,t.count(a),a[:110]); t=t.replace(a,b)
    open(B+p,'w').write(t)
ed('cc/star.cpp',[
 (".200f,.044f); bl(BL,9.14f,.72f,10.02f,.62f,.270f,.054f); bl(BL,9.20f,.32f,10.42f,-.02f,.330f,.060f); bl(BL,9.18f,-.12f,10.40f,-.78f,.330f,.058f); bl(BL,9.06f,-.48f,9.98f,-1.36f,.260f,.050f);",".190f,.080f); bl(BL,9.12f,.70f,10.02f,.60f,.270f,.105f); bl(BL,9.18f,.30f,10.42f,-.04f,.330f,.125f); bl(BL,9.16f,-.14f,10.36f,-.80f,.330f,.120f); bl(BL,9.04f,-.50f,9.94f,-1.36f,.260f,.095f);"),
 ("A.add(GLOW,max(max(fabsf(q.x)-.026f,fabsf(o-.004f)-.012f),max(9.16f-p.y,-1.1f-p.z))); }","A.add(GLOW,max(max(max(fabsf(q.x)-.026f,fabsf(o-.004f)-.012f),max(9.02f-p.y,-1.1f-p.z)),bd-.075f)); }"),
])
ed('cc/moon.cpp',[
 ("float lip=ss(1.f,.7f,sqrtf(p.x*p.x/(.20f*.20f)+(p.y-8.07f)*(p.y-8.07f)/(.075f*.075f)))*ss(1.35f,1.45f,p.z);","float ly=p.y-8.078f+1.0f*p.x*p.x; float lip=ss(1.f,.7f,sqrtf(p.x*p.x/(.205f*.205f)+ly*ly/(.060f*.060f)))*ss(1.35f,1.45f,p.z); k=mix(k,RGB(14,8,18),.9f*ss(.016f,.004f,fabsf(ly-.004f))*ss(.235f,.17f,q.x)*ss(1.33f,1.42f,p.z));"),
 ("float lip=ss(1.f,.80f,sqrtf(p.x*p.x/(.225f*.225f)+(p.y-8.055f)*(p.y-8.055f)/(.098f*.098f)))*ss(1.38f,1.46f,p.z);","float ly=p.y-8.066f+1.1f*p.x*p.x; float lip=ss(1.f,.80f,sqrtf(p.x*p.x/(.225f*.225f)+ly*ly/(.080f*.080f)))*ss(1.38f,1.46f,p.z);"),
 ("k=mix(k,RGB(58,14,54),.93f*lip);","k=mix(k,RGB(74,18,66),.93f*lip); k=mix(k,RGB(14,4,18),.95f*ss(.014f,.004f,fabsf(ly-.002f))*ss(.245f,.18f,q.x)*ss(1.36f,1.44f,p.z));"),
 (".186f,.0125f)); }",".188f,.0200f)); }"),
])
ed('py/moon.py',[("g.pbr(base=(.006,.004,.012),rough=.16,spec=.8,coat=1.,coatrough=.04)","g.pbr(base=(.004,.003,.008),rough=.75,spec=.15)")])
