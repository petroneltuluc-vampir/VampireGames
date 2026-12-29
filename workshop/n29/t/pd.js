module.exports = [["\nrequestAnimationFrame(frame);\n", `
/* The graphics chip needs a program for every kind of surface. They are prepared one after the other before the first picture, so that the menu can be used meanwhile. */
(async () => {
  const seen = new Set(), L = [], soft = BLOOM && level < 2 ? new THREE.WebGLRenderTarget(2, 2) : null, t0 = performance.now(); // soft: this picture is drawn off-screen first, which needs other programs
  scene.traverse(o => { for (const m of [o.material].flat()) { if (!m) continue; const k = [m.uuid, !!o.isInstancedMesh, !!o.instanceColor, o.geometry.attributes.color?.itemSize].join(); if (!seen.has(k)) { seen.add(k); L.push(o); } } });
  for (const o of L) { await pause(); renderer.setRenderTarget(soft); renderer.compile({ traverse: f => f(o), traverseVisible() {} }, camera, scene); renderer.setRenderTarget(null); }
  while (performance.now() - t0 < 4000 && !renderer.info.programs.every(p => p.isReady())) await new Promise(ok => setTimeout(ok, 15));
  window.__CP = [L.length, Math.round(performance.now() - t0)]; await pause(); requestAnimationFrame(frame);
})();
`]];
