// The ground of the alien forest: smooth violet in three flat tones, and the bright paths, orange towards one base and blue towards the other
function alienGround(mat) {
  mat.onBeforeCompile = sh => {
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vMW;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvMW = position;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vMW;\n' + GLSL_NOISE + '\n' + GLSL_STEP).replace('#include <color_fragment>', `
{ vec2 p = vMW.xz; float a = sn2(p*.022)*.72 + sn2(p*.06 + 5.)*.28, t = p.x/265., in_ = step(abs(t), 1.), w = clamp(t, -1., 1.)*1.5708, side = smoothstep(-.75, .75, t);
  vec3 c = mix(vec3(.27, .17, .56), vec3(.35, .23, .66), step2(.42, a)); c = mix(c, vec3(.45, .32, .76), step2(.6, a)); c = mix(c, vec3(.56, .43, .84), step2(.76, a));
  vec3 way = side < .5 ? mix(vec3(1., .56, .24), vec3(1., .62, .62), side*2.) : mix(vec3(1., .62, .62), vec3(.3, .68, 1.), side*2. - 1.);
  float d = 1e3; ${'0., 165., -165.'.split(', ').map(A => `d = min(d, abs(p.y - (${A})*cos(w))/length(vec2(1., (${A})*.005927*sin(w))));`).join(' ')} d = mix(length(vec2(abs(p.x) - 265., p.y)), d, in_);
  d = min(d, abs(length(p) - 24.) + 4.); for (int k = 0; k < 2; k++) d = min(d, max(0., length(p - vec2(k == 0 ? -265. : 265., 0.)) - 13.));
  float edge = d + (sn2(p*.11) - .5)*1.6; c = mix(c, mix(c, way, .45), 1. - step2(9.8, edge)); c = mix(c, way, 1. - step2(8., edge)); c = mix(c, mix(way, vec3(1., .93, .78), .6), 1. - step2(5.4, edge));
  diffuseColor.rgb = c; }`);
  };
  mat.customProgramCacheKey = () => 'alienGround'; return mat;
}
