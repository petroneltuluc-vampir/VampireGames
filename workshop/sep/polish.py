S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/sep/'
def one(s,a,b):
    assert s.count(a)==1,(a[:70],s.count(a)); return s.replace(a,b)
v=open(S+'views.js').read()
i=v.index("  const at = (i, rx, ry) => {"); j=v.index("  const t = h('section'",i)
v=v[:i]+"""  // [seat, cards] for every place, going round from you; in % of the table
  const PLACE = { 2: [[[50, 95], [50, 78]], [[50, 9], [50, 38]]], 3: [[[50, 95], [50, 78]], [[17, 14], [27, 47]], [[83, 14], [73, 47]]], 4: [[[50, 95], [50, 79]], [[14, 26], [22, 62]], [[50, 9], [50, 39]], [[86, 26], [78, 62]]] };
  const at = (i, what) => { const [x, y] = PLACE[n][me >= 0 ? (i - me + n) % n : i][what]; return `left:${x}%;top:${y}%`; };
"""+v[j:]
v=one(v,"at(i, n === 3 ? 20 : 17, n === 4 ? 23 : 18)","at(i, 1)")
v=one(v,"style: at(i, 37, 46)","style: at(i, 0)")
v=one(v,"""  for (let i = 0; i < n; i++) {
    const s = V.seats[i], turn""","""  for (let i = 0; i < n; i++) {
    if (i === me) continue; // your place is the panel with your cards, right below
    const s = V.seats[i], turn""")
v=one(v,"  bar.append(hand.length ? handEl : h('p', { class: 'sub', style: 'text-align:center', text: 'No cards left in this game.' }),","  if (V.phase !== 'play') { const a = actionArea(); if (a) bar.append(h('div', { class: 'row', style: 'justify-content:center' }, a)); }\n  bar.append(hand.length ? handEl : '',")
v=one(v,"class: 'rt esc'","class: 'rt sep'")
open(S+'views.js','w').write(v)
b=open(S+'build.py').read()
b=one(b,".rt.esc{aspect-ratio:1/1.35}",""".rt.sep{aspect-ratio:1/.86;margin-top:0}
.rt.sep .rt-felt{inset:7% 4% 1%}
.rt.sep .rt-trump .card,.rt.sep .rt-trump .none{--w:40px;width:40px}
.rt.sep .rt-trump .none{font-size:.62rem}
.stk .card{isolation:isolate}""")
b=one(b,"one(\"item('Hand', String(V.round))\",\"item('Game', String(V.round))\")","""one("item('Table', V.code), item('Hand', String(V.round)), item('Deck', `${V.deckCount} left`),","item('Game', String(V.round)),")
one("  if (lm || V.phase !== 'play') {","  if (lm) {")
one("    if (V.phase !== 'play') { mid.append(statusLine()); const a = actionArea(); if (a) mid.append(a); }\\n","")
one("  $main.append(scorePanel());","  $main.append(scorePanel());\\n  $main.append(h('p', { class: 'sub', style: 'text-align:center', text: `Table ${V.code}` }));")""")
open(S+'build.py','w').write(b)
p='/home/user/wizard-repo/index.html'; s=open(p).read()
s=one(s,"@media (min-width:760px){.tiles{grid-template-columns:repeat(4,minmax(0,1fr))}}","@media (max-width:759px){.tiles a.tile:last-child{grid-column:1/-1}.tiles a.tile:last-child img{aspect-ratio:2.1;object-position:50% 78%}}\n@media (min-width:760px){.tiles{grid-template-columns:repeat(5,minmax(0,1fr))}}")
s=one(s,"a.tile img{width:100%;aspect-ratio:1.12;object-fit:cover;display:block}\n",""); s=one(s,".tiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}",".tiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}\na.tile img{width:100%;aspect-ratio:1.12;object-fit:cover;display:block}")
open(p,'w').write(s)
