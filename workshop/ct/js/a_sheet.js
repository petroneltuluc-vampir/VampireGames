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
// small unpacker for deflate data, so that phones without DecompressionStream can read the shapes too
function inflate(src, size) {
  const out = new Uint8Array(size), LB = [3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15, 17, 19, 23, 27, 31, 35, 43, 51, 59, 67, 83, 99, 115, 131, 163, 195, 227, 258], LX = [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 0], DB = [1, 2, 3, 4, 5, 7, 9, 13, 17, 25, 33, 49, 65, 97, 129, 193, 257, 385, 513, 769, 1025, 1537, 2049, 3073, 4097, 6145, 8193, 12289, 16385, 24577], DX = DB.map((_, i) => i < 2 ? 0 : (i >> 1) - 1);
  let p = 0, bits = 0, n = 0, o = 0; const need = k => { while (n < k) { bits |= src[p++] << n; n += 8; } }, get = k => { need(k); const v = bits & (1 << k) - 1; bits >>>= k; n -= k; return v; };
  const table = lens => { const cnt = new Uint16Array(16), next = new Uint16Array(16), t = new Uint16Array(32768); for (const l of lens) cnt[l]++; cnt[0] = 0; for (let l = 1, c = 0; l < 16; l++) next[l] = c = c + cnt[l - 1] << 1; lens.forEach((l, s) => { if (!l) return; let r = 0, v = next[l]++; for (let i = 0; i < l; i++) { r = r << 1 | v & 1; v >>= 1; } for (; r < 32768; r += 1 << l) t[r] = s << 4 | l; }); return t; };
  const sym = t => { need(15); const e = t[bits & 32767]; bits >>>= e & 15; n -= e & 15; return e >> 4; };
  for (let last = 0; !last;) {
    last = get(1); const kind = get(2); let L, D; if (!kind) { p -= n >> 3; bits = n = 0; const l = src[p] | src[p + 1] << 8; p += 4; out.set(src.subarray(p, p + l), o); o += l; p += l; continue; }
    if (kind === 1) { L = table(Array.from({ length: 288 }, (_, i) => i < 144 ? 8 : i < 256 ? 9 : i < 280 ? 7 : 8)); D = table(Array(30).fill(5)); }
    else { const a = get(5) + 257, b = get(5) + 1, c = get(4) + 4, cl = Array(19).fill(0), q = []; for (let i = 0; i < c; i++) cl[[16, 17, 18, 0, 8, 7, 9, 6, 10, 5, 11, 4, 12, 3, 13, 2, 14, 1, 15][i]] = get(3); const C = table(cl); while (q.length < a + b) { const s = sym(C); if (s < 16) q.push(s); else { const v = s === 16 ? q[q.length - 1] : 0; for (let k = s === 16 ? 3 + get(2) : s === 17 ? 3 + get(3) : 11 + get(7); k--;) q.push(v); } } L = table(q.slice(0, a)); D = table(q.slice(a)); }
    for (let s; (s = sym(L)) !== 256;) if (s < 256) out[o++] = s; else { const l = LB[s - 257] + get(LX[s - 257]), d = sym(D), e = DB[d] + get(DX[d]); for (let i = 0; i < l; i++, o++) out[o] = out[o - e]; }
  }
  if (o !== size) throw new Error('shapes: ' + o + ' of ' + size); return out;
}
// the numbers are stored as steps from point to point, column by column, low and high bytes apart
const undo = (T, b, o, l, nv) => { const two = T.BYTES_PER_ELEMENT > 1, n = two ? l / 2 : l, w = nv ? n / nv : 1, out = new T(n); for (let c = 0, k = o; c < w; c++) for (let j = c, v = 0; j < n; j += w, k++) { if (two) { const z = b[k] | b[k + n] << 8; v += z >> 1 ^ -(z & 1); } else v += b[k]; out[j] = v; } return out; };
async function cityFile(name, small) { const res = await fetch(name); if (!res.ok) throw new Error(name + ' ' + res.status); const raw = await res.arrayBuffer(), buf = small ? inflate(new Uint8Array(raw, 4), new DataView(raw).getUint32(0, true)).buffer : raw, n = new DataView(buf).getUint32(0, true); return { buf, J: JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n))), base: 4 + n }; }
async function openCity() {
  const pics = cityFile(`vampire-city-${COMIC ? 'comic' : 'real'}.bin`); pics.catch(() => {}); const { buf, J, base } = await cityFile('vampire-city.bin', 1), all = new Uint8Array(buf), get = (T, [o, l], nv) => undo(T, all, base + o, l, nv);
  J.layers.forEach((k, i) => SHEET.L[k] = i); SHEET.win = J.nwin; SHEET.rooms = J.rooms; J.cuts.forEach((k, i) => SHEET.C[k] = i);
  for (const k in J.parts) { const p = J.parts[k], q = PARTS[k] = { small: /^(boards|pipe|plinth|acbox|ebox|vent|bag|lampglass|grate|hydrant|chunk|bulb|barrel|coals|barrier|bench)/.test(k), l: p.l || 0, w: p.s?.[0], h: p.s?.[1] || 1, mid: p.mid, r: p.r }, m = 1 / (p.m || 2000); for (const [lod, d] of [['near', p.n], ['far', p.f]]) if (d) { const [nv, ni, P, NN, U_, A_, I, C_, S_] = d; q[lod] = { nv, ni, P: Float32Array.from(get(Int16Array, P, nv), v => v * m), N: get(Int8Array, NN, nv), U: get(Uint16Array, U_, nv), A: get(Uint8Array, A_, nv), I: get(Uint16Array, I), C: C_ && get(Uint8Array, C_, nv), S: S_ && get(Uint8Array, S_, nv) }; } }
  return { pictures: async () => {
    const { buf: pb, J: K, base: p0 } = await pics, at = ([o, l]) => [p0 + o, l], { gl, own, array, put, unpack, mips, free } = GLX, N = K.layers.length, NC = K.cuts.length, tc = array(gl.SRGB8_ALPHA8, SZ, N, 8), ta = array(gl.RGBA8, SZ / 2, N, 2), tk = array(gl.SRGB8_ALPHA8, SZ, NC, 4); for (const w of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D_ARRAY, w, gl.CLAMP_TO_EDGE); renderer.resetState();
    const cars = Promise.all([K.t_cars, K.n_cars].map(k => k && bitmap(pb, at(k)))).then(([b, r]) => { carTex.image = b; carTex.needsUpdate = true; if (r) { carRel.image = r; carRel.needsUpdate = true; } buildCars(J.cars, get); });
    await pool(6, [...K.layers.map(([k, c, a], i) => async () => { const [b, x] = await Promise.all([bitmap(pb, at(c), SZ), bitmap(pb, at(a), SZ)]); put(tc, i, b, SZ); unpack(ta, i, x, SZ / 2); b.close?.(); x.close?.(); renderer.resetState(); }), ...K.cuts.map(([k, c], i) => async () => { const b = await bitmap(pb, at(c), SZ); put(tk, i, b, SZ); b.close?.(); renderer.resetState(); })]);
    for (const t of [tc, ta, tk]) mips(t); free(); own(SHEET.tex, tc); own(SHEET.aux, ta); own(SHEET.cut, tk); renderer.resetState(); await cars;
  } };
}
const carTex = new THREE.Texture(); carTex.colorSpace = THREE.SRGBColorSpace; carTex.anisotropy = 4; carTex.flipY = false;
