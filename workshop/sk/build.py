R='/home/user/wizard-repo/'; S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/sk/'
import subprocess,re
s=open(R+'septica.html').read(); rd=lambda f:open(S+f).read()
def one(a,b):
    global s
    assert s.count(a)==1,(a[:90],s.count(a)); s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(a[:80],s.count(a)); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
def line(a,new):
    global s
    assert s.count(a)==1,(a[:80],s.count(a)); i=s.rindex('\n',0,s.index(a))+1; j=s.index('\n',i)+1; s=s[:i]+new+s[j:]
cut("const SUITS = [","/* ================= local storage",rd('rules.js'))
cut("function sideName(s) {","/* ================= the deck",rd('views.js'))
cut("/* ================= the deck","const cardCache",rd('art.js'))
one("const MAX_SEATS = 4, MIN_SEATS = 2;","const MAX_SEATS = 4, MIN_SEATS = 4;")
# host
one("target: G.target || 3,","target: G.target || 8, geier: !!G.geier, ramsch: !!G.ramsch,")
cut("    for (const k of ['round', 'dealer', 'turn', 'leader', 'decide'","    v.myHand =","""    const end = G.phase === 'roundEnd' || G.phase === 'over';
    for (const k of ['round', 'dealer', 'turn', 'leader', 'bids', 'high', 'ctr', 'searched', 'trick', 'lastTrick', 'tricks', 'scores', 'history', 'redealt']) v[k] = G[k];
    v.partner = G.ctr && G.ctr.type === 'ruf' && (G.shown || end) ? G.partner : null; // a secret until the called ace is played
""")
one("if ([1, 3, 5, 7].includes(a.target)) g.target = a.target;","if ([4, 8, 16, 24].includes(a.target)) g.target = a.target;\n      if (typeof a.geier === 'boolean') g.geier = a.geier;\n      if (typeof a.ramsch === 'boolean') g.ramsch = a.ramsch;")
one("g.teams = n === 4; g.target = g.target || 3;","g.target = g.target || 8;")
cut("    case 'play': {","    case 'next':","""    case 'bid': {
      const b = { type: a.type, suit: a.suit || null };
      if (g.phase !== 'bid' || g.turn !== me || !bidOk(g, me, b)) break;
      makeBid(g, me, b); changed = true;
      break;
    }
    case 'pass':
      if (g.phase !== 'bid' || g.turn !== me) break;
      makeBid(g, me, null); changed = true;
      break;
    case 'play':
      if (g.phase !== 'play' || g.turn !== me || !g.hands[me].includes(a.c) || !legal(g.hands[me], g.trick, g.ctr, g.searched).includes(a.c)) break;
      playCardAt(g, me, a.c); changed = true;
      break;
""")
one("target: g.target, chat","target: g.target, geier: g.geier, ramsch: g.ramsch, chat")
# client
one("v.phase !== 'lobby') {\n    const cards","v.phase !== 'lobby' && v.trick && prev.trick) {\n    const cards")
one("(v.teams ? v.lastTrick.by % 2 === v.me % 2 : v.lastTrick.by === v.me)","v.lastTrick.by === v.me")
one("v.phase === 'play' && v.turn === v.me; }","(v.phase === 'play' || v.phase === 'bid') && v.turn === v.me; }")
one("  const key = V.code + ':' + V.round;\n","  const key = V.code + ':' + V.round + ':' + (V.ctr ? V.ctr.type + V.ctr.suit : (V.passes || 0));\n")
s=s.replace("sortHand(V.myHand, V.trump)","sortHand(V.myHand, shownGame())")
one("    v.myHand =","    v.passes = G.passes || 0;\n    v.myHand =")
cut("  const back = c === 'X', words","  if (!back)","""  const back = c === 'X', words = { 11: 'Unter', 12: 'Ober', 13: 'king', 14: 'ace' };
  const label = back ? 'Card back' : `${SUITNAME[suitOf(c)]} ${words[rankOf(c)] || rankOf(c)}` + (ptsOf(c) ? `, ${ptsOf(c)} points` : '');
  const el = h(opts.onclick ? 'button' : 'div', { class: 'card' + (opts.small ? ' small' : '') + (back ? ' back' : ' sp') + (opts.state ? ' ' + opts.state : ''), 'aria-label': label, title: label, onclick: opts.onclick });
""")
# lobby
cut("  const rulesBox = h('div'","  p.append(rulesBox);","""  const rulesBox = h('div', { class: 'wrap', style: 'gap:8px' }, h('div', { class: 'label', text: 'Length of the match' }));
  const opt = (key, label, on, off) => isHost ? h('div', { class: 'row' }, h('button', { class: V[key] ? 'primary' : '', 'aria-pressed': String(V[key]), onclick: () => act({ t: 'settings', [key]: !V[key] }), text: `${label}: ${V[key] ? 'on' : 'off'}` }), h('span', { class: 'sub', text: V[key] ? on : off })) : V[key] ? h('p', { class: 'sub', text: `${label}: on. ${on}` }) : null;
  if (isHost) rulesBox.append(h('div', { class: 'row' }, ...[4, 8, 16, 24].map(x => h('button', { class: V.target === x ? 'primary' : '', 'aria-pressed': String(V.target === x), onclick: () => act({ t: 'settings', target: x }), text: x })), h('span', { class: 'sub', text: `${V.target} games` })));
  else rulesBox.append(h('p', { class: 'sub', text: `The match: ${V.target} games.` }));
  for (const o of [opt('ramsch', 'Ramsch', 'If everyone passes, you play a Ramsch.', 'If everyone passes, new cards are dealt.'), opt('geier', 'Geier', 'Like a Wenz, but with the Ober as trumps.', 'Only Wenz and Solo as games alone.')]) if (o) rulesBox.append(o);
  rulesBox.append(h('div', { class: 'row', style: 'gap:6px' }, ...['E12', 'G12', 'H11', 'S13', 'H14'].map(c => cardEl(c, { small: true }))));
""")
one("""if (n < MAX_SEATS) p.append(h('div', { class: 'row' },
      h('button', { onclick: () => act({ t: 'addbot' }), text: 'Add a computer player' }),""","""if (n < MAX_SEATS) p.append(h('div', { class: 'row' },
      h('button', { onclick: () => act({ t: 'addbot' }), text: 'Add a computer player' }),
      n < 3 ? h('button', { onclick: () => { for (let k = n; k < 4; k++) act({ t: 'addbot' }); }, text: 'Fill the table' }) : null,""")
