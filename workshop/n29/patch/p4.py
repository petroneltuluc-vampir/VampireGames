F='/home/user/vampiregames/flight.html'; H=open(F,encoding='utf-8').read()
def sub(a,b,n=1):
    global H
    assert H.count(a)==n,(H.count(a),a[:90]); H=H.replace(a,b)
sub("\n  renderAll();\n  if (playing() || menu && MEASURE) watchSpeed(real);\n", "\n  if (!portioned) { portions(); return; }\n  renderAll();\n  if (playing() || menu && MEASURE) watchSpeed(real);\n")
sub("  if (now - last < (COOL ? 30 : 9.5)) return;", "  if (portioning) return;\n  if (now - last < (COOL ? 30 : 9.5)) return;")
sub("\nfunction frame(now) {\n", """
// The first picture is the slowest: every kind of surface needs its program and its textures on the graphics chip, and every shape has to get there too.
// So the world is drawn in portions first, with pauses, and the menu can be used meanwhile. Whoever has tapped Fly already gets everything at once.
let portioned = false, portioning = false;
async function portions() {
  portioned = portioning = true; const OWN = 30, kinds = [], shapes = [], seen = new Set(), shade = renderer.shadowMap.needsUpdate, lights = []; let size = 1e9; // OWN: the layer for the things of one portion
  scene.traverse(o => { if (o.isLight) { o.layers.enable(OWN); lights.push(o); } });
  scene.traverseVisible(o => {
    if (!o.material || !o.geometry) return; const g = o.geometry, mine = [o.material].flat().map(m => m.uuid + !!o.isInstancedMesh);
    if (mine.some(k => !seen.has(k))) { for (const k of mine) seen.add(k); seen.add(g.uuid); kinds.push([o]); }
    else if (!seen.has(g.uuid)) { seen.add(g.uuid); const n = g.attributes.position?.count || 0; if ((size += n) > 40000) { shapes.push([]); size = n; } shapes.at(-1).push(o); }
  });
  try {
    for (const P of [...kinds, ...shapes]) {
      await pause(); if (MENU.wanted) break;
      const cull = P.map(o => { const c = o.frustumCulled; o.layers.enable(OWN); o.frustumCulled = false; return c; }); camera.layers.set(OWN);
      try { renderAll(); } finally { camera.layers.set(0); P.forEach((o, i) => { o.layers.disable(OWN); o.frustumCulled = cull[i]; }); }
    }
  } finally { for (const o of lights) o.layers.disable(OWN); renderer.shadowMap.needsUpdate ||= shade; portioning = false; }
}
function frame(now) {
""")
sub("    ready() { if (ready) return;", "    get wanted() { return !!want; },\n    ready() { if (ready) return;")
open(F,'w',encoding='utf-8').write(H)
