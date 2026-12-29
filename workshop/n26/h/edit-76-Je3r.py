W='/tmp/claude-0/s/419743353919/scratchpad/n26/wt/'
def edit(f,L):
    s=open(W+f,encoding='utf8').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(W+f,'w',encoding='utf8').write(s)
edit('racing/helmet.js',[
 ("line(L, .0042, .75);","line(L, .0062, .8);"),("line(Q, .0028, .55);","line(Q, .004, .6);"),
 ("    for (let i = 0; i < n; i++) for (const m of [1, 2, 3]) { const a = rays[i][m], b = rays[(i + 1) % n][m]; if (a && b && R() < .85 - m * .2) line([a, [(a[0] + b[0]) / 2 + (R() - .5) * .02, (a[1] + b[1]) / 2 + (R() - .5) * .02], b], .0026, .55); }",
  """    for (let i = 0; i < n; i++) for (const m of [1, 2, 3, 4]) { // splinters between the rays: some catch the light
      const X = rays[i], Y = rays[(i + 1) % n], a = X[m], b = Y[m]; if (!a || !b) break; const k = R() < .55 ? .05 + R() * .2 / m : 0; if (k) for (const p of [X[m - 1], a, b, X[m - 1], b, Y[m - 1]]) { P.push(p[0], p[1], 0); U.push(0, k, 1); }
      if (R() < .95 - m * .18) line([a, [(a[0] + b[0]) / 2 + (R() - .5) * .02, (a[1] + b[1]) / 2 + (R() - .5) * .02], b], .004, .6);
    }"""),
])
