/* ---------- the kinds of poker ----------
   plan: what happens in a hand, in order. hole = cards only you see, up = cards everyone sees,
   board = shared cards, bet = a betting round, draw = swap cards, toss = throw one away.
   use: how many of your own cards the hand must contain (0: any). bets: the usual betting. */
const HOLD = n => [['hole', n], ['bet'], ['board', 3], ['bet'], ['board', 1], ['bet'], ['board', 1], ['bet']];
const STUD7 = [['hole', 2], ['up', 1], ['bet'], ['up', 1], ['bet'], ['up', 1], ['bet'], ['up', 1], ['bet'], ['hole', 1], ['bet']];
const DRAW3 = n => [['hole', n], ['bet'], ['draw'], ['bet'], ['draw'], ['bet'], ['draw'], ['bet']];
const KINDS = {
  holdem: { name: 'Texas Hold\'em', fam: 'board', bets: 'nl', plan: HOLD(2), text: 'Two cards for you, five on the table for everyone. Your best five of the seven count. The most played poker in the world.' },
  omaha: { name: 'Omaha', fam: 'board', bets: 'pl', use: 2, plan: HOLD(4), text: 'Four cards for you, five on the table. Your hand must use exactly two of yours and three from the table.' },
  omaha8: { name: 'Omaha Hi-Lo', fam: 'board', bets: 'pl', use: 2, lo: true, plan: HOLD(4), text: 'Like Omaha, but the best and the lowest hand share the pot. A low hand needs five different cards of 8 or less. The ace counts high and low.' },
  omaha5: { name: 'Five-Card Omaha', fam: 'board', bets: 'pl', use: 2, plan: HOLD(5), text: 'Omaha with five cards of your own. You still use exactly two of them.' },
  short: { name: 'Short Deck', fam: 'board', bets: 'nl', short: true, plan: HOLD(2), text: 'Hold\'em with 36 cards, from 6 to ace. A flush beats a full house, and A-6-7-8-9 is a straight.' },
  pineapple: { name: 'Crazy Pineapple', fam: 'board', bets: 'nl', plan: [['hole', 3], ['bet'], ['board', 3], ['bet'], ['toss', 1], ['board', 1], ['bet'], ['board', 1], ['bet']], text: 'Hold\'em with three cards of your own. After the first three table cards and the betting, you throw one away.' },
  draw5: { name: 'Five-Card Draw', fam: 'draw', bets: 'nl', plan: [['hole', 5], ['bet'], ['draw'], ['bet']], text: 'The classic. Five cards that only you see. Swap as many as you like once. The best hand wins.' },
  wild2: { name: 'Deuces Wild', fam: 'draw', bets: 'nl', wild: true, plan: [['hole', 5], ['bet'], ['draw'], ['bet']], text: 'Five-Card Draw where every 2 is a joker: it becomes whatever card helps you most. Five of a kind beats everything.' },
  low5: { name: 'Ace-to-Five Lowball', fam: 'draw', bets: 'fl', low: 'a5', plan: [['hole', 5], ['bet'], ['draw'], ['bet']], text: 'Upside down: the lowest hand wins. Straights and flushes don\'t matter, the ace is low. The best hand is 5-4-3-2-A.' },
  td27: { name: '2-7 Triple Draw', fam: 'draw', bets: 'fl', low: '27', plan: DRAW3(5), text: 'The lowest hand wins, with three swaps. Here the ace is high, and straights and flushes are bad. The best hand is 7-5-4-3-2.' },
  badugi: { name: 'Badugi', fam: 'draw', bets: 'fl', low: 'bad', plan: DRAW3(4), text: 'Four cards, three swaps. You want four low cards with four different suits and four different ranks. Cards that repeat a suit or a rank don\'t count.' },
  stud7: { name: 'Seven-Card Stud', fam: 'stud', bets: 'fl', plan: STUD7, text: 'No shared cards. You get seven: three hidden, four that everyone sees. Your best five count.' },
  stud8: { name: 'Stud Hi-Lo', fam: 'stud', bets: 'fl', lo: true, plan: STUD7, text: 'Seven-Card Stud where the best and the lowest hand share the pot. A low hand needs five different cards of 8 or less.' },
  razz: { name: 'Razz', fam: 'stud', bets: 'fl', low: 'a5', plan: STUD7, text: 'Seven-Card Stud upside down: the lowest five cards win. Straights and flushes don\'t matter, the ace is low.' },
  stud5: { name: 'Five-Card Stud', fam: 'stud', bets: 'nl', plan: [['hole', 1], ['up', 1], ['bet'], ['up', 1], ['bet'], ['up', 1], ['bet'], ['up', 1], ['bet']], text: 'One hidden card, four that everyone sees. The poker of the old Western films.' },
};
const HORSE = ['holdem', 'omaha8', 'razz', 'stud7', 'stud8'];
const MIXES = {
  horse: { name: 'H.O.R.S.E.', text: 'Five games in turn, a new one every hand: Hold\'em, Omaha Hi-Lo, Razz, Seven-Card Stud and Stud Hi-Lo.' },
  dealer: { name: 'Dealer\'s Choice', text: 'The dealer picks the kind of poker for every hand. The deal goes round, so everyone gets to choose.' },
};
const FAMILIES = [['board', 'Shared cards on the table'], ['draw', 'Swap your cards'], ['stud', 'Some cards open, no shared cards']];
const BETS = { usual: 'Usual', nl: 'No limit', pl: 'Pot limit', fl: 'Fixed limit' };
const START_CHIPS = 1000, LEVELS = [20, 30, 50, 100, 150, 200, 300, 400, 600, 1000], LEVEL_HANDS = 8;
const kindOf = g => KINDS[g.cur];

