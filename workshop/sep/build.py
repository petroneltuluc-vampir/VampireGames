import re
R='/home/user/wizard-repo/'; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/sep/'
s=open(R+'escoba.html').read(); rd=lambda f:open(S+f).read()
def one(a,b):
    global s
    assert s.count(a)==1,(a[:80],s.count(a)); s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(a[:80],s.count(a)); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
cut("const SUITS = [","/* ================= local storage",rd('rules.js'))
cut("/* ---------- playing a card ----------","/* ================= card scenes",rd('views.js'))
cut("/* ================= card scenes","/* ================= boot",rd('art.js')+"""const cardCache = {};
const sceneURL = c => cardCache[c] || (cardCache[c] = `url("data:image/svg+xml,${encodeURIComponent(cardSVG(c))}")`);

""")
# host
one("target: G.target || 21, mustTake: !!G.mustTake, figures: G.figures || 'robots',","target: G.target || 3,")
one("['round', 'dealer', 'turn', 'table', 'teams', 'escobas', 'scores', 'history', 'lastMove', 'lastTable']","['round', 'dealer', 'turn', 'leader', 'decide', 'trick', 'lastTrick', 'teams', 'scores', 'history']")
one("v.capturedCounts = G.captured.map(x => x.length);","v.points = G.captured.map(pointsIn);")
one("if ([11, 15, 21, 31].includes(a.target)) g.target = a.target;\n      if (typeof a.mustTake === 'boolean') g.mustTake = a.mustTake;\n      if (a.figures === 'classic' || a.figures === 'robots') g.figures = a.figures;","if ([1, 3, 5, 7].includes(a.target)) g.target = a.target;")
one("g.target = g.target || 21","g.target = g.target || 3")
cut("    case 'play': {","    case 'next':","""    case 'play': {
      if (g.phase !== 'play' || g.turn !== me || !g.hands[me].includes(a.c)) break;
      if (g.decide && !cuts(a.c, g.trick[0].c, n)) break;
      g.hands[me] = g.hands[me].filter(x => x !== a.c);
      g.trick.push({ p: me, c: a.c });
      afterCard(g); changed = true;
      break;
    }
    case 'stop': // the leader lets the trick go
      if (g.phase !== 'play' || g.turn !== me || !g.decide) break;
      endTrick(g); changed = true;
      break;
""")
one("target: g.target, mustTake: g.mustTake, figures: g.figures, chat","target: g.target, chat")
# client view
cut("function soundEscoba()","function isMyTurn(v)","""function soundTake() { // points for your side
  const a = audio(); if (!a) return;
  const t = a.currentTime;
  [523, 659, 784, 1047].forEach((f, i) => tone(a, f, t + i * 0.09, 0.4, 'triangle', 0.13));
}
function receiveView(v) {
  pending = false;
  const prev = V, lt = v.lastTrick ? v.lastTrick.id : null, ended = !!lt && !!prev && prev.phase !== 'lobby' && !(prev.lastTrick && prev.lastTrick.id === lt);
  if (prev && prev.phase !== 'lobby' && v.phase !== 'lobby') {
    const cards = v.trick.length > prev.trick.length ? v.trick : ended && v.lastTrick.cards.length > prev.trick.length ? v.lastTrick.cards : null;
    if (cards) { const by = cards[cards.length - 1].p, n = v.seats.length; if (by !== v.me) { const k = v.me >= 0 ? (by - v.me + n) % n : by; soundCard(0.7 * Math.cos((90 + k * 360 / n) * Math.PI / 180)); } }
    if (ended && v.me >= 0 && v.lastTrick.pts && (v.teams ? v.lastTrick.by % 2 === v.me % 2 : v.lastTrick.by === v.me)) setTimeout(soundTake, 350);
  }
  if (ended) { holdUntil = Date.now() + 2400; setTimeout(render, 2450); } // leave the finished trick on the table for a moment
  if (role === 'client' && v.me >= 0) { const last = lsGet('lastjoined'); if (!last || last.name !== v.code || Date.now() - (last.at || 0) > 60000) lsSet('lastjoined', { name: v.code, at: Date.now() }); }
  const wasMyTurn = V && isMyTurn(V);
  V = v;
  if (!wasMyTurn && isMyTurn(V)) { soundTurn(); try { navigator.vibrate && navigator.vibrate(60); } catch {} }
  render();
}
""")
cut("function cardEl(c, opts = {}) {","function render() {","""function cardEl(c, opts = {}) {
  const back = c === 'X', words = { 11: 'Jack', 12: 'Queen', 13: 'King', 14: 'Ace' };
  const label = back ? 'Card back' : `${words[rankOf(c)] || rankOf(c)} of ${SUITNAME[suitOf(c)]}` + (isPoint(c) ? ', 1 point' : '');
  const el = h(opts.onclick ? 'button' : 'div', { class: 'card' + (opts.small ? ' small' : '') + (back ? ' back' : ' sp') + (opts.state ? ' ' + opts.state : ''), 'aria-label': label, title: label, onclick: opts.onclick, disabled: opts.disabled },
    !back && isPoint(c) ? h('span', { class: 'vchip', text: '★' }) : null);
  if (!back) el.style.setProperty('--scene', sceneURL(c));
  return el;
}

""")
one(": `Round ${g.round} of ${g.maxRounds}`",": `Game ${g.round}`")
one("'Game finished'","'Match finished'")
i=s.index("  const rulesBox = h('div'"); j=s.index("  rulesBox.append(h('p', { class: 'sub', text: 'With 2 or 3",i)
s=s[:i]+"""  const rulesBox = h('div', { class: 'wrap', style: 'gap:8px' }, h('div', { class: 'label', text: 'Length of the match' }));
  const gamesTxt = x => x === 1 ? '1 game' : `first to win ${x} games`;
  if (isHost) rulesBox.append(h('div', { class: 'row' }, ...[1, 3, 5, 7].map(x => h('button', { class: V.target === x ? 'primary' : '', 'aria-pressed': String(V.target === x), onclick: () => act({ t: 'settings', target: x }), text: x })), h('span', { class: 'sub', text: gamesTxt(V.target) })));
  else rulesBox.append(h('p', { class: 'sub', text: `The match: ${gamesTxt(V.target)}.` }));
  rulesBox.append(h('div', { class: 'row', style: 'gap:6px' }, ...['H11', 'S12', 'D13', 'C14', 'H7'].map(c => cardEl(c, { small: true }))));
"""+s[j:]
one("everyone plays for themselves. With 4, partners","everyone plays for themselves. With 4 players, partners")
one("item('Table', V.code), item('Hand', String(V.round)), item('Deck', `${V.deckCount} left`),","item('Game', String(V.round)),")
one("  if (lm || V.phase !== 'play') {","  if (lm) {")
one("    if (V.phase !== 'play') { mid.append(statusLine()); const a = actionArea(); if (a) mid.append(a); }\n","")
one("  $main.append(scorePanel());","  $main.append(scorePanel());\n  $main.append(h('p', { class: 'sub', style: 'text-align:center', text: `Table ${V.code}` }));")
one("item(sideName(s), `${sc} of ${V.target}`)","item(sideName(s), `${sc} won`)")
# css
cut("/* Escoba */","</style>",""".card.sp{background:#fffdf7 var(--scene) center/100% 100% no-repeat;border:1px solid #cdbf9f;color:#2a2118;text-shadow:none;box-shadow:0 2px 0 rgba(0,0,0,.35)}
.card.sp::before{display:none}
.card .vchip{position:absolute;top:calc(var(--w)*.05);right:calc(var(--w)*.05);width:calc(var(--w)*.2);height:calc(var(--w)*.2);border-radius:50%;font-size:calc(var(--w)*.13);display:flex;align-items:center;justify-content:center;line-height:1;z-index:1;font-family:var(--body)}
.card.small .vchip{display:none}
.rt.sep{aspect-ratio:1/.86;margin-top:0}
.rt.sep .rt-felt{inset:7% 4% 1%}
.rt.sep .rt-trump .card,.rt.sep .rt-trump .none{--w:40px;width:40px}
.rt.sep .rt-trump .none{font-size:.62rem}
.stk .card{isolation:isolate}
.stk{position:absolute;transform:translate(-50%,-50%);display:flex;z-index:3}
.stk .card{--w:clamp(58px,17vw,84px)}
.stk .card+.card{margin-left:calc(var(--w)*-.62)}
.stk.many .card+.card{margin-left:calc(var(--w)*-.74)}
.stk .card.win,.lastmove .card.win{box-shadow:0 0 0 4px var(--hi),0 6px 16px rgba(0,0,0,.35)}
.rt-center{font-weight:600}
.handbar{position:sticky;bottom:0;z-index:20;padding-bottom:calc(12px + env(safe-area-inset-bottom,0px));gap:8px}
.handbar .msg{text-align:center}
.handbar .hand{flex-wrap:nowrap;gap:7px}
.handbar .hand .card{--w:clamp(60px,20.5vw,110px)}
.info-compact{padding:10px 14px}
.info-compact .info{gap:4px 16px}
.lastmove{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:center}
.lastmove .card{--w:44px}
.team{display:inline-block;font-size:.65rem;font-weight:700;border-radius:5px;padding:0 5px;margin-left:4px;vertical-align:1px}
.games{display:flex;gap:10px;flex-wrap:wrap}
@media (prefers-reduced-motion:reduce){button.card{transition:none}button.card.ok:hover{transform:none}}
""")
# names
s=s.replace("esctable1/","septable1/").replace("'e.g. Friday Escoba'","'e.g. Friday Șeptică'")
s=re.sub(r"const APP_VERSION = '\d+'","const APP_VERSION = '1'",s)
s=re.sub(r"h\('a', \{ href: 'oracle\.html', text: 'Robot Oracle' \}\)","\\g<0>, h('a', { href: '@@', text: '@@' })",s)
s=s.replace("Escoba","Șeptică").replace("escoba","septica")
s=s.replace("{ href: '@@', text: '@@' }","{ href: 'escoba.html', text: 'Escoba' }")
open(R+'septica.html','w').write(s)
import subprocess
js=re.findall(r'<script>\n\(\(\) => \{\n.*?</script>',s,re.S)[-1][8:-9]; open(S+'chk.js','w').write(js)
print(subprocess.run(['node','--check',S+'chk.js'],capture_output=True,text=True).stderr or 'syntax ok')
for w in ('escoba','valueOf','pendingCard','captures\\(','lastMove\\b','mustTake','FIGNAME','emblem\\(','picked','capturedCounts','suitTag'):
    for m in re.finditer(w,s): print(w,s[max(0,m.start()-50):m.end()+40].replace('\n','|'))
