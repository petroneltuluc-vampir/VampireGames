// ---------------------------------------------------------------- the forest is drawn like an anime film: light in flat steps, clear shadows, ink outlines
if (CTF) {
  const C = THREE.ShaderChunk, NL = 'float dotNL = saturate( dot( geometryNormal, directLight.direction ) );';
  for (const k of ['lights_lambert_pars_fragment', 'lights_phong_pars_fragment']) C[k] = 'float celStep(float d){ float w = max(fwidth(d), .004); return smoothstep(.14 - w, .14 + w, d)*.74 + smoothstep(.66 - w, .66 + w, d)*.26; }\n' + C[k].replace(NL, 'float dotNL = celStep(dot(geometryNormal, directLight.direction));');
}
// An outline: the same shape once more, a little thicker, dark, and only its far side is drawn. w: how thick (share of the distance)
function inkMat(w = .0042, color = '#2a1a22') {
  const m = new THREE.MeshBasicMaterial({ color, side: THREE.BackSide });
  m.onBeforeCompile = sh => { sh.vertexShader = sh.vertexShader.replace('#include <project_vertex>', `#include <project_vertex>
{ vec3 nI = normal;
#ifdef USE_INSTANCING
nI = mat3(instanceMatrix)*nI;
#endif
gl_Position = projectionMatrix*(mvPosition + vec4(normalize(normalMatrix*nI + 1e-5)*clamp(-mvPosition.z, 1., 110.)*${w.toFixed(5)}, 0.)); }`); };
  m.customProgramCacheKey = () => 'ink' + w; return m;
}
const INK = CTF && inkMat();
const inked = m => { const o = new THREE.Mesh(m.geometry, INK); o.position.copy(m.position); o.quaternion.copy(m.quaternion); o.scale.copy(m.scale); return o; };
