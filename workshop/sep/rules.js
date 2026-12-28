const SUITS = ['S', 'H', 'C', 'D'];
const SUITNAME = { S: 'spades', H: 'hearts', C: 'clubs', D: 'diamonds' };
const RANKNAME = { 7: '7', 8: '8', 9: '9', 10: '10', 11: 'J', 12: 'Q', 13: 'K', 14: 'A' };
const RANKWORD = { 7: 'a 7', 8: 'an 8', 9: 'a 9', 10: 'a 10', 11: 'a jack', 12: 'a queen', 13: 'a king', 14: 'an ace' };
const suitOf = c => c[0];
const rankOf = c => +c.slice(1);
const isPoint = c => rankOf(c) === 10 || rankOf(c) === 14; // tens and aces: one point each, eight in the deck
const pointsIn = cards => cards.filter(isPoint).length;

function rnd(n) { const b = new Uint32Array(1); crypto.getRandomValues(b); return b[0] % n; }
const normName = n => String(n || '').replace(/\s+/g, ' ').trim().toLowerCase();
const cleanTable = n => String(n || '').replace(/[^\p{L}\p{N} '\-]/gu, '').replace(/\s+/g, ' ').trim().slice(0, 30);
function newCode() { let s = ''; for (let i = 0; i < 5; i++) s += CODE_CHARS[rnd(CODE_CHARS.length)]; return s; }
function newToken() { let s = ''; for (let i = 0; i < 24; i++) s += CODE_CHARS[rnd(CODE_CHARS.length)]; return s; }
// 32 cards, 7 to ace. With 3 players the black eights stay out, and the red eights cut like sevens.
function newDeck(n) { const d = []; for (const s of SUITS) for (let r = 7; r <= 14; r++) if (!(n === 3 && r === 8 && (s === 'S' || s === 'C'))) d.push(s + r); return d; }
function shuffle(a) { for (let i = a.length - 1; i > 0; i--) { const j = rnd(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function sortHand(hand) { return [...hand].sort((a, b) => rankOf(a) - rankOf(b) || SUITS.indexOf(suitOf(a)) - SUITS.indexOf(suitOf(b))); }
// Does card c cut a trick that was led with card lead?
const cuts = (c, lead, n) => rankOf(c) === rankOf(lead) || rankOf(c) === 7 || (n === 3 && rankOf(c) === 8);
// The last card that cut takes the trick; if nobody cut, the card that was led.
function winIndex(trick, n) { let w = 0; for (let i = 1; i < trick.length; i++) if (cuts(trick[i].c, trick[0].c, n)) w = i; return w; }
// With 4 players, partners sit opposite each other: seats 1 & 3 against 2 & 4.
const sideOf = (g, i) => g.teams ? i % 2 : i;
const sideCount = g => g.teams ? 2 : g.seats.length;
function startHand(g) {
  const n = g.seats.length;
  g.deck = shuffle(newDeck(n));
  g.hands = []; for (let i = 0; i < n; i++) g.hands.push(g.deck.splice(0, 4));
  g.captured = Array.from({ length: sideCount(g) }, () => []);
  g.trick = []; g.lastTrick = null; g.decide = false;
  g.turn = g.leader = (g.dealer + 1) % n; g.phase = 'play';
}
// Everyone has played. If an opponent holds the trick, the leader may go on with another cutting card.
function afterCard(g) {
  const n = g.seats.length;
  g.decide = false;
  if (g.trick.length % n) { g.turn = (g.turn + 1) % n; return; }
  const w = g.trick[winIndex(g.trick, n)].p;
  if (sideOf(g, w) !== sideOf(g, g.leader) && g.hands[g.leader].some(c => cuts(c, g.trick[0].c, n))) { g.turn = g.leader; g.decide = true; return; }
  endTrick(g);
}
function endTrick(g) {
  const n = g.seats.length, wi = winIndex(g.trick, n), w = g.trick[wi].p, cards = g.trick.map(x => x.c);
  g.captured[sideOf(g, w)].push(...cards);
  g.lastTrick = { id: newToken().slice(0, 8), by: w, win: wi, cards: g.trick, pts: pointsIn(cards) };
  g.trick = []; g.decide = false; g.turn = g.leader = w;
  // everyone draws back up to four cards, one at a time, the winner first
  while (g.deck.length && g.hands.some(x => x.length < 4)) for (let k = 0; k < n && g.deck.length; k++) { const x = g.hands[(w + k) % n]; if (x.length < 4) x.push(g.deck.shift()); }
  if (g.hands.every(x => !x.length)) scoreHand(g);
}
function scoreHand(g) {
  const pts = g.captured.map(pointsIn), top = Math.max(...pts), win = pts.filter(x => x === top).length === 1 ? pts.indexOf(top) : -1;
  if (win >= 0) g.scores[win]++;
  g.history.push({ round: g.round, pts, win });
  g.phase = win >= 0 && g.scores[win] >= g.target ? 'over' : 'roundEnd';
}

/* ---------- computer players (run on the host's device) ----------
   They only look at their own hand and at the cards that were played. */
const BOT_NAMES = ['Ionel', 'Ileana', 'Costel', 'Veta', 'Nelu', 'Maricica', 'Gigi', 'Lenuța'];
function botMove(g, me) {
  const n = g.seats.length, hand = g.hands[me], side = sideOf(g, me), always = c => rankOf(c) === 7 || (n === 3 && rankOf(c) === 8);
  const same = c => hand.filter(x => rankOf(x) === rankOf(c)).length;
  // how much it hurts to part with a card: cutting cards and points are worth keeping, pairs too
  const cost = c => (always(c) ? 6 : 0) + (isPoint(c) ? 4 : 0) + (same(c) - 1) * 1.2 + Math.random() * .5;
  const cheapest = list => list.reduce((a, c) => cost(c) < cost(a) ? c : a);
  if (!g.trick.length) { // leading: a plain card, best one you can defend with its pair
    const lead = c => (always(c) ? 9 : 0) + (isPoint(c) ? 6 - (same(c) - 1) * 2.5 : 0) - (same(c) - 1) * 1.5 + Math.random() * .5;
    return hand.reduce((a, c) => lead(c) < lead(a) ? c : a);
  }
  const lead = g.trick[0].c, pts = pointsIn(g.trick.map(x => x.c)), holder = g.trick[winIndex(g.trick, n)].p, ours = sideOf(g, holder) === side;
  const cutters = hand.filter(c => cuts(c, lead, n)), plain = cutters.filter(c => !always(c));
  if (g.decide) { // go on only when there is something to win
    if (!pts) return null;
    return plain.length ? plain[0] : cutters.length && (pts > 1 || Math.random() < .7) ? cutters[0] : null;
  }
  const rest = hand.filter(c => !cuts(c, lead, n));
  if (ours) { // the partner holds it: give a point if the trick looks safe
    const last = g.trick.length % n === n - 1, gift = rest.filter(isPoint);
    if (gift.length && (last || Math.random() < .35)) return gift[0];
    return cheapest(rest.length ? rest : hand);
  }
  if (plain.length && (pts || isPoint(plain[0]) || Math.random() < .75)) return plain[0];
  if (cutters.length && pts) return cutters[0];
  const junk = rest.filter(c => !isPoint(c));
  if (junk.length) return cheapest(junk);
  return cutters.length ? cutters[0] : cheapest(hand); // rather cut than give a point away
}
const isAuto = s => s && (s.bot || (s.autoplay && !s.online));
let botTimer = null;
function scheduleBots() {
  clearTimeout(botTimer);
  if (role !== 'host' || !G || G.phase !== 'play') return;
  const s = G.seats[G.turn];
  if (!isAuto(s)) return;
  botTimer = setTimeout(() => {
    const g = G, i = g.seats.indexOf(s);
    if (!isAuto(s) || i !== g.turn || g.phase !== 'play') return;
    const c = botMove(g, i);
    applyAction(s.token, c ? { t: 'play', c } : { t: 'stop' });
  }, !G.trick.length && G.lastTrick ? 3000 : 1400); // time to see the last trick
}

