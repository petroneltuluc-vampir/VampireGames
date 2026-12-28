import re
R='/home/user/wizard-repo/'; P='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/pk/'
import subprocess
s=subprocess.check_output(['git','-C',R,'show','05fa656:septica.html'],text=True)
def cut(a,b,new,keep=True):
    global s
    assert s.count(a)==1,(a,s.count(a)); i=s.index(a); j=s.index(b,i+1); s=s[:i]+new+s[j if keep else j+len(b):]
def one(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
rd=lambda f:open(P+f).read()
cut("const APP_VERSION = '3';","/* ================= local storage","""const APP_VERSION = '1';
const MAX_SEATS = 6, MIN_SEATS = 2;
const ID_PREFIX = 'poker-table-v1-';
const CODE_CHARS = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
const SUITS = ['S', 'H', 'C', 'D'];
const SUITNAME = { S: 'spades', H: 'hearts', C: 'clubs', D: 'diamonds' };
const RANKNAME = { 2: '2', 3: '3', 4: '4', 5: '5', 6: '6', 7: '7', 8: '8', 9: '9', 10: '10', 11: 'J', 12: 'Q', 13: 'K', 14: 'A' };
const suitOf = c => c[0];
const rankOf = c => +c.slice(1);

function rnd(n) { const b = new Uint32Array(1); crypto.getRandomValues(b); return b[0] % n; }
const normName = n => String(n || '').replace(/\\s+/g, ' ').trim().toLowerCase();
const cleanTable = n => String(n || '').replace(/[^\\p{L}\\p{N} '\\-]/gu, '').replace(/\\s+/g, ' ').trim().slice(0, 30);
function newToken() { let s = ''; for (let i = 0; i < 24; i++) s += CODE_CHARS[rnd(CODE_CHARS.length)]; return s; }

"""+rd('rules.js')+"""
const isAuto = s => s && (s.bot || (s.autoplay && !s.online));
let botTimer = null;
function scheduleBots() {
  clearTimeout(botTimer);
  if (role !== 'host' || !G || !['play', 'choose'].includes(G.phase)) return;
  const g = G;
  if (g.run) { botTimer = setTimeout(() => { if (G === g && g.run) { goOn(g); broadcast(); } }, 1900); return; } // everyone is all in: the next cards
  const s = g.seats[g.turn];
  if (!isAuto(s)) return;
  botTimer = setTimeout(() => {
    const i = g.turn;
    if (G !== g || !isAuto(s) || g.seats[i] !== s) return;
    applyAction(s.token, botMove(g, i));
  }, 1300);
}

""")
s=s.replace("'septica-table-v1:'","'poker-table-v1:'").replace("'septable1/'","'poktable1/'")
one("SB.record('septica'","SB.record('poker'")
s=s.replace("'septica-' +","'poker-' +")
cut("function viewFor(token) {","// Every table you host is saved","""function viewFor(token) {
  const g = G, me = g.seats.findIndex(s => s.token === token);
  const v = {
    code: g.code, phase: g.phase, me, game: g.game, bets: g.bets, length: g.length,
    seats: g.seats.map(s => ({ name: s.name, online: s.online, host: s.token === myToken, bot: !!s.bot, autoplay: !!(s.autoplay && !s.online) })),
  };
  if (g.phase !== 'lobby') {
    for (const k of ['round', 'dealer', 'turn', 'step', 'si', 'cur', 'lim', 'bb', 'chips', 'put', 'folded', 'dealt', 'said', 'board', 'run', 'result', 'last']) v[k] = g[k];
    const k = g.cur ? kindOf(g) : null, show = g.result ? !g.result.fold : g.run; // everyone's cards are open at the end, and when nobody can bet any more
    v.pot = g.total.reduce((a, b) => a + b, 0);
    v.history = g.history.slice(-12);
    // other players' cards: only the open ones, X for a hidden card
    v.cards = g.hands.map((x, i) => !inHand(g, i) ? [] : show ? x : x.map(c => g.up[i].includes(c) ? c : 'X').sort((a, b) => (b === 'X') - (a === 'X')));
    v.myHand = me >= 0 ? g.hands[me] : []; v.myUp = me >= 0 ? g.up[me] : [];
    if (k && me >= 0 && inHand(g, me)) { const b = best(k, g.hands[me], g.board); v.have = describe(k, b.hi[0]) + (b.lo ? `, and for the low half ${describe(k, b.lo[0], true)}` : ''); }
    if (k) v.swapsLeft = k.plan.slice(g.si).filter(x => x[0] === 'draw').length;
    if (g.phase === 'play' && g.step === 'bet' && g.turn === me && me >= 0) v.opt = options(g);
    if (g.phase === 'over') v.places = g.seats.map((_, i) => placeOf(g, i));
  }
  return JSON.parse(JSON.stringify(v));
}
""")
cut("function finalPlaces() {","function recordResult()","""function finalPlaces() { return G.seats.map((s, i) => s.bot ? null : { name: s.name, place: placeOf(G, i), team: null }).filter(Boolean); }
""")
one("G = { code, hostToken: myToken, phase: 'lobby', seats:","G = { code, hostToken: myToken, phase: 'lobby', ...SETUP, ...(lsGet('setup') || {}), seats:")
one("/* ================= host ================= */","/* ================= host ================= */\nconst SETUP = { game: 'holdem', bets: 'usual', length: 20 };")
cut("      if ([1, 3, 5, 7].includes(a.target))","    case 'end':","""      if (KINDS[a.game] || MIXES[a.game]) g.game = a.game;
      if (BETS[a.bets]) g.bets = a.bets;
      if ([0, 10, 20].includes(a.length)) g.length = a.length;
      lsSet('setup', { game: g.game, bets: g.bets, length: g.length });
      changed = true; break;
    case 'start':
      if (!isHost || g.phase !== 'lobby' || n < MIN_SEATS || n > MAX_SEATS || g.seats.some(x => !x.online)) break;
      Object.assign(g, { round: 1, dealer: rnd(n), history: [], out: Array(n).fill(0), chips: Array(n).fill(START_CHIPS) });
      startHand(g); changed = true;
      break;
    case 'choose': // Dealer's Choice
      if (g.phase !== 'choose' || g.turn !== me || !Object.hasOwn(KINDS, a.v)) break;
      dealHand(g, a.v); changed = true;
      break;
    case 'fold': case 'call': case 'bet':
      if (g.phase === 'play' && g.step === 'bet' && g.turn === me && me >= 0) changed = betAct(g, a);
      break;
    case 'draw':
      if (g.phase === 'play' && (g.step === 'draw' || g.step === 'toss') && g.turn === me && me >= 0) changed = drawAct(g, a.cards);
      break;
    case 'next':
      if (g.phase !== 'roundEnd' || me < 0) break;
      g.round++; g.dealer = nextSeat(g, g.dealer, i => g.chips[i] > 0); startHand(g); changed = true;
      break;
""")
one("phase: 'lobby', seats: g.seats, target: g.target, chat: g.chat }","phase: 'lobby', seats: g.seats, game: g.game, bets: g.bets, length: g.length, chat: g.chat }")
one("  if (changed) broadcast();\n","  if (changed) broadcast(); else if (!isHost) { const c = conns.get(token); if (c && c.open) c.send({ t: 'view', v: viewFor(token) }); } else pending = false;\n")
# sounds, views
cut("function soundTake() {","function nameOf(i)","""function soundTake() {
  const a = audio(); if (!a) return;
  const t = a.currentTime;
  [523, 659, 784, 1047].forEach((f, i) => tone(a, f, t + i * 0.09, 0.4, 'triangle', 0.13));
}
function soundChips() { // a few chips clicking together
  const a = audio(); if (!a) return;
  const t = a.currentTime;
  for (let i = 0; i < 4; i++) { const at = t + i * 0.045 + Math.random() * 0.02, f = 2600 + Math.random() * 1500; tone(a, f, at, 0.06, 'triangle', 0.09); tone(a, f * 1.51, at, 0.035, 'sine', 0.05); }
}
function receiveView(v) {
  pending = false;
  const prev = V, on = prev && prev.phase !== 'lobby' && v.phase !== 'lobby';
  if (on) {
    if (v.round !== prev.round || v.si !== prev.si) soundCard(0); // new cards
    if (v.phase === 'play' && prev.phase === 'play' && v.pot > prev.pot) soundChips();
    if (v.result && !prev.result && winnersOf(v.result).has(v.me)) setTimeout(soundTake, 350);
  }
  if (role === 'client' && v.me >= 0) { const last = lsGet('lastjoined'); if (!last || last.name !== v.code || Date.now() - (last.at || 0) > 60000) lsSet('lastjoined', { name: v.code, at: Date.now() }); }
  const wasMyTurn = V && isMyTurn(V);
  V = v;
  if (v.phase !== 'lobby' && (!prev || prev.phase === 'lobby')) setTimeout(() => { const l = document.querySelector('.gline'); if (l) scrollTo(0, l.getBoundingClientRect().top + scrollY - 8); }, 0); // straight to the table
  if (!wasMyTurn && isMyTurn(V)) { soundTurn(); try { navigator.vibrate && navigator.vibrate(60); } catch {} }
  render();
}
function isMyTurn(v) { return v && v.me >= 0 && (v.phase === 'play' || v.phase === 'choose') && v.turn === v.me; }

""")
cut("function cardEl(c, opts = {}) {","function render() {","")
one("  chat.show();\n","  chat.show(); document.body.classList.toggle('ingame', !!(role && V && V.phase !== 'lobby'));\n")
one("  if (drag) { renderPending = true; return; } // don't redraw while a finger or the mouse is on a card\n","")
one("let lastHostMsg" if "let lastHostMsg" in s else "lastTrickSeen, holdUntil = 0, ","")
cut("  const rulesBox = h('div'","  const row = h('div', { class: 'row' });","  p.append(settingsBox(isHost));\n\n")
one("i < 4; i++) list","i < 4; i++) list")
one("(n === 4 ? '4 players: two teams of 2' : `${n} players`)","`${n} players · ${gameName(V.game)}`")
cut("function sideName(s)","/* ================= the deck",rd('views.js')+"\n")
one("const SPOTS = { 7:","const SPOTS = { 2: [[50, 28], [50, 117]], 3: [[50, 28], [50, 72.5], [50, 117]], 4: [[30, 28], [70, 28], [30, 117], [70, 117]], 5: [[30, 28], [70, 28], [50, 72.5], [30, 117], [70, 117]], 6: [[30, 28], [70, 28], [30, 72.5], [70, 72.5], [30, 117], [70, 117]],\n  7:")
one("`Game ${g.round}`","`${gameName(g.game)}, hand ${g.round}`")
one("'Match finished'","'Game finished'")
one("h('a', { href: 'schafkopf.html', text: 'Schafkopf' })","h('a', { href: 'septica.html', text: 'Șeptică' }), h('a', { href: 'schafkopf.html', text: 'Schafkopf' })")
one("Șeptică needs at least","Poker needs at least")
# css: drop what only Șeptică used, add ours
i=s.index("</style>"); s=s[:i]+rd('pk.css')+s[i:]
KEEP="§§"; s=s.replace("{ href: 'septica.html', text: 'Șeptică' }",KEEP).replace('Șeptică','Poker').replace('septica','poker').replace(KEEP,"{ href: 'septica.html', text: 'Șeptică' }")
one("e.g. Friday Poker","e.g. Friday Poker")
open(R+'poker.html','w').write(s)
print(len(s)); print([m for m in re.findall(r".*(?:teams|captured|trick|sideOf|target|holdUntil|orderedHand|Poker table).*",s) if len(m)<300][:30])
