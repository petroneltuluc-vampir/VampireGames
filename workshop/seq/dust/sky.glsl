    // the ship graveyard: a sky full of dust, a pale sun, a dead planet, and wreckage that still falls down
    void main(){ vec3 d = normalize(vP); float h = d.y, az = atan(d.x, d.z), wv = .014*sin(az*3.) + .007*sin(az*7. + 1.);
      vec3 c = mix(mid, top, .16*st(.1, h + wv) + .2*st(.19, h - wv) + .22*st(.3, h + wv) + .22*st(.45, h - wv) + .2*st(.64, h));
      vec3 m = normalize(vec3(.62, .44, .52)); float e = dot(d, m); if (e > .8) { vec3 ux = normalize(cross(vec3(0., 1., 0.), m)), uy = cross(m, ux); vec2 q = vec2(dot(d, ux), dot(d, uy))/e/.3; float l = length(q), lit = 1. - st(.98, length(q - vec2(-.34, .3))); vec3 pc = mix(vec3(.42, .5, .55), vec3(.86, .8, .7), lit); pc *= 1. - .13*st(.58, n3(vec3(q*4., 2.))); c = mix(c, pc, (1. - st(1., l))*(.3 + .45*lit)); }
      float s = max(dot(d, sun), 0.); c = mix(c, vec3(1., .93, .74), st(.93, s)*.2 + st(.965, s)*.25); c = mix(c, vec3(1., .98, .9), st(.9925, s));
      for (int i = 0; i < 3; i++) { float k = float(i), y = .1 + .12*k; float cd = n3(vec3(d.x*2.6, h*20. + k*7., d.z*2.6))*.68 + n3(vec3(d.x*8., h*38., d.z*8. + k))*.32 - abs(h - y)*4.6; c = mix(c, mix(vec3(.93, .79, .58), vec3(.55, .6, .6), k*.5), st(.46, cd)*.6); c = mix(c, mix(vec3(1., .9, .7), vec3(.7, .72, .7), k*.5), st(.56, cd)*.55); }
      if (uQ < .5) for (int i = 0; i < 4; i++) { float k = float(i), t = fract(uT*.035 + k*.27), a0 = -2.6 + k*1.5; float x = az - a0; x -= 6.2832*floor(x/6.2832 + .5); vec2 p = vec2(x, h), hd = vec2(-.35 + .5*t, .75 - .62*t), dr = normalize(vec2(.5, -.62)); vec2 r = p - hd; float al = dot(r, -dr), ac = abs(dot(r, vec2(dr.y, -dr.x))); float on = smoothstep(0., .1, t)*(1. - smoothstep(.85, 1., t)); if (al > -.01) { float w = .0025 + al*.018; c = mix(c, vec3(.42, .38, .36), (1. - st(w, ac))*(1. - st(.4, al))*.45*on*(1. - al*1.6)); c = mix(c, vec3(1., .6, .2), (1. - st(.004, ac))*(1. - st(.05, al))*on); } }
      c = mix(mid, c, smoothstep(-.02, .05, h)); gl_FragColor = vec4(c, 1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
    }
