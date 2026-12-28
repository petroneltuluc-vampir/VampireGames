p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/cc/moon.cpp'; t=open(p).read()
R=[
# ---- faces: heavy brows that meet low over the nose, folds between them, hollow cheeks, corners of the mouth that pull down
("static float headF(V p){ V q=mirx(p); float d=chin(p,faceD(p));",
"""// the angry face: brows like two blades, low over the nose, up to a spike at the temple; folds between them; hollow cheeks; the corners of the mouth pull down
static float scowl(V p,float d){ if(p.y<7.6f||p.y>10.1f||p.z<-.4f) return d; V q=mirx(p); const float w=FEM?.80f:1.f,up=FEM?-.045f:0.f; auto B=[&](V a,V b,V c,float r0,float r1,float k,int n){ a.y+=up; b.y+=up; c.y+=up; d=smin(d,bez(q,a,b,c,r0,r1,0,n),k); };
  if(p.y>8.45f){ B(V(.06f,8.90f,1.45f),V(.36f,9.12f,1.52f),V(.72f,9.30f,.78f),.060f*w,.034f*w,.16f,10); B(V(.050f,8.745f,1.560f),V(.35f,8.850f,1.745f),V(.80f,9.33f,.70f),.056f*w,.030f*w,.050f,14); B(V(.77f,9.27f,.80f),V(.86f,9.43f,.52f),V(.95f,9.74f,.18f),.036f*w,.004f,.05f,10); // brow and spike
    B(V(.046f,8.72f,1.590f),V(.064f,8.88f,1.590f),V(.105f,9.08f,1.520f),.020f*w,.007f,.035f,7); d=smax(d,-bez(p,V(0,8.70f+up,1.665f),V(0,8.84f+up,1.645f),V(0,9.02f+up,1.570f),.015f,.009f,0,7),.030f); } // folds
  if(p.y<8.95f){ d=smax(d,-bez(q,V(.70f,8.30f+up,.84f),V(.56f,8.13f+up,1.22f),V(.36f,7.97f+up,1.47f),.080f*w,.052f*w,0,8),.10f); B(V(.71f,8.72f,.70f),V(.67f,8.44f,1.07f),V(.36f,8.24f,1.37f),.052f*w,.012f,.065f,8); // cheekbone and the hollow under it
    d=smax(d,-bez(q,V(.180f,8.075f+up*.3f,1.520f),V(.245f,8.000f+up*.3f,1.455f),V(.285f,7.86f+up*.3f,1.330f),.018f,.008f,0,6),.030f); }
  return d; }
static float headF(V p){ V q=mirx(p); float d=chin(p,faceD(p));"""),
(" d=smin(d,bez(q,V(.03f,8.90f,1.50f),V(.36f,9.16f,1.50f),V(.72f,9.18f,.74f),.050f,.012f,0,10),.13f); d=smin(d,bez(q,V(.64f,8.74f,.72f),V(.60f,8.42f,1.00f),V(.36f,8.17f,1.26f),.050f,.018f,0,8),.10f); d=smin(d,bez(p,V(0,9.02f,1.44f)"," d=scowl(p,d); d=smin(d,bez(p,V(0,9.02f,1.44f)"),
(" d=smin(d,bez(q,V(.04f,8.86f,1.52f),V(.36f,9.10f,1.50f),V(.72f,9.08f,.74f),.036f,.010f,0,10),.11f); d=smin(d,bez(q,V(.66f,8.66f,.76f),V(.60f,8.40f,1.04f),V(.40f,8.20f,1.30f),.036f,.010f,0,8),.10f); d=smin(d,bez(p,V(0,8.96f,1.46f)"," d=scowl(p,d); d=smin(d,bez(p,V(0,8.96f,1.46f)"),
]
for a,b in R: assert t.count(a)==1,(t.count(a),a[:90]); t=t.replace(a,b)
open(p,'w').write(t)
