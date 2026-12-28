  // the alien forest: a mint sky in flat bands, a huge pale planet with a ring, long yellow clouds, hills far away
  const dayFrag = 'uniform float uQ;\n' + nightFrag.slice(0, nightFrag.indexOf('void main')) + `
    vec3 planet(vec3 c, vec3 d, vec3 m, float r, float tilt, vec3 a, vec3 b, vec3 rc){ float e = dot(d, m); if (e < .3) return c; vec3 ux = normalize(cross(vec3(0., 1., 0.), m)), uy = cross(m, ux); vec2 q = vec2(dot(d, ux), dot(d, uy))/e/r; q = mat2(cos(tilt), -sin(tilt), sin(tilt), cos(tilt))*q; if (abs(q.x) > 2.6) return c;
      float l = length(q), disc = 1. - st(1., l), o = length(vec2(q.x, q.y*4.2)), ring = st(1.38, o)*(1. - st(2.25, o))*(1. - .75*st(1.76, o)*(1. - st(1.84, o)));
      float bd = q.y*5. + .5*sin(q.x*2.4 + 1.); vec3 pc = mix(a, b, st(.0, sin(bd*1.7))*.55); pc = mix(pc, a*vec3(.62, .66, .86), st(.18, length(q - vec2(-.42, .4)) - .92)); 
      c = mix(c, rc, ring*.8*step(0., q.y)); c = mix(c, pc, disc); c = mix(c, mix(rc, vec3(1.), .25*st(1.84, o)), ring*step(q.y, 0.)); return c; }
    void main(){ vec3 d = normalize(vP); float h = d.y, az = atan(d.x, d.z), wv = .016*sin(az*3.) + .008*sin(az*7. + 1.);
      vec3 c = mix(mid, top, .2*st(.12, h + wv) + .22*st(.23, h - wv) + .22*st(.37, h + wv) + .2*st(.54, h - wv) + .16*st(.74, h));
      float s = max(dot(d, sun), 0.); c = mix(c, vec3(1., .97, .7), st(.9, s)*.14 + st(.95, s)*.2); c = mix(c, vec3(1., .99, .86), st(.985, s));
      c = planet(c, d, normalize(vec3(.74, .27, -.6)), .27, .34, vec3(1., .58, .56), vec3(1., .74, .62), vec3(1., .9, .66));
      c = planet(c, d, normalize(vec3(-.9, .5, -.3)), .07, -.5, vec3(.62, .52, .92), vec3(.74, .64, .98), vec3(.86, .8, 1.));
      float cl = n3(vec3(d.x*2.4, h*13., d.z*2.4) + 3.)*.7 + n3(vec3(d.x*7., h*30., d.z*7.))*.3; float on = smoothstep(.06, .16, h)*(1. - smoothstep(.4, .62, h)); c = mix(c, vec3(1., .96, .78), st(.6, cl)*.6*on); c = mix(c, vec3(1., 1., .93), st(.69, cl)*.6*on);
      float g1 = .075 + .03*sin(az*3. + 1.) + .018*sin(az*8.), g2 = .04 + .02*sin(az*5. + 2.) + .012*sin(az*11.); c = mix(c, mix(mid, vec3(.5, .6, .88), .3), st(0., g1 - h)); c = mix(c, mix(mid, vec3(.5, .42, .86), .42), st(0., g2 - h));
      c = mix(mid, c, smoothstep(-.03, .05, h)); gl_FragColor = vec4(c, 1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
    }`;
