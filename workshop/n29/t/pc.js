module.exports = [["\nrequestAnimationFrame(frame);\n", `
{ const old = renderer.getRenderTarget(); if (BLOOM && level < 2 && BLOOM.target) renderer.setRenderTarget(BLOOM.target); const t0 = performance.now(), w = renderer.compileAsync(scene, camera); window.__CT = performance.now() - t0; renderer.setRenderTarget(old); Promise.race([w, new Promise(ok => setTimeout(ok, 3000))]).then(() => requestAnimationFrame(frame)); }
`]];