function newDeck(k) { const d = []; for (const s of SUITS) for (let r = k && k.short ? 6 : 2; r <= 14; r++) d.push(s + r); return d; }
function shuffle(a) { for (let i = a.length - 1; i > 0; i--) { const j = rnd(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function sortHand(hand, k) { const v = c => k && k.low && k.low !== '27' && rankOf(c) === 14 ? 1 : k && k.wild && rankOf(c) === 2 ? 15 : rankOf(c); return [...hand].sort((a, b) => v(b) - v(a) || SUITS.indexOf(suitOf(a)) - SUITS.indexOf(suitOf(b))); }

/* ---------- what a hand is worth ----------
   Every hand becomes one number, higher is better. Category first, then the ranks that decide. */
const P5 = 759375, CATS = ['high card', 'pair', 'two pair', 'three of a kind', 'straight', 'flush', 'full house', 'four of a kind', 'straight flush', 'five of a kind'];
function scoreRanks(ranks, flush, k, plain) {
  const n = ranks.length, cnt = new Uint8Array(16); let distinct = 0;
  for (const r of ranks) if (!cnt[r]++) distinct++;
  let cat = 0, v = 0, digits = 0;
  if (distinct === n) {
    let hi = 15, lo = 0;
    while (hi && !cnt[hi]) hi--; while (lo < 15 && !cnt[lo]) lo++;
    if (n === 5 && !plain) {
      let st = hi - lo === 4 ? hi : 0;
      if (!st && cnt[14] && !(k && k.low)) { if (cnt[5] && cnt[4] && cnt[3] && cnt[2]) st = 5; else if (k && k.short && cnt[9] && cnt[8] && cnt[7] && cnt[6]) st = 9; }
      if (st) return (flush ? 8 : 4) * P5 + st * 50625;
      if (flush) cat = k && k.short ? 6 : 5;
    }
    for (let r = hi; r >= lo; r--) if (cnt[r]) { v = v * 15 + r; digits++; }
  } else {
    let top = 0, pairs = 0;
    for (let c = 5; c; c--) for (let r = 15; r; r--) if (cnt[r] === c) { v = v * 15 + r; digits++; if (!top) top = c; if (c >= 2) pairs++; }
    cat = top === 5 ? 9 : top === 4 ? 7 : top === 3 ? (pairs > 1 ? (k && k.short ? 5 : 6) : 3) : pairs > 1 ? 2 : 1;
  }
  while (digits++ < 5) v *= 15;
  return cat * P5 + v;
}
const lowRank = c => rankOf(c) === 14 ? 1 : rankOf(c);
const allSuited = cards => cards.every(c => c[0] === cards[0][0]);
const highScore = (cards, k) => scoreRanks(cards.map(rankOf), cards.length === 5 && allSuited(cards), k);
const lowScore = cards => -scoreRanks(cards.map(lowRank), false, null, true); // ace to five
function wildScore(cards) {
  const nat = cards.filter(c => rankOf(c) !== 2), w = cards.length - nat.length;
  if (!w) return highScore(cards);
  if (!nat.length) return 9 * P5 + 14 * 50625;
  const fl = cards.length === 5 && allSuited(nat), r = nat.map(rankOf); let best = 0;
  const go = (left, from) => { if (!left) { best = Math.max(best, scoreRanks(r, fl)); return; } for (let x = from; x >= 2; x--) { r.push(x); go(left - 1, x); r.pop(); } };
  go(w, 14); return best;
}
function badugi(cards) { // the best set of cards with no rank and no suit twice
  let best = -1e9, use = [];
  for (let m = 1; m < 1 << cards.length; m++) {
    const set = cards.filter((_, i) => m >> i & 1), rk = new Set(set.map(rankOf)), su = new Set(set.map(suitOf));
    if (rk.size < set.length || su.size < set.length) continue;
    let v = 0; for (const r of set.map(lowRank).sort((a, b) => b - a)) v = v * 15 + r;
    const s = set.length * P5 - v; if (s > best) { best = s; use = set; }
  }
  return [best, use];
}
const PICKS = {};
function picks(n, k) { // all ways to take k of n
  const key = n * 10 + k; if (PICKS[key]) return PICKS[key];
  const out = [], go = (s, a) => { if (a.length === k) { out.push(a); return; } for (let i = s; i < n; i++) go(i + 1, [...a, i]); };
  go(0, []); return PICKS[key] = out;
}
function eachFive(k, hole, board, f) {
  if (k.use && board.length >= 3) { for (const a of picks(hole.length, 2)) for (const b of picks(board.length, 3)) f([hole[a[0]], hole[a[1]], board[b[0]], board[b[1]], board[b[2]]]); return; }
  if (k.use) { for (const a of picks(hole.length, 2)) f([hole[a[0]], hole[a[1]]]); return; }
  const all = hole.concat(board);
  if (all.length <= 5) f(all); else for (const a of picks(all.length, 5)) f(a.map(i => all[i]));
}
// { hi: [score, cards], lo: [score, cards] or null }; in games where only low counts, hi is that low hand
function best(k, hole, board = []) {
  if (k.low === 'bad') return { hi: badugi(hole), lo: null };
  const val = k.low === 'a5' ? lowScore : k.low === '27' ? c => -highScore(c, k) : k.wild ? wildScore : c => highScore(c, k);
  let hi = [-1e9, []], lo = null;
  eachFive(k, hole, board, c => {
    const s = val(c); if (s > hi[0]) hi = [s, c];
    if (k.lo && c.length === 5) { const l = lowScore(c); if (l > -9 * 50625 && (!lo || l > lo[0])) lo = [l, c]; } // 8 or better
  });
  return { hi, lo };
}
const PLURAL = { 1: 'aces', 2: 'twos', 3: 'threes', 4: 'fours', 5: 'fives', 6: 'sixes', 7: 'sevens', 8: 'eights', 9: 'nines', 10: 'tens', 11: 'jacks', 12: 'queens', 13: 'kings', 14: 'aces' };
const ONE = r => r === 1 ? 'ace' : { 11: 'jack', 12: 'queen', 13: 'king', 14: 'ace' }[r] || String(r);
const dash = d => d.map(r => r === 1 ? 'A' : RANKNAME[r]).join('-');
function describe(k, score, isLow) {
  if (k.low === 'bad') {
    const n = Math.ceil(score / P5), d = []; let v = n * P5 - score; while (v > 0) { d.unshift(v % 15); v = Math.floor(v / 15); }
    return n === 4 ? `a badugi, ${dash(d)}` : `${n} good card${n === 1 ? '' : 's'}, ${dash(d)}`;
  }
  const s = Math.abs(score); let cat = Math.floor(s / P5), v = s % P5; const d = [];
  for (let i = 0; i < 5; i++) { d.unshift(v % 15); v = Math.floor(v / 15); }
  const e = d.filter(Boolean);
  if (k.short && (cat === 5 || cat === 6)) cat = 11 - cat;
  if (!cat) return isLow || k.low ? `${dash(e)} low` : `${ONE(d[0])} high`;
  return [null, `a pair of ${PLURAL[d[0]]}`, `two pair, ${PLURAL[d[0]]} and ${PLURAL[d[1]]}`, `three ${PLURAL[d[0]]}`, `a straight to the ${ONE(d[0])}`, `a flush, ${ONE(d[0])} high`, `a full house, ${PLURAL[d[0]]} over ${PLURAL[d[1]]}`,
    `four ${PLURAL[d[0]]}`, d[0] === 14 ? 'a royal flush' : `a straight flush to the ${ONE(d[0])}`, `five ${PLURAL[d[0]]}`][cat];
}

/* ---------- a hand of poker ---------- */
const sum = a => a.reduce((x, y) => x + y, 0);
const inHand = (g, i) => g.dealt[i] && !g.folded[i];
const canAct = (g, i) => inHand(g, i) && g.chips[i] > 0;
const liveSeats = g => g.seats.map((_, i) => i).filter(i => inHand(g, i));
const roundFrom = (g, i) => g.seats.map((_, k) => (i + k) % g.seats.length); // every seat, starting with seat i
const nextSeat = (g, i, ok) => roundFrom(g, i + 1).find(ok);
function blankHand(g) {
  const n = g.seats.length, z = v => Array.from({ length: n }, () => v);
  Object.assign(g, { hands: z(0).map(() => []), up: z(0).map(() => []), board: [], muck: [], deck: [], put: z(0), total: z(0), folded: z(false), acted: z(false), said: z(''), dealt: g.chips.map(c => c > 0),
    bet: 0, raises: 0, minRaise: 0, si: -1, br: -1, turn: -1, step: '', run: false, result: null, last: null, before: [...g.chips], blind: [-1, -1] });
}
function startHand(g) {
  g.bb = g.length ? LEVELS[0] : LEVELS[Math.min(LEVELS.length - 1, Math.floor((g.round - 1) / LEVEL_HANDS))];
  blankHand(g);
  if (g.game === 'dealer') { g.phase = 'choose'; g.cur = null; g.turn = g.dealer; return; }
  dealHand(g, g.game === 'horse' ? HORSE[(g.round - 1) % HORSE.length] : g.game);
}
function pay(g, i, amt) { const a = Math.min(amt, g.chips[i]); g.chips[i] -= a; g.total[i] += a; return a; }
function dealHand(g, cur) {
  g.cur = cur; g.phase = 'play'; g.lim = g.bets === 'usual' ? (g.game === 'horse' ? 'fl' : KINDS[cur].bets) : g.bets;
  const k = kindOf(g); g.deck = shuffle(newDeck(k)); g.minRaise = g.bb;
  if (k.fam === 'stud') { g.ante = g.bb / 4 | 0; for (const i of liveSeats(g)) pay(g, i, g.ante); }
  else { // blinds; with two players the dealer has the small one
    g.ante = 0;
    const two = liveSeats(g).length === 2, sb = two ? g.dealer : nextSeat(g, g.dealer, i => g.dealt[i]), bb = nextSeat(g, sb, i => g.dealt[i]);
    g.put[sb] = pay(g, sb, g.bb / 2); g.put[bb] = pay(g, bb, g.bb); g.bet = g.bb; g.raises = 1; g.blind = [sb, bb];
    g.said[sb] = 'Small blind'; g.said[bb] = 'Big blind';
  }
  goOn(g);
}
const betRounds = k => k.plan.filter(s => s[0] === 'bet').length;
const unitOf = g => g.lim === 'fl' && g.br >= Math.floor(betRounds(kindOf(g)) / 2) ? g.bb * 2 : g.bb;
function take(g) { if (!g.deck.length) { g.deck = shuffle(g.muck); g.muck = []; } return g.deck.shift(); }
// Goes through the plan until someone has to decide something.
function goOn(g) {
  const k = kindOf(g); g.run = false; g.turn = -1;
  for (;;) {
    const st = k.plan[++g.si], order = roundFrom(g, g.dealer + 1).filter(i => inHand(g, i));
    if (!st) return showdown(g);
    const [what, n] = st; g.step = what;
    if (what === 'hole') for (let c = 0; c < n; c++) for (const i of order) g.hands[i].push(take(g));
    else if (what === 'up') for (let c = 0; c < n; c++) for (const i of order) { const x = take(g); g.hands[i].push(x); g.up[i].push(x); }
    else if (what === 'board') for (let c = 0; c < n; c++) g.board.push(take(g));
    else if (what === 'bet') {
      if (openBetting(g)) return;
      const nx = k.plan[g.si + 1]; if (nx && !['draw', 'toss'].includes(nx[0])) { g.run = true; return; } // nobody can bet any more: the host's timer deals on, one step at a time
    } else { g.left = order; g.turn = order[0]; g.said = g.said.map((s, i) => g.folded[i] ? s : ''); return; }
  }
}
function openBetting(g) {
  const k = kindOf(g), first = ++g.br === 0; let from;
  g.acted = g.acted.map(() => false);
  if (!first) { g.put = g.put.map(() => 0); g.bet = 0; g.raises = 0; g.said = g.said.map((s, i) => g.folded[i] || g.chips[i] === 0 ? s : ''); }
  g.minRaise = unitOf(g); g.last = null;
  if (k.fam === 'stud') {
    const live = roundFrom(g, g.dealer + 1).filter(i => inHand(g, i));
    if (first) { // the lowest open card (in Razz the highest) has to start with a small bet
      const v = i => { const c = g.up[i][0], s = 'CDHS'.indexOf(suitOf(c)); return k.low ? -(lowRank(c) * 4 + s) : rankOf(c) * 4 + s; };
      const b = live.reduce((a, i) => v(i) < v(a) ? i : a);
      g.put[b] = pay(g, b, g.bb / 2); g.bet = g.bb / 2; g.acted[b] = true; g.said[b] = `Has to start: ${g.put[b]}`; from = (b + 1) % g.seats.length;
    } else { const v = {}; for (const i of live) v[i] = best(k, g.up[i]).hi[0]; from = live.reduce((a, i) => v[i] > v[a] ? i : a); }
  } else from = first ? (g.blind[1] + 1) % g.seats.length : (g.dealer + 1) % g.seats.length;
  return nextToAct(g, from);
}
function nextToAct(g, from) {
  const can = liveSeats(g).filter(i => canAct(g, i));
  if (can.length === 1) { const top = Math.max(0, ...liveSeats(g).filter(i => i !== can[0]).map(i => g.put[i])); g.bet = Math.min(g.bet, Math.max(top, g.put[can[0]])); if (g.put[can[0]] >= g.bet) return false; }
  const i = roundFrom(g, from).find(x => canAct(g, x) && (!g.acted[x] || g.put[x] < g.bet));
  if (i === undefined) return false;
  g.turn = i; return true;
}
// What the player whose turn it is may do.
function options(g) {
  const i = g.turn, chips = g.chips[i], put = g.put[i], call = Math.min(chips, g.bet - put), pot = sum(g.total), unit = unitOf(g), all = put + chips;
  let min = g.bet < unit ? unit : g.bet + (g.lim === 'fl' ? unit : g.minRaise), max = g.lim === 'nl' ? all : g.lim === 'fl' ? min : Math.max(min, g.bet + pot + (g.bet - put));
  const others = liveSeats(g).some(x => x !== i && g.chips[x] > 0);
  const raise = others && !g.acted[i] && all > g.bet && !(g.lim === 'fl' && g.raises >= 4);
  min = Math.min(min, all); max = Math.min(max, all);
  return { call, pot, raise, min, max, all, bet: g.bet };
}
function betAct(g, a) { // a: fold, call (also check) or bet to an amount; returns whether it was allowed
  const i = g.turn, o = options(g); let say;
  if (a.t === 'bet') {
    const to = Math.floor(a.to);
    if (!o.raise || !(to >= o.min && to <= o.max)) return false;
    const unit = unitOf(g), full = to >= (g.bet < unit ? unit : g.bet + (g.lim === 'fl' ? unit : g.minRaise));
    say = (g.bet ? 'Raise to ' : 'Bet ') + to;
    pay(g, i, to - g.put[i]);
    if (full) { if (g.bet >= unit || !g.bet) g.minRaise = Math.max(unit, to - g.bet); g.raises++; g.acted = g.acted.map(() => false); }
    g.put[i] = to; g.bet = to;
  } else if (a.t === 'fold' && o.call > 0) { g.folded[i] = true; g.muck.push(...g.hands[i]); say = 'Fold'; }
  else if (a.t === 'call' || a.t === 'fold') { say = o.call ? 'Call ' + o.call : 'Check'; g.put[i] += pay(g, i, o.call); }
  else return false;
  if (!g.chips[i] && !g.folded[i]) say = 'All in';
  g.acted[i] = true; g.said[i] = say; g.last = { p: i, say };
  if (liveSeats(g).length === 1) { showdown(g); return true; }
  g.turn = -1;
  if (!nextToAct(g, (i + 1) % g.seats.length)) goOn(g);
  return true;
}
function drawAct(g, cards) { // swap (or, in Crazy Pineapple, throw away) cards
  const i = g.turn, toss = g.step === 'toss';
  if (!Array.isArray(cards) || new Set(cards).size !== cards.length || !cards.every(c => g.hands[i].includes(c)) || (toss && cards.length !== 1)) return false;
  const keep = g.hands[i].filter(c => !cards.includes(c));
  if (!toss) for (let c = 0; c < cards.length; c++) keep.push(take(g));
  g.hands[i] = keep; g.muck.push(...cards);
  const say = toss ? 'Threw one away' : cards.length ? `Swapped ${cards.length}` : 'Kept all';
  g.said[i] = say; g.last = { p: i, say };
  g.left = g.left.slice(1);
  if (g.left.length) g.turn = g.left[0]; else goOn(g);
  return true;
}
function showdown(g) {
  const k = kindOf(g), live = liveSeats(g), n = g.seats.length, order = roundFrom(g, g.dealer + 1);
  const res = { fold: live.length === 1, pots: [], info: {}, back: null }, val = {};
  g.turn = -1; g.run = false;
  // a bet nobody could match goes back
  const top = [...g.total].sort((a, b) => b - a), big = g.total.indexOf(top[0]);
  if (n > 1 && top[0] > top[1]) { const x = top[0] - top[1]; g.total[big] -= x; g.chips[big] += x; }
  if (!res.fold) for (const i of live) { const b = val[i] = best(k, g.hands[i], g.board); res.info[i] = { hi: describe(k, b.hi[0]), use: b.hi[1], lo: b.lo ? describe(k, b.lo[0], true) : null, loUse: b.lo ? b.lo[1] : null }; }
  // side pots: one for each amount someone is all in with
  let prev = 0, pots = [];
  for (const lv of [...new Set(live.map(i => g.total[i]))].sort((a, b) => a - b)) {
    const amt = sum(g.total.map(t => Math.min(t, lv) - Math.min(t, prev))), who = live.filter(i => g.total[i] >= lv); prev = lv;
    const lp = pots[pots.length - 1]; if (lp && lp.who.length === who.length) lp.amt += amt; else if (amt) pots.push({ amt, who });
  }
  const over = sum(g.total) - sum(pots.map(p => p.amt)); if (over > 0) { if (pots.length) pots[pots.length - 1].amt += over; else pots.push({ amt: over, who: live }); }
  const share = (amt, win) => { const each = Math.floor(amt / win.length); let odd = amt - each * win.length; for (const i of order) if (win.includes(i)) { g.chips[i] += each + (odd > 0 ? 1 : 0); odd--; } };
  for (const p of pots) {
    if (p.who.length === 1) { share(p.amt, p.who); res.pots.push({ amt: p.amt, hi: p.who, lo: null }); continue; }
    const winners = f => { const m = Math.max(...p.who.map(f)); return p.who.filter(i => f(i) === m); };
    const hi = winners(i => val[i].hi[0]), lo = k.lo && p.who.some(i => val[i].lo) ? winners(i => val[i].lo ? val[i].lo[0] : -1e9) : null;
    const half = lo ? Math.floor(p.amt / 2) : 0;
    share(p.amt - half, hi); if (lo) share(half, lo);
    res.pots.push({ amt: p.amt, hi, lo });
  }
  g.total = g.total.map(() => 0); g.put = g.put.map(() => 0);
  const d = g.chips.map((c, i) => c - g.before[i]);
  g.result = res; g.history.push({ round: g.round, cur: g.cur, d });
  g.chips.forEach((c, i) => { if (!c && g.dealt[i]) g.out[i] = g.round * 1e6 + g.before[i]; });
  const left = g.chips.filter(Boolean).length, people = g.seats.some((s, i) => !s.bot && g.chips[i]);
  g.phase = left < 2 || !people || (g.length && g.round >= g.length) ? 'over' : 'roundEnd';
}
// Final places: the most chips first; players without chips by how long they stayed in.
const standing = (g, i) => g.chips[i] ? 1e12 + g.chips[i] : g.out[i];
const placeOf = (g, i) => 1 + g.seats.filter((_, x) => standing(g, x) > standing(g, i)).length;

/* ---------- computer players (run on the host's device) ----------
   They only look at their own cards and at the open ones, and imagine the rest at random. */
const BOT_NAMES = ['Ace', 'Lola', 'Slim', 'Dolly', 'Tex', 'Ruby', 'Doc', 'Pearl'];
// Which cards to keep when swapping
function keepCards(k, hand, more) {
  if (k.low === 'bad') { const b = badugi(hand)[1]; return b.length === 4 && Math.max(...b.map(lowRank)) <= (more ? 10 : 13) ? b : b.filter(c => lowRank(c) <= (more ? 8 : 10) || b.length === 1); }
  if (k.low) {
    const v = k.low === '27' ? rankOf : lowRank, lim = more > 1 ? 7 : more ? 8 : 9, seen = new Set(), keep = [];
    for (const c of [...hand].sort((a, b) => v(a) - v(b))) if (!seen.has(v(c)) && v(c) <= lim) { seen.add(v(c)); keep.push(c); }
    if (keep.length === 5 && k.low === '27' && -best(k, hand).hi[0] >= P5) keep.pop(); // a straight or a flush is bad here
    return keep;
  }
  const wild = c => k.wild && rankOf(c) === 2, w = hand.filter(wild), rest = hand.filter(c => !wild(c)), s = best(k, hand).hi[0], cat = Math.floor(s / P5);
  if (cat >= 4 && cat !== 7 && cat !== 9) return hand;
  const by = {}; for (const c of rest) (by[rankOf(c)] = by[rankOf(c)] || []).push(c);
  const pairs = Object.values(by).filter(x => x.length > 1); if (pairs.length) return w.concat(pairs.flat());
  for (const s2 of SUITS) { const f = rest.filter(c => suitOf(c) === s2); if (f.length + w.length >= 4) return w.concat(f); }
  const rs = [...rest].sort((a, b) => rankOf(b) - rankOf(a));
  for (let i = 0; i + 4 - w.length <= rs.length; i++) { const x = rs.slice(i, i + 4 - w.length); if (x.length && rankOf(x[0]) - rankOf(x[x.length - 1]) <= 3) return w.concat(x); }
  return w.concat(rs.filter(c => rankOf(c) >= 13).slice(0, 2));
}
// The share of the pot this hand can expect if everyone stayed in to the end
function equity(k, mine, board, ups, swapsLeft, rounds) {
  const seen = new Set([...mine, ...board, ...ups.flat()]), deck = newDeck(k).filter(c => !seen.has(c)), size = k.plan.reduce((a, s) => a + (s[0] === 'hole' || s[0] === 'up' ? s[1] : s[0] === 'toss' ? -1 : 0), 0);
  const swaps = k.plan.filter(s => s[0] === 'draw').length; let won = 0;
  for (let t = 0; t < rounds; t++) {
    let p = 0; const next = () => { if (p >= deck.length) p = 0; const j = p + Math.floor(Math.random() * (deck.length - p)); [deck[p], deck[j]] = [deck[j], deck[p]]; return deck[p++]; };
    const fill = (h, n) => { while (h.length < n) h.push(next()); return h; }, swap = (h, n) => { for (; n > 0; n--) h = fill([...keepCards(k, h, n - 1)], size); return h; };
    const b = k.fam === 'board' ? fill([...board], 5) : [], me = best(k, swap(fill([...mine], size), swapsLeft), b);
    let hiN = 1, loN = me.lo ? 1 : 0, hiWin = true, anyLo = !!me.lo;
    for (const u of ups) {
      const o = best(k, swap(fill([...u], size), swaps), b);
      if (o.hi[0] > me.hi[0]) hiWin = false; else if (o.hi[0] === me.hi[0]) hiN++;
      if (o.lo) { anyLo = true; if (loN) { if (o.lo[0] > me.lo[0]) loN = 0; else if (o.lo[0] === me.lo[0]) loN++; } }
    }
    const h = hiWin ? 1 / hiN : 0; won += anyLo ? h / 2 + (loN ? .5 / loN : 0) : h;
  }
  return won / rounds;
}
function botMove(g, me) {
  if (g.phase === 'choose') { const l = Object.keys(KINDS); return { t: 'choose', v: l[rnd(l.length)] }; }
  const k = kindOf(g), hand = g.hands[me], opps = liveSeats(g).filter(i => i !== me), swapsLeft = k.plan.slice(g.si + 1).filter(s => s[0] === 'draw').length;
  const ups = opps.map(i => g.up[i]), quick = k.use ? 60 : 120;
  if (g.step === 'toss') { const s = hand.map(c => equity({ ...k, plan: HOLD(2) }, hand.filter(x => x !== c), g.board, ups, 0, 70)); return { t: 'draw', cards: [hand[s.indexOf(Math.max(...s))]] }; }
  if (g.step === 'draw') { const keep = keepCards(k, hand, swapsLeft); return { t: 'draw', cards: hand.filter(c => !keep.includes(c)) }; }
  const o = options(g), fair = 1 / (opps.length + 1), r = Math.random();
  let e = equity(k, hand, g.board, ups, swapsLeft, quick);
  const size = f => { const want = g.lim === 'fl' ? o.min : Math.round((o.bet + (o.pot + o.call) * f) / 5) * 5; return { t: 'bet', to: want > o.max * .8 && g.lim !== 'fl' ? o.max : Math.max(o.min, Math.min(o.max, want)) }; };
  if (!o.call) return o.raise && (e > fair * 1.35 ? r < .75 : r < .07) ? size(.4 + Math.random() * .4) : { t: 'call' };
  e -= .035 * Math.max(0, g.raises - (g.br ? 0 : 1)) + (o.call > g.chips[me] * .4 ? .06 : 0); // someone who bets usually has something
  const odds = o.call / (o.pot + o.call);
  if (o.raise && e > Math.max(fair * 1.6, .3) && r < .6) return size(.5 + Math.random() * .4);
  if (e > odds + .02 || (o.call <= g.bb / 2 && e > fair * .6)) return { t: 'call' };
  return { t: 'fold' };
}
