B='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/bl/'
def ed(p,R):
    t=open(B+p).read()
    for a,b in R: assert t.count(a)==1,(p,t.count(a),a[:110]); t=t.replace(a,b)
    open(B+p,'w').write(t)
ed('cc/star.cpp',[
 # the brow blade runs out on the helmet, no free point
 ("V(.40f,8.88f,1.35f),V(.62f,9.05f,1.0f),V(.72f,9.16f,.74f)},.060f,.012f,.55f,.9f); HS.push_back(strand({onto(H,V(.72f,9.16f,.74f),-.005f),V(.80f,9.25f,.50f),V(.84f,9.36f,.22f)},{.052f,.034f,.005f},14));","V(.40f,8.88f,1.35f),V(.62f,9.05f,1.0f),V(.72f,9.18f,.62f),V(.70f,9.28f,.20f)},.060f,.012f,.55f,.08f);"),
 # clean blades: white, midnight blue towards the tips
 ("for(auto&B:BL) inl(B,p,.50f); if(!BS.empty()){ V s=side(p); for(auto&B:BS) inl(B,s,.46f); } }","(void)inl; }"),
 ("bl(BS,9.08f,.48f,9.60f,.18f,.150f,.034f); bl(BS,9.10f,.02f,9.66f,-.48f,.160f,.034f); }","}"),
 ("return k*mixf(.86f,1.05f,g); }","if(!FEM&&p.y>9.3f) k=mix(k,RGB(14,24,84),.95f*ss(9.45f,10.05f,p.y+.10f*(f-.5f)+.22f*ss(0.f,-1.2f,p.z))); return k*mixf(.86f,1.05f,g); }"),
 # the woman: no loose chain and ridge under the star
 ("for(int i=0;i<=4;i++) CH.push_back(a+(b-a)*(i/4.f)); }","(void)a; (void)b; }"),
 ("if(p.y>8.75f&&x<.4f) A.add(GOLD,","if(p.y>(FEM?9.42f:8.75f)&&x<.4f) A.add(GOLD,"),
])
