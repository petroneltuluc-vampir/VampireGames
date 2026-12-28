const SUITS = ['E', 'G', 'H', 'S'];
const SUITNAME = { E: 'Eichel', G: 'Gras', H: 'Herz', S: 'Schellen' };
const RANKNAME = { 7: '7', 8: '8', 9: '9', 10: '10', 11: 'U', 12: 'O', 13: 'K', 14: 'A' };
const suitOf = c => c[0];
const rankOf = c => +c.slice(1);
const PTS = { 14: 11, 10: 10, 13: 4, 12: 3, 11: 2 };
const ptsOf = c => PTS[rankOf(c)] || 0;
const pointsIn = cards => cards.reduce((a, c) => a + ptsOf(c), 0);

function rnd(n) { const b = new Uint32Array(1); crypto.getRandomValues(b); return b[0] % n; }
const normName = n => String(n || '').replace(/\s+/g, ' ').trim().toLowerCase();
const cleanTable = n => String(n || '').replace(/[^\p{L}\p{N} '\-]/gu, '').replace(/\s+/g, ' ').trim().slice(0, 30);
function newCode() { let s = ''; for (let i = 0; i < 5; i++) s += CODE_CHARS[rnd(CODE_CHARS.length)]; return s; }
function newToken() { let s = ''; for (let i = 0; i < 24; i++) s += CODE_CHARS[rnd(CODE_CHARS.length)]; return s; }
const DECK = SUITS.flatMap(s => [7, 8, 9, 10, 11, 12, 13, 14].map(r => s + r));
function shuffle(a) { for (let i = a.length - 1; i > 0; i--) { const j = rnd(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; }
const sideOf = (g, i) => i, sideCount = () => 4;

/* A game is { type, suit, by }. type: ruf (suit = the called ace), wenz, geier, solo (suit = trump), ramsch. */
const LEVEL = { ruf: 1, geier: 2, wenz: 3, solo: 4 };
const orderCache = {};
// For every card: its class ('T' for trump, otherwise the suit) and how strong it is in that class.
function orderOf(ctr) {
  const t = ctr ? ctr.type : 'ruf', key = t === 'solo' ? 'solo' + ctr.suit : t === 'wenz' || t === 'geier' ? t : 'solo' + 'H';
  if (orderCache[key]) return orderCache[key];
  const trumps = [], o = { cls: {}, pow: {}, trumps };
  const four = r => SUITS.map(s => s + r);
  if (t === 'wenz') trumps.push(...four(11));
  else if (t === 'geier') trumps.push(...four(12));
  else trumps.push(...four(12), ...four(11), ...[14, 10, 13, 9, 8, 7].map(r => key[4] + r));
  trumps.forEach((c, i) => { o.cls[c] = 'T'; o.pow[c] = 100 - i; });
  for (const c of DECK) if (!o.cls[c]) { o.cls[c] = suitOf(c); o.pow[c] = [7, 8, 9, 11, 12, 13, 10, 14].indexOf(rankOf(c)) + 1; }
  return (orderCache[key] = o);
}
function sortHand(hand, ctr) {
  const o = orderOf(ctr), k = c => o.cls[c] === 'T' ? 0 : 1 + SUITS.indexOf(o.cls[c]);
  return [...hand].sort((a, b) => k(a) - k(b) || o.pow[b] - o.pow[a]);
}
function winIndex(trick, ctr) {
  const o = orderOf(ctr); let w = 0;
  for (let i = 1; i < trick.length; i++) { const a = trick[i].c, b = trick[w].c; if (o.cls[a] === o.cls[b] ? o.pow[a] > o.pow[b] : o.cls[a] === 'T') w = i; }
  return w;
}
// You can call an ace you don't have, in a suit (not Herz) of which you hold at least one card.
const callable = (hand, s) => s !== 'H' && SUITS.includes(s) && !hand.includes(s + 14) && hand.some(c => suitOf(c) === s && rankOf(c) !== 11 && rankOf(c) !== 12);
// Which cards may be played. searched: the called suit has been led already.
function legal(hand, trick, ctr, searched) {
  const o = orderOf(ctr), ace = ctr.type === 'ruf' && !searched ? ctr.suit + 14 : null, has = ace && hand.includes(ace);
  if (!trick.length) { // whoever holds the called ace may lead that suit low only with four or more of it
    if (has && hand.filter(c => o.cls[c] === ctr.suit).length < 4) return hand.filter(c => c === ace || o.cls[c] !== ctr.suit);
    return hand.slice();
  }
  const lead = o.cls[trick[0].c], follow = hand.filter(c => o.cls[c] === lead);
  if (follow.length) return has && lead === ctr.suit ? [ace] : follow;
  return has && hand.length > 1 ? hand.filter(c => c !== ace) : hand.slice(); // the called ace must not be thrown away
}
function startHand(g) {
  const d = shuffle(DECK.slice());
  g.hands = [0, 1, 2, 3].map(i => d.slice(i * 8, i * 8 + 8));
  g.start = g.hands.map(x => x.slice());
  g.bids = [null, null, null, null]; g.high = null; g.ctr = null; g.partner = null; g.searched = false; g.shown = false;
  g.trick = []; g.lastTrick = null; g.played = []; g.pts = [0, 0, 0, 0]; g.tricks = [0, 0, 0, 0];
  g.turn = g.leader = (g.dealer + 1) % 4; g.phase = 'bid'; g.redealt = false;
}
function bidOk(g, i, a) {
  if (!a || !LEVEL[a.type] || (g.high && LEVEL[a.type] <= LEVEL[g.high.type])) return false;
  if (a.type === 'ruf') return callable(g.hands[i], a.suit);
  if (a.type === 'geier') return !!g.geier;
  return a.type === 'wenz' || SUITS.includes(a.suit);
}
function makeBid(g, i, a) { // a: a game, or null for pass
  if (a) { g.high = { type: a.type, suit: a.type === 'ruf' || a.type === 'solo' ? a.suit : null, by: i }; g.bids[i] = a.type; } else g.bids[i] = 'pass';
  const open = g.high && g.high.type === 'solo' ? undefined : [1, 2, 3].map(k => (i + k) % 4).find(j => g.bids[j] !== 'pass' && !(g.high && g.high.by === j));
  if (open !== undefined) { g.turn = open; return; }
  if (!g.high) {
    if (g.ramsch) { g.ctr = { type: 'ramsch', suit: null, by: -1 }; }
    else { g.dealer = (g.dealer + 1) % 4; g.passes = (g.passes || 0) + 1; startHand(g); g.redealt = true; return; }
  } else g.ctr = g.high;
  if (g.ctr.type === 'ruf') g.partner = g.hands.findIndex(x => x.includes(g.ctr.suit + 14));
  g.phase = 'play'; g.turn = g.leader;
}
function playCardAt(g, i, c) {
  const o = orderOf(g.ctr);
  g.hands[i] = g.hands[i].filter(x => x !== c);
  g.trick.push({ p: i, c });
  if (g.ctr.type === 'ruf' && c === g.ctr.suit + 14) g.shown = true; // now everyone knows the partner
  if (g.trick.length < 4) { g.turn = (i + 1) % 4; return; }
  const wi = winIndex(g.trick, g.ctr), w = g.trick[wi].p, pts = pointsIn(g.trick.map(x => x.c));
  if (g.ctr.type === 'ruf' && o.cls[g.trick[0].c] === g.ctr.suit) g.searched = true;
  g.pts[w] += pts; g.tricks[w]++; g.played.push(g.trick);
  g.lastTrick = { id: newToken().slice(0, 8), by: w, win: wi, cards: g.trick, pts };
  g.trick = []; g.turn = g.leader = w;
  if (!g.hands[0].length) scoreHand(g);
}
const onTeam = (ctr, partner, i) => i === ctr.by || (ctr.type === 'ruf' && i === partner);
// The highest trumps, counted without a gap, that one side was dealt.
function runners(g) {
  const list = orderOf(g.ctr).trumps, side = c => onTeam(g.ctr, g.partner, g.start.findIndex(x => x.includes(c)));
  let n = 1; while (n < list.length && side(list[n]) === side(list[0])) n++;
  return n >= (g.ctr.type === 'wenz' || g.ctr.type === 'geier' ? 2 : 3) ? n : 0;
}
function scoreHand(g) {
  const r = { round: g.round, type: g.ctr.type, suit: g.ctr.suit, by: g.ctr.by, partner: g.partner, all: g.pts.slice(), delta: [0, 0, 0, 0] };
  if (g.ctr.type === 'ramsch') {
    const march = g.tricks.indexOf(8);
    if (march >= 0) { r.march = true; r.by = march; r.value = 50; r.delta = r.delta.map((_, i) => i === march ? 150 : -50); }
    else { // the most points loses; on a tie the one with more tricks, then the one who took the later trick
      const last = i => g.played.reduce((a, t, k) => t[winIndex(t, g.ctr)].p === i ? k : a, -1);
      const lose = [0, 1, 2, 3].reduce((a, i) => (g.pts[i] - g.pts[a] || g.tricks[i] - g.tricks[a] || last(i) - last(a)) > 0 ? i : a);
      r.virgins = g.tricks.filter(x => !x).length; r.by = lose; r.value = 20 * 2 ** r.virgins;
      r.delta = r.delta.map((_, i) => i === lose ? -3 * r.value : r.value);
    }
  } else {
    const team = [0, 1, 2, 3].map(i => onTeam(g.ctr, g.partner, i)), sum = (a, t) => a.reduce((x, v, i) => x + (team[i] === t ? v : 0), 0);
    r.pts = sum(g.pts, true); r.win = r.pts >= 61;
    r.schneider = r.win ? r.pts >= 91 : r.pts <= 30;
    r.schwarz = sum(g.tricks, !r.win) === 0;
    r.run = runners(g);
    r.value = (g.ctr.type === 'ruf' ? 20 : 50) + (r.schneider ? 10 : 0) + (r.schwarz ? 10 : 0) + r.run * 10;
    r.delta = team.map(t => (t === r.win ? 1 : -1) * r.value * (t && g.ctr.type !== 'ruf' ? 3 : 1));
  }
  g.scores = g.scores.map((v, i) => v + r.delta[i]);
  g.history.push(r);
  g.phase = g.round >= g.target ? 'over' : 'roundEnd';
}

/* ---------- computer players (run on the host's device) ----------
   A computer player looks only at its own cards and at what has been played. It deals the cards it
   cannot see at random many times, plays each of those games to the end, and picks what does best. */
const BOT_NAMES = ['Vroni', 'Xaver', 'Resi', 'Sepp', 'Zenzi', 'Alois', 'Burgi', 'Korbinian'];
const rand = n => Math.floor(Math.random() * n);
function quickPick(st, i) {
  const { ctr, trick } = st, L = legal(st.hands[i], trick, ctr, st.searched);
  if (L.length === 1) return L[0];
  const o = orderOf(ctr), cost = c => (o.cls[c] === 'T' ? 50 : 0) + o.pow[c] / 9, low = l => l.reduce((a, c) => (ptsOf(c) - ptsOf(a) || cost(c) - cost(a)) < 0 ? c : a), top = l => l.reduce((a, c) => o.pow[c] > o.pow[a] ? c : a);
  const beats = trick.length ? L.filter(c => winIndex([trick[winIndex(trick, ctr)], { c }], ctr) === 1) : [];
  if (ctr.type === 'ramsch') {
    if (!trick.length) return L.reduce((a, c) => (o.cls[c] === 'T' ? 6 : 0) + o.pow[c] % 50 < (o.cls[a] === 'T' ? 6 : 0) + o.pow[a] % 50 ? c : a);
    const duck = L.filter(c => !beats.includes(c));
    return duck.length ? duck.reduce((a, c) => ptsOf(c) > ptsOf(a) ? c : a) : trick.length === 3 ? top(L) : low(L);
  }
  const me = onTeam(ctr, st.partner, i);
  if (!trick.length) {
    const T = L.filter(c => o.cls[c] === 'T'), A = L.filter(c => o.cls[c] !== 'T' && rankOf(c) === 14);
    if (me && T.length && Math.random() < .75) return top(T);
    if (A.length && Math.random() < .8) return A[rand(A.length)];
    const rest = L.filter(c => o.cls[c] !== 'T');
    return low(rest.length ? rest : L);
  }
  const holder = trick[winIndex(trick, ctr)], ours = onTeam(ctr, st.partner, holder.p) === me, last = trick.length === 3;
  if (ours && (last || (o.cls[holder.c] === 'T' && o.pow[holder.c] > 94) || Math.random() < .4)) { const f = L.filter(c => o.cls[c] !== 'T' || rankOf(c) === 14 || rankOf(c) === 10); if (f.length) return f.reduce((a, c) => ptsOf(c) > ptsOf(a) ? c : a); }
  if (!ours && beats.length) {
    if (last) return beats.reduce((a, c) => ptsOf(c) - o.pow[c] / 60 > ptsOf(a) - o.pow[a] / 60 ? c : a);
    if (trick.reduce((a, x) => a + ptsOf(x.c), 0) >= 4 || Math.random() < .5) return Math.random() < .6 ? top(beats) : low(beats);
  }
  return low(L);
}
function finish(st) { // plays to the end; returns the points of every seat
  while (st.trick.length || st.hands[st.turn].length) {
    if (st.trick.length === 4) {
      const w = st.trick[winIndex(st.trick, st.ctr)].p;
      st.pts[w] += pointsIn(st.trick.map(x => x.c)); st.tricks[w]++;
      if (st.ctr.type === 'ruf' && orderOf(st.ctr).cls[st.trick[0].c] === st.ctr.suit) st.searched = true;
      st.trick = []; st.turn = w; continue;
    }
    const c = quickPick(st, st.turn);
    st.hands[st.turn] = st.hands[st.turn].filter(x => x !== c); st.trick.push({ p: st.turn, c }); st.turn = (st.turn + 1) % 4;
  }
  return st;
}
// Deals the unseen cards to the other seats, respecting what their play has shown.
function guess(me, hand, unseen, need, banned) {
  for (let t = 0; t < 30; t++) {
    const h = [[], [], [], []]; h[me] = hand.slice();
    const list = unseen.map(c => ({ c, ok: [0, 1, 2, 3].filter(i => i !== me && need[i] && (t === 29 || !banned(i, c))), r: Math.random() })).sort((a, b) => a.ok.length - b.ok.length || a.r - b.r);
    if (list.every(({ c, ok }) => {
      const free = ok.filter(i => h[i].length < need[i]); if (!free.length) return false;
      let k = rand(free.reduce((a, i) => a + need[i] - h[i].length, 0));
      for (const i of free) { k -= need[i] - h[i].length; if (k < 0) { h[i].push(c); return true; } }
      return false;
    })) return h;
  }
  const u = shuffle(unseen.slice()), h = [[], [], [], []]; h[me] = hand.slice();
  for (let i = 0; i < 4; i++) if (i !== me) h[i] = u.splice(0, need[i]);
  return h;
}
function worth(st, me) { // how good the end of a game is for this seat
  if (st.ctr.type === 'ramsch') return -st.pts[me] / 60 - (st.pts[me] >= Math.max(...st.pts) ? 1 : 0);
  const mine = onTeam(st.ctr, st.partner, me), team = st.pts.reduce((a, v, i) => a + (onTeam(st.ctr, st.partner, i) ? v : 0), 0);
  const v = (team >= 61 ? 1 : 0) + (team >= 91 ? .15 : 0) - (team <= 30 ? .15 : 0) + team / 400;
  return mine ? v : -v;
}
function botCard(g, me, N = 150) {
  const L = legal(g.hands[me], g.trick, g.ctr, g.searched);
  if (L.length === 1) return L[0];
  const o = orderOf(g.ctr), ace = g.ctr.type === 'ruf' ? g.ctr.suit + 14 : null, gone = new Set(g.hands[me]), voids = [0, 1, 2, 3].map(() => new Set()), noAce = new Set([g.ctr.by]);
  let searched = false;
  for (const t of [...g.played, g.trick]) for (const x of t) {
    gone.add(x.c); const lead = o.cls[t[0].c];
    if (o.cls[x.c] !== lead) voids[x.p].add(lead); else if (ace && !searched && lead === g.ctr.suit && x.c !== ace && x !== t[0]) noAce.add(x.p);
    if (x === t[3] && lead === g.ctr.suit) searched = true;
  }
  const unseen = DECK.filter(c => !gone.has(c)), need = [0, 1, 2, 3].map(i => i === me ? 0 : g.hands[i].length);
  const banned = (i, c) => voids[i].has(o.cls[c]) || (c === ace && noAce.has(i));
  const sum = L.map(() => 0);
  for (let k = 0; k < N; k++) {
    const h = guess(me, g.hands[me], unseen, need, banned);
    const partner = !ace ? null : g.shown ? g.partner : h.findIndex(x => x.includes(ace));
    L.forEach((c, j) => {
      const hands = h.slice(); hands[me] = hands[me].filter(x => x !== c);
      sum[j] += worth(finish({ hands, trick: [...g.trick, { p: me, c }], turn: (me + 1) % 4, ctr: g.ctr, partner, searched: g.searched, pts: g.pts.slice(), tricks: g.tricks.slice() }), me);
    });
  }
  return L[sum.indexOf(Math.max(...sum))];
}
function botBid(g, me, N = 120) {
  const hand = g.hands[me], count = t => { const o = orderOf(t); return hand.filter(c => o.cls[c] === 'T').length; };
  const list = [...SUITS.map(suit => ({ type: 'ruf', suit })).filter(b => count(b) >= 4), ...SUITS.map(suit => ({ type: 'solo', suit })).filter(b => count(b) >= 6), ...['wenz', 'geier'].map(type => ({ type, suit: null })).filter(b => count(b) >= 2)].filter(b => bidOk(g, me, b));
  let best = null; const unseen = DECK.filter(c => !hand.includes(c)), need = [8, 8, 8, 8]; need[me] = 0;
  for (const b of list) {
    const ctr = { ...b, by: me }; let win = 0;
    for (let k = 0; k < N; k++) {
      const h = guess(me, hand, unseen, need, () => false), partner = b.type === 'ruf' ? h.findIndex(x => x.includes(b.suit + 14)) : null;
      const e = finish({ hands: h, trick: [], turn: g.leader, ctr, partner, searched: false, pts: [0, 0, 0, 0], tricks: [0, 0, 0, 0] });
      if (e.pts.reduce((a, v, i) => a + (onTeam(ctr, partner, i) ? v : 0), 0) >= 61) win++;
    }
    const p = win / N, need1 = b.type === 'ruf' ? BIDAT.ruf : BIDAT.solo, ev = (2 * p - 1) * (b.type === 'ruf' ? 20 : 150);
    if (p >= need1 && (!best || ev > best.ev)) best = { type: b.type, suit: b.suit, ev };
  }
  return best;
}
const BIDAT = { ruf: .56, solo: .7 };
const isAuto = s => s && (s.bot || (s.autoplay && !s.online));
let botTimer = null;
function scheduleBots() {
  clearTimeout(botTimer);
  if (role !== 'host' || !G || (G.phase !== 'play' && G.phase !== 'bid')) return;
  const s = G.seats[G.turn];
  if (!isAuto(s)) return;
  botTimer = setTimeout(() => {
    const g = G, i = g.seats.indexOf(s);
    if (!isAuto(s) || i !== g.turn) return;
    if (g.phase === 'bid') { const b = botBid(g, i); applyAction(s.token, b ? { t: 'bid', type: b.type, suit: b.suit } : { t: 'pass' }); }
    else if (g.phase === 'play') applyAction(s.token, { t: 'play', c: botCard(g, i) });
  }, G.phase === 'play' && !G.trick.length && G.lastTrick ? 2900 : 1100); // time to see the last trick
}

