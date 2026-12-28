/* ================= the pictures of the city =================
   vampire-city-real.bin (or -comic.bin) holds a stack of pictures (512 x 512, a texture array): house fronts, shops, doors,
   ground, rooms behind the windows. A second stack holds relief x and y, gloss and glass, a third one the see-through things
   (leaves, wires, litter). vampire-city.bin holds the shapes of all parts: "near" with real depth, "far" almost flat.
   Everything was modelled and rendered for this game, see THIRD_PARTY_NOTICES.md. */
const SZ = level < 2 ? 512 : 256, SHEET = { tex: new THREE.Texture(), aux: new THREE.Texture(), cut: new THREE.Texture(), L: {}, C: {}, win: 0 }, PARTS = {};
const LAYER = n => SHEET.L[n] ?? SHEET.L[ALIAS[n]] ?? 0;
const ALIAS = { asphalt: 'road0', asphalt2: 'road2', walk: 'walk0', w0wall: 'wall0', w1wall: 'wall1', w2wall: 'wall2', w3wall: 'wall3', door: 'doorsA', glass: 'tower' };
const bitmap = (buf, [o, l], size) => { const f = new Blob([new Uint8Array(buf, o, l)], { type: 'image/webp' }), q = { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }; return createImageBitmap(f, size ? { ...q, resizeWidth: size, resizeHeight: size, resizeQuality: 'high' } : q).catch(() => createImageBitmap(f)); };
const GLX = (() => { // small helpers for textures that three.js does not know
  const gl = renderer.getContext(), A = gl.TEXTURE_2D_ARRAY; let prog, fbo, src;
  const own = (tex, t) => { const p = renderer.properties.get(tex); p.__webglTexture = t; p.__webglInit = true; };
  const store = () => { for (const [k, v] of [[gl.UNPACK_FLIP_Y_WEBGL, false], [gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false], [gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE], [gl.UNPACK_ALIGNMENT, 4]]) gl.pixelStorei(k, v); };
  const array = (fmt, size, n, aniso) => { const t = gl.createTexture(); gl.bindTexture(A, t); gl.texStorage3D(A, Math.log2(size) + 1, fmt, size, size, n); gl.texParameteri(A, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(A, gl.TEXTURE_MAG_FILTER, gl.LINEAR); const e = gl.getExtension('EXT_texture_filter_anisotropic'); if (e && aniso > 1) gl.texParameterf(A, e.TEXTURE_MAX_ANISOTROPY_EXT, Math.min(aniso, gl.getParameter(e.MAX_TEXTURE_MAX_ANISOTROPY_EXT))); return t; };
  const put = (t, i, bmp, size) => { store(); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(A, t); gl.texSubImage3D(A, 0, 0, 0, i, size, size, 1, gl.RGBA, gl.UNSIGNED_BYTE, bmp); };
  // the four grey quarters of a relief picture become the four channels of one small picture
  const unpack = (t, i, bmp, size) => {
    if (!prog) { const sh = (k, s) => { const o = gl.createShader(k); gl.shaderSource(o, '#version 300 es\nprecision highp float; precision highp sampler2D;\n' + s); gl.compileShader(o); return o; }; prog = gl.createProgram(); gl.attachShader(prog, sh(gl.VERTEX_SHADER, 'void main(){ vec2 p = vec2(gl_VertexID & 1, gl_VertexID >> 1)*4. - 1.; gl_Position = vec4(p, 0., 1.); }')); gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, 'uniform sampler2D s; uniform int h; out vec4 o; void main(){ ivec2 p = ivec2(gl_FragCoord.xy); o = vec4(texelFetch(s, p, 0).r, texelFetch(s, p + ivec2(h, 0), 0).r, texelFetch(s, p + ivec2(0, h), 0).r, texelFetch(s, p + ivec2(h, h), 0).r); }')); gl.linkProgram(prog); fbo = gl.createFramebuffer(); src = gl.createTexture(); }
    store(); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, src); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE, bmp); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST);
    gl.bindFramebuffer(gl.FRAMEBUFFER, fbo); gl.framebufferTextureLayer(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, t, 0, i); gl.viewport(0, 0, size, size); for (const k of [gl.BLEND, gl.DEPTH_TEST, gl.SCISSOR_TEST, gl.CULL_FACE, gl.STENCIL_TEST]) gl.disable(k); gl.colorMask(true, true, true, true); gl.useProgram(prog); gl.bindVertexArray(null); gl.uniform1i(gl.getUniformLocation(prog, 's'), 0); gl.uniform1i(gl.getUniformLocation(prog, 'h'), size); gl.drawArrays(gl.TRIANGLES, 0, 3); gl.bindFramebuffer(gl.FRAMEBUFFER, null);
  };
  const mips = t => { gl.activeTexture(gl.TEXTURE0); gl.bindTexture(A, t); gl.generateMipmap(A); };
  return { gl, own, array, put, unpack, mips, free: () => { if (prog) { gl.deleteProgram(prog); gl.deleteFramebuffer(fbo); gl.deleteTexture(src); prog = null; } } };
})();
async function pool(n, jobs) { let i = 0; await Promise.all(Array.from({ length: n }, async () => { while (i < jobs.length) await jobs[i++](); })); }
async function cityFile(name) { const res = await fetch(name); if (!res.ok) throw new Error(name + ' ' + res.status); const buf = await res.arrayBuffer(), n = new DataView(buf).getUint32(0, true); return { buf, J: JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n))), base: 4 + n }; }
async function openCity() {
  const pics = cityFile(`vampire-city-${COMIC ? 'comic' : 'real'}.bin`); pics.catch(() => {}); const { buf, J, base } = await cityFile('vampire-city.bin'), get = (T, [o, l]) => new T(buf, base + o, l / T.BYTES_PER_ELEMENT);
  J.layers.forEach((k, i) => SHEET.L[k] = i); SHEET.win = J.nwin; SHEET.rooms = J.rooms; J.cuts.forEach((k, i) => SHEET.C[k] = i);
  for (const k in J.parts) { const p = J.parts[k], q = PARTS[k] = { l: p.l || 0, w: p.s?.[0], h: p.s?.[1] || 1, mid: p.mid, r: p.r }, m = 1 / (p.m || 2000); for (const [lod, d] of [['near', p.n], ['far', p.f]]) if (d) { const [nv, ni, P, NN, U_, A_, I, C_, S_] = d; q[lod] = { nv, ni, P: Float32Array.from(get(Int16Array, P), v => v * m), N: get(Int8Array, NN), U: get(Uint16Array, U_), A: get(Uint8Array, A_), I: get(Uint16Array, I), C: C_ && get(Uint8Array, C_), S: S_ && get(Uint8Array, S_) }; } }
  return { pictures: async () => {
    const { buf: pb, J: K, base: p0 } = await pics, at = ([o, l]) => [p0 + o, l], { gl, own, array, put, unpack, mips, free } = GLX, N = K.layers.length, NC = K.cuts.length, tc = array(gl.SRGB8_ALPHA8, SZ, N, 8), ta = array(gl.RGBA8, SZ / 2, N, 2), tk = array(gl.SRGB8_ALPHA8, SZ, NC, 4); for (const w of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D_ARRAY, w, gl.CLAMP_TO_EDGE); renderer.resetState();
    const cars = Promise.all([K.t_cars, K.n_cars].map(k => k && bitmap(pb, at(k)))).then(([b, r]) => { carTex.image = b; carTex.needsUpdate = true; if (r) { carRel.image = r; carRel.needsUpdate = true; } buildCars(J.cars, get); });
    await pool(6, [...K.layers.map(([k, c, a], i) => async () => { const [b, x] = await Promise.all([bitmap(pb, at(c), SZ), bitmap(pb, at(a), SZ)]); put(tc, i, b, SZ); unpack(ta, i, x, SZ / 2); b.close?.(); x.close?.(); renderer.resetState(); }), ...K.cuts.map(([k, c], i) => async () => { const b = await bitmap(pb, at(c), SZ); put(tk, i, b, SZ); b.close?.(); renderer.resetState(); })]);
    for (const t of [tc, ta, tk]) mips(t); free(); own(SHEET.tex, tc); own(SHEET.aux, ta); own(SHEET.cut, tk); renderer.resetState(); await cars;
  } };
}
const carTex = new THREE.Texture(); carTex.colorSpace = THREE.SRGBColorSpace; carTex.anisotropy = 4; carTex.flipY = false;
