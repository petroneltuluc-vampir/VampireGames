a=s.index("    // black blue and violet; warm light stays"); b=s.index("    // ink: on a flat surface",a)
s=s[:a]+"""    // the colours of the things stay; the darkest steps lean to night blue, light from lamps stays warm
    vec3 hue = c/max(l, .001); float g = dot(hue, vec3(.3,.5,.2)); hue = max(mix(vec3(g), hue, 1.18), 0.); vec3 o = hue*q*1.15 + vec3(.004,.004,.017)*(1. - smoothstep(.0, .2, q));
"""+s[b:]
s=s.replace("float mx = max(c.r, max(c.g, c.b)), mn = min(c.r, min(c.g, c.b)), sat = (mx - mn)/max(mx, .001); vec3 hue = c/max(l, .001);","")
a=s.index("    #ifndef QUICK\n    c = c*2."); b=s.index("#endif\n",a)+7; s=s[:a]+s[b:]
