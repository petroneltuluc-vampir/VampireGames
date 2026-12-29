module.exports = [["\n  renderAll();\n  if (playing() || menu && MEASURE) watchSpeed(real);\n", `
  if (drawn === 1) { portions(); return; }
  renderAll();
  if (playing() || menu && MEASURE) watchSpeed(real);
`], ["  if (now - last < (COOL ? 30 : 9.5)) return;", "  if (portioning) return;\n  if (now - last < (COOL ? 30 : 9.5)) return;"],
["\nfunction frame(now) {\n", `
// The first picture is the slowest: every kind of surface needs its program, its textures and its shape on the graphics chip. It is drawn in portions, one kind after the other, so that the menu can be used meanwhile.
let portioning = false;
async function portions() {
  portioning = true; const L = [], seen = new Set(), shade = renderer.shadowMap.needsUpdate, own = 30, t0 = performance.now(); let n = 0;
  scene.traverse(o => { if (o.isLight) o.layers.enable(own); });
  scene.traverseVisible(o => { for (const m of [o.material].flat()) if (m && !seen.has(m.uuid + !!o.isInstancedMesh)) { seen.add(m.uuid + !!o.isInstancedMesh); if (L.at(-1) !== o) L.push(o); } });
  try { for (const o of L) { await pause(); camera.layers.set(own); o.layers.enable(own); try { renderAll(); n++; } finally { o.layers.disable(own); camera.layers.set(0); } } } finally {
    scene.traverse(o => { if (o.isLight) o.layers.disable(own); }); renderer.shadowMap.needsUpdate ||= shade; portioning = false; window.__CP = [n, Math.round(performance.now() - t0)]; }
}
function frame(now) {
`]];
