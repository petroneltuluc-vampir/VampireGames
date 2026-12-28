p='canyon.src.js'; t=open(p).read()
old="  return { lightMax: .8, lightUV,"; assert t.count(old)==1
t=t.replace(old,"  const free = (x, z) => { const { s, w, far } = loc(x, z); return far ? -9 : wallAt(s, w < 0 ? 0 : 1, floor(s, w) + 2) - Math.abs(w); }; // how far it is to the next wall\n  return { free, lightMax: .8, lightUV,"); open(p,'w').write(t)
