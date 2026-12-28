p='canyon.src.js'; t=open(p).read()
old="  return { ground, wall, keep, stones, boulders, shrubs, high, gates: GATES, nearLip, X, Z, TX, TZ,"
assert t.count(old)==1
new='''  // where the ground at (x, z) lies on the light picture, 0..1; which piece a point of a net belongs to; whether a piece can be seen from here
  const lightUV = (x, z) => { const { s, w } = loc(x, z), W = wide(s, w < 0 ? 0 : 1) + 1.8; return [s / LOOP, (268.5 + clamp(w / W / 2 + .5, 0, 1) * 63) / ATLAS[1]]; };
  const pieceOf = (q, v) => q.at[v / q.m | 0] / PIECE | 0, pieceNear = (at, cam, far) => Math.abs(((loc(cam.x, cam.z).s - (at + .5) * PIECE + LOOP * 1.5) % LOOP) - LOOP / 2) < far + PIECE / 2;
  return { lightMax: .8, lightUV, pieceOf, pieceNear, ground, wall, keep, stones, boulders, shrubs, high, gates: GATES, nearLip, X, Z, TX, TZ,'''
t=t.replace(old,new); open(p,'w').write(t)
p='../py/compose.py'; t=open(p).read()
old="M=float(np.percentile(C[C.sum(2)>0],99.8));"; assert t.count(old)==1
t=t.replace(old,"print('brightest light',round(float(np.percentile(C[C.sum(2)>0],99.8)),3)); M=.8;"); open(p,'w').write(t)
