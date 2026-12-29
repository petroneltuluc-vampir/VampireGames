module.exports = [["\n  renderAll();\n  if (playing() || menu && MEASURE) watchSpeed(real);\n", `
  if (drawn === 1) { portions(); return; }
  renderAll();
  if (playing() || menu && MEASURE) watchSpeed(real);
`], ["  if (now - last < (COOL ? 30 : 9.5)) return;", "  if (portioning) return;\n  if (now - last < (COOL ? 30 : 9.5)) return;"],
["\nfunction frame(now) {\n", `
// The first picture is the slowest: every kind of surface needs its program, its textures and its shape on the graphics chip. It is drawn in portions, one kind after the other, so that the menu can be used meanwhile.
let portioning = false;
async function portions() {
  portioning = true; const L = [], rest = [], seen = new Set(), shade = renderer.shadowMap.needsUpdate, own = 30, t0 = performance.now(); let n = 0, size = 1e9;
  scene.traverse(o => { if (o.isLight) o.layers.enable(own); });
  scene.traverseVisible(o => { if (!o.material || !o.geometry) return; const kinds = [o.material].flat().map(m => m.uuid + !!o.isInstancedMesh), g = o.geometry; if (kinds.some(k => !seen.has(k))) { for (const k of kinds) seen.add(k); seen.add(g.uuid); L.push([o]); } else if (!seen.has(g.uuid)) { seen.add(g.uuid); const c = g.attributes.position?.count || 0; if ((size += c) > 40000) { rest.push([]); size = c; } rest.at(-1).push(o); } });
  try { for (const P of [...L, ...rest]) { await pause(); camera.layers.set(own); const cull = P.map(o => { const c = o.frustumCulled; o.layers.enable(own); o.frustumCulled = false; return c; }); try { renderAll(); n++; } finally { P.forEach((o, i) => { o.layers.disable(own); o.frustumCulled = cull[i]; }); camera.layers.set(0); } } } finally {
    scene.traverse(o => { if (o.isLight) o.layers.disable(own); }); renderer.shadowMap.needsUpdate ||= shade; portioning = false; window.__CP = [L.length, rest.length, rest.flat().length, Math.round(performance.now() - t0)]; }
}
function frame(now) {
`]];
