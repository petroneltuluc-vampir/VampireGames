import sys
F='/home/user/vampiregames/flight.html'; s=open(F,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    if s.count(a)!=n: print('NOT',s.count(a),'times:',a[:170]); sys.exit(1)
    s=s.replace(a,b)
rep('<path d="M6 17h28M6 23h28M15.5 11v6M24.500 17v6M15.500 23v6M27 11v6M12 17v6M26 23v6" stroke-width="1.700"/><path d="M5 7.500v25M35 7.500v25" stroke-width="4"/>','<path d="M6 17h28M6 23h28M14.5 11v6M25.5 11v6M20 17v6M14.5 23v6M25.5 23v6" stroke-width="1.8"/><path d="M5 8v24M35 8v24" stroke-width="4"/>')
rep("const [a, b, o] = at(it.x, it.z).concat(0); if (Math.hypot","const [a, b] = at(it.x, it.z); if (Math.hypot")
rep("function wallsDraw() { for (const w of WALLS)","function wallsDraw() { WALL_BIG.uniforms.uFar.value = WALL_SMALL.uniforms.uFar.value = LOD.far; for (const w of WALLS)")
open(F,'w',encoding='utf-8').write(s); print('ok')