one("`Șeptică needs at least ${MIN_SEATS} players. Waiting for ${MIN_SEATS - n} more.`","`Schafkopf needs 4 players: ${MIN_SEATS - n} more, or add computer players.`")
one("(n === 4 ? '4 players: two teams of 2' : `${n} players`)","'4 players'")
# names and look
one("h('a', { href: 'schafkopf.html', text: 'Schafkopf' })","h('a', { href: 'SEPTICA.html', text: 'SEPTICA' })")
s=re.sub(r"APP_VERSION = '\d+'","APP_VERSION = '1'",s,count=1)
s=s.replace('Șeptică','Schafkopf').replace('septica','schafkopf').replace('SEPTICA.html','septica.html').replace("'SEPTICA'","'Șeptică'")
one(".stk{position:absolute;",""".card .tchip{position:absolute;left:calc(var(--w)*.045);bottom:calc(var(--w)*.07);width:calc(var(--w)*.2);height:calc(var(--w)*.2);border-radius:50%;background:var(--gold);color:var(--gold-ink,#fff);font:800 calc(var(--w)*.14)/calc(var(--w)*.2) var(--body);text-align:center}
.handbar .hand.fan{gap:0;justify-content:center}
.handbar .hand.fan .card{flex:none;--w:clamp(58px,18.5vw,104px)}
.handbar .hand.fan .card+.card{margin-left:min(7px,calc((100% - var(--w))/var(--k) - var(--w) - .5px))}
.pip svg{width:1.35em;height:1.35em;display:block}.pip{display:inline-block;line-height:0;vertical-align:-.3em}
.gm{display:inline-flex;align-items:center;gap:5px}
.bidarea{display:flex;flex-direction:column;gap:7px}
.bidrow{display:flex;gap:7px;align-items:center;justify-content:center}
.bidrow .label{min-width:88px}
.bidbtn{min-width:48px;min-height:42px;padding:6px 11px;font-weight:700}.bidbtn .pip svg{width:26px;height:26px}
.bidbtn:disabled{opacity:.3}
.bidrow .go{min-width:120px;min-height:42px}
.bidsay{background:var(--felt);color:var(--ink);border-radius:12px;padding:5px 12px;font-weight:700;white-space:nowrap}
.bidsay.yes{background:var(--gold);color:var(--gold-ink,#fff)}
.rt-seat .team{background:var(--gold);color:var(--gold-ink,#fff);margin:2px 0 0}
.stk{position:absolute;""")
line(".rt.sep{aspect-ratio:",".rt.sep{aspect-ratio:1/.82;margin-top:0}\n")
one(".stk .card{--w:clamp(58px,17vw,84px)}",".stk .card{--w:clamp(54px,16vw,84px)}")
i=s.index('/* ---------- rearranging'); 
open(R+'schafkopf.html','w').write(s)
js=re.findall(r'<script>(.*?)</script>',s,re.S)[-1]; open('/tmp/sk.js','w').write(js); print(subprocess.run(['node','--check','/tmp/sk.js'],capture_output=True,text=True).stderr[:500] or 'syntax ok')
for m in re.finditer(r"decide|teams|captured|deckCount|isPoint|V\.points|handCounts|cuts\(|sideOfV|Șept|V\.trump",js): print(js.count('\n',0,m.start()),js[max(0,m.start()-60):m.end()+50].replace('\n',' '))
