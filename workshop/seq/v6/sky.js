  // the forest behind the forest: rows of dim trunks in the mist, and light that falls through the crowns
  const dayFrag = 'uniform float uQ;\n' + nightFragHead + `
    float st(float e, float v){ float w = max(fwidth(v), .003); return smoothstep(e - w, e + w, v); }
    void main(){ vec3 d = normalize(vP); float h = d.y, az = atan(d.x, d.z); vec3 c = mix(mid, top, st(.16, h)*.35 + st(.42, h)*.4);
      for (int i = 0; i < 3; i++) { float k = float(i), n = 13. - k*3., x = az/6.28318*n + k*.37, id = floor(x), r = h1(vec3(id - n*floor(id/n), k, 3.)), f = abs(fract(x) - .5 - (r - .5)*.5), w = .13 + .12*r + .07*exp(-max(h, 0.)*12.);
        float t = 1. - st(w, f); vec3 tc = mix(mid, vec3(.12, .3, .3), .16 + .15*k); c = mix(c, tc, t*step(.18, r)); }
      float can = n3(d*vec3(5., 7., 5.))*.7 + n3(d*13.)*.3 + (h - .5)*.5; vec3 leaf = mix(mid, vec3(.1, .34, .2), .55); c = mix(c, leaf, st(.52, can)*st(.1, h)); c = mix(c, leaf*vec3(.7, .8, .8), st(.66, can)*st(.1, h)); 
      float s = max(dot(d, sun), 0.); c += vec3(1., .9, .55)*(st(.975, s)*.3 + st(.9, s)*.12 + st(.78, s)*.07); c = mix(mid, c, smoothstep(-.02, .1, h));
      gl_FragColor = vec4(c, 1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
    }`;
