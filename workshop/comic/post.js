/* ---------- comic style: the finished picture is drawn once more, in few flat tones and with ink lines ---------- */
const INKPASS = COMIC && (() => {
  const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), sc = new THREE.Scene(), size = new THREE.Vector2(), fine = renderer.extensions.has('EXT_color_buffer_float') || renderer.extensions.has('EXT_color_buffer_half_float'); let rt = null;
  const make = quick => new THREE.ShaderMaterial({ defines: quick ? { QUICK: 1 } : {}, depthTest: false, depthWrite: false, uniforms: { t: { value: null }, z: { value: null }, px: { value: new THREE.Vector2() }, w: { value: 1 }, ex: { value: 1.34 }, nf: { value: new THREE.Vector2(.25, 420) } }, vertexShader: 'varying vec2 u; void main(){ u = uv; gl_Position = vec4(position.xy, 0., 1.); }', fragmentShader: `varying vec2 u; uniform sampler2D t; uniform highp sampler2D z; uniform vec2 px, nf; uniform float w, ex;
  float D(vec2 o){ return texture2D(z, u + o*px*w).x; }
  float stp(float e, float v, float s){ return smoothstep(e - s, e + s, v); }
  void main(){
    vec3 c = texture2D(t, u).rgb;
    #ifndef QUICK
    c = c*2. + texture2D(t, u + px*vec2(1.5,.5)).rgb + texture2D(t, u + px*vec2(-1.5,-.5)).rgb + texture2D(t, u + px*vec2(-.5,1.5)).rgb + texture2D(t, u + px*vec2(.5,-1.5)).rgb; c /= 6.;
    #endif
    c = min(c, 6.)*ex;
    // brightness in five flat steps; the colour itself stays
    float l = dot(c, vec3(.3,.5,.2)), v = pow(l/(l + .55), .8), s = clamp(fwidth(v)*.7, .004, .03);
    float q = .003 + .017*stp(BA, v, s) + .05*stp(BB, v, s) + .15*stp(BC, v, s) + .42*stp(BD, v, s);
    float mx = max(c.r, max(c.g, c.b)), mn = min(c.r, min(c.g, c.b)), sat = (mx - mn)/max(mx, .001); vec3 hue = c/max(l, .001);
    // black blue and violet; warm light stays yellow, blood and eyes stay red
    vec3 cold = mix(vec3(.62,.5,2.3), vec3(.92,.96,1.35), smoothstep(.05, .5, q)); float warm = smoothstep(.16, .42, (c.r - c.b)/max(mx, .001))*smoothstep(.004, .02, mx), red = warm*smoothstep(2.1, 3.6, c.r/max(c.g, .001))*smoothstep(.28, .6, c.b/max(c.g, .001)), green = smoothstep(1.04, 1.22, c.g/max(max(c.r, c.b), .001));
    vec3 col = mix(cold, mix(mix(vec3(2.,.62,.5), vec3(1.65,.95,.28), smoothstep(.05, .5, q)), vec3(3.1,.1,.2), red), warm); float neon = smoothstep(.45, .75, sat)*smoothstep(.12, .4, l)*(1. - warm); col = mix(col, hue*.9, neon); col = mix(col, vec3(.62,1.22,.55), green*(1. - neon));
    vec3 o = col*q*1.15;
    // ink: on a flat surface the depth changes evenly, so every bend and every outline shows up
    float d = D(vec2(0.)), k = 1. - d, e = max(abs(D(vec2(1,0)) + D(vec2(-1,0)) - 2.*d), abs(D(vec2(0,1)) + D(vec2(0,-1)) - 2.*d)); 
    #ifndef QUICK
    e = max(e, .7*max(abs(D(vec2(.7,.7)) + D(vec2(-.7,-.7)) - 2.*d), abs(D(vec2(.7,-.7)) + D(vec2(-.7,.7)) - 2.*d)));
    #endif
    float dist = nf.x*nf.y/(nf.y - d*(nf.y - nf.x)), ink = smoothstep(.016, .045, e/max(k, 1e-5))*(1. - smoothstep(45., 110., dist))*step(d, .99999);
    o = mix(o, vec3(.006,.004,.016), ink);
    gl_FragColor = vec4(o, 1.);
    #include <colorspace_fragment>
  }`.replace('BA', '.075').replace('BB', '.19').replace('BC', '.36').replace('BD', '.57'), toneMapped: false }), mats = [make(false), make(true)];
  const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), mats[0]); quad.frustumCulled = false; sc.add(quad);
  return { draw(world) {
    const n = level < 2 ? 4 : 0, m = quad.material = mats[level < 3 ? 0 : 1]; renderer.getDrawingBufferSize(size); if (!rt || rt.width !== size.x || rt.height !== size.y || rt.samples !== n) { if (rt) { rt.depthTexture.dispose(); rt.dispose(); } rt = new THREE.WebGLRenderTarget(size.x, size.y, { type: fine ? THREE.HalfFloatType : THREE.UnsignedByteType, samples: n, depthTexture: new THREE.DepthTexture(size.x, size.y) }); }
    renderer.setRenderTarget(rt); world(); renderer.setRenderTarget(null); m.uniforms.t.value = rt.texture; m.uniforms.z.value = rt.depthTexture; m.uniforms.px.value.set(1 / size.x, 1 / size.y); m.uniforms.w.value = Math.max(1, size.y / 430); m.uniforms.ex.value = renderer.toneMappingExposure; renderer.render(sc, cam);
  } };
})();
