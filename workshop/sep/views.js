const listOr = a => a.length < 2 ? a[0] : a.slice(0, -1).join(', ') + ' or ' + a[a.length - 1];
// "a 9 or a 7": the cards that cut the trick on the table
function cutWords() { const r = [rankOf(V.trick[0].c), 7]; if (V.seats.length === 3) r.push(8); return listOr([...new Set(r)].map(x => RANKWORD[x])); }
const holderNow = () => V.trick[winIndex(V.trick, V.seats.length)].p;
function playCard(c) {
  if (!isMyTurn(V) || pending || lostHost) return;
  if (V.decide && !cuts(c, V.trick[0].c, V.seats.length)) { toast(`To go on you need ${cutWords()}.`); return; }
  act({ t: 'play', c });
}
function handBar() {
  const me = V.me, n = V.seats.length, myTurn = isMyTurn(V) && !pending && !lostHost;
  const hand = orderedHand(), handEl = h('div', { class: 'hand' });
  for (const c of hand) {
    const cut = V.trick.length > 0 && cuts(c, V.trick[0].c, n);
    const el = cardEl(c, { onclick: () => { if (Date.now() - suppressClick < 400) return; playCard(c); }, state: !myTurn ? '' : !V.trick.length || cut ? 'ok' : V.decide ? 'no' : '' });
    el.dataset.card = c;
    if (!myTurn || (V.decide && !cut)) el.setAttribute('aria-disabled', 'true');
    handEl.append(el);
  }
  if (hand.length > 1) enableHandDrag(handEl);
  const bar = h('section', { class: 'panel handbar' }, statusLine());
  if (V.decide && isMyTurn(V)) bar.append(h('div', { class: 'row', style: 'justify-content:center' }, h('button', { class: 'primary', disabled: !myTurn, onclick: () => act({ t: 'stop' }), text: 'Let it go' })));
  const ms = sideOfV(me), p = V.points[ms];
  if (V.phase !== 'play') { const a = actionArea(); if (a) bar.append(h('div', { class: 'row', style: 'justify-content:center' }, a)); }
  bar.append(hand.length ? handEl : '',
    h('div', { class: 'row', style: 'justify-content:space-between' },
      h('span', { class: 'sub', text: `${V.teams ? 'Your team has' : 'You have'} ${p} of 8 points` }),
      hand.length > 1 ? h('button', { class: 'sndbtn', onclick: () => { handOrder = sortHand(V.myHand); render(); }, text: 'Sort' }) : null));
  return bar;
}
// Players sit around the table in playing order, you at the bottom; play goes clockwise.
// Each player's cards of the trick lie in front of them, the one that takes it is marked.
function roundTable() {
  const n = V.seats.length, me = V.me;
  // [seat, cards] for every place, going round from you; in % of the table
  const PLACE = { 2: [[[50, 95], [50, 78]], [[50, 9], [50, 38]]], 3: [[[50, 95], [50, 78]], [[17, 14], [27, 47]], [[83, 14], [73, 47]]], 4: [[[50, 95], [50, 79]], [[14, 26], [22, 62]], [[50, 9], [50, 39]], [[86, 26], [78, 62]]] };
  const at = (i, what) => { const [x, y] = PLACE[n][me >= 0 ? (i - me + n) % n : i][what]; return `left:${x}%;top:${y}%`; };
  const t = h('section', { class: 'rt sep', 'aria-label': 'The table' }, h('div', { class: 'rt-felt' }));
  t.append(h('div', { class: 'rt-trump' }, h('span', { class: 'label', text: 'Deck' }), V.deckCount ? cardEl('X', { small: true }) : h('span', { class: 'none', text: 'Empty' }), h('span', { class: 'sub', style: 'font-size:.75rem', text: `${V.deckCount} left` })));
  const old = !V.trick.length && V.lastTrick && (Date.now() < holdUntil || V.phase !== 'play'); // the finished trick stays a moment
  const trick = V.trick.length ? V.trick : old ? V.lastTrick.cards : [], wi = trick.length ? winIndex(trick, n) : -1;
  for (let i = 0; i < n; i++) {
    const mine = trick.map((x, k) => ({ x, k })).filter(o => o.x.p === i);
    if (mine.length) t.append(h('div', { class: 'stk' + (mine.length > 2 ? ' many' : ''), style: at(i, 1) }, mine.map(o => cardEl(o.x.c, { state: o.k === wi ? 'win' : '' }))));
  }
  if (!trick.length && V.phase === 'play') t.append(h('div', { class: 'rt-center' }, h('span', { text: V.turn === me ? 'You lead' : `${nameOf(V.turn)} leads` })));
  const nxt = V.phase === 'play' && !V.decide && (V.trick.length + 1) % n ? (V.turn + 1) % n : null;
  for (let i = 0; i < n; i++) {
    if (i === me) continue; // your place is the panel with your cards, right below
    const s = V.seats[i], turn = V.phase === 'play' && V.turn === i, side = sideOfV(i);
    const tag = turn ? 'Playing' : (i === nxt ? 'Next' : null);
    t.append(h('div', { class: 'rt-seat' + (turn ? ' turn' : '') + (i === me ? ' me' : '') + (s.online ? '' : ' offline'), style: at(i, 0) },
      tag ? h('span', { class: 'rt-tag' + (turn ? '' : ' next'), text: tag }) : null,
      i === V.dealer ? h('span', { class: 'rt-dealer', title: 'Dealer', 'aria-label': 'Dealer', text: 'D' }) : null,
      h('div', { class: 'rt-name' }, nameOf(i), V.teams ? h('span', { class: 'team', text: side ? 'B' : 'A' }) : null),
      h('div', { class: 'rt-meta' }, s.online || s.autoplay ? `${V.handCounts[i]} in hand` : 'Disconnected',
        s.bot ? h('span', { class: 'cpu', text: 'CPU' }) : (s.autoplay ? h('span', { class: 'cpu', text: 'auto' }) : null)),
      h('div', { class: 'rt-meta', text: `${V.teams ? `Team ${side ? 'B' : 'A'}: ` : ''}${V.points[side]} pts` })));
  }
  return t;
}
function lastMoveEl() {
  const m = V.lastTrick;
  if (!m || Date.now() < holdUntil) return null;
  const row = h('div', { class: 'lastmove' }, m.cards.map((x, i) => cardEl(x.c, { small: true, state: i === m.win ? 'win' : '' })));
  return h('div', { class: 'wrap', style: 'gap:6px;align-items:center' }, h('span', { class: 'label', text: 'Last trick' }), row,
    h('p', { class: 'sub', text: `${nameOf(m.by)} took it: ${m.pts ? `${m.pts} point${m.pts === 1 ? '' : 's'}` : 'no points'}.` }));
}
function statusLine() {
  let txt = '', mine = false;
  if (V.phase === 'play') {
    mine = V.turn === V.me;
    const pts = pointsIn(V.trick.map(x => x.c)), pile = pts ? ` ${pts} point${pts === 1 ? '' : 's'} on the table.` : '';
    if (!V.trick.length) txt = mine ? 'Your turn: play any card.' : `Waiting for ${nameOf(V.turn)} to play.`;
    else if (V.decide) txt = mine ? `${nameOf(holderNow())} cut. Go on with ${cutWords()}, or let it go.${pile}` : `${nameOf(V.turn)} can go on or let it go.${pile}`;
    else {
      const w = cutWords(), only = rankOf(V.trick[0].c) === 7 && V.seats.length !== 3;
      txt = mine ? `Your turn. ${only ? 'Only a 7 cuts.' : `${w[0].toUpperCase()}${w.slice(1)} cuts.`}${pile}` : `Waiting for ${nameOf(V.turn)} to play.${pile}`;
    }
  } else if (V.phase === 'roundEnd' || V.phase === 'over') {
    const r = V.history[V.history.length - 1];
    if (V.phase === 'over') {
      const top = Math.max(...V.scores), name = sideName(V.scores.indexOf(top));
      txt = `${name} ${V.teams || name === 'You' ? 'win' : 'wins'} the match with ${top} game${top === 1 ? '' : 's'}!`;
      mine = true;
    } else if (r.win < 0) txt = `Game ${V.round} is a draw: ${r.pts.join(' to ')}. Nobody scores.`;
    else { const name = sideName(r.win); txt = `${name} ${V.teams || name === 'You' ? 'win' : 'wins'} game ${V.round}, ${r.pts[r.win]} to ${r.pts.filter((_, i) => i !== r.win).join(' and ')}.`; }
  }
  return h('div', { class: 'msg' + (mine ? ' mine' : ''), text: txt });
}
function actionArea() {
  const off = pending || lostHost;
  if (V.me < 0) return null;
  if (V.phase === 'roundEnd') return h('button', { class: 'primary', disabled: off, onclick: () => act({ t: 'next' }), text: `Deal game ${V.round + 1}` });
  if (V.phase === 'over' && role === 'host') return h('button', { class: 'primary', onclick: () => act({ t: 'end' }), text: 'Back to the lobby for a new match' });
  return null;
}
function scorePanel() {
  const S = V.scores.length;
  const sec = h('section', { class: 'panel' }, h('div', { class: 'row', style: 'justify-content:space-between' }, h('h2', { text: 'Score sheet' }), h('span', { class: 'sub', text: V.target === 1 ? 'one game' : `first to win ${V.target} games` })));
  const t = h('table', { class: 'sheet' }, h('thead', null, h('tr', null, h('th', { text: 'Game' }), Array.from({ length: S }, (_, s) => h('th', { text: sideName(s) })))));
  const b = h('tbody');
  for (const r of V.history) b.append(h('tr', null, h('td', { class: 'rn', text: r.round }), r.pts.map((p, s) => h('td', null, h('span', { class: s === r.win ? 'pos' : '', text: p + (s === r.win ? ' ✓' : '') })))));
  b.append(h('tr', { class: 'total' }, h('td', { text: 'Won' }), V.scores.map(x => h('td', { text: x }))));
  t.append(b);
  sec.append(h('div', { class: 'scroll' }, t));
  return sec;
}
function rulesPanel() {
  return h('details', { class: 'panel rules' }, h('summary', { text: 'How to play' }),
    h('p', { text: 'Șeptică is a Romanian card game. The deck has 32 cards, from 7 to ace. The tens and the aces are worth 1 point each (marked with a star), so there are 8 points in every game. Whoever has more points at the end wins the game.' }),
    h('p', { text: 'Everyone gets 4 cards. The leader plays any card, then the others play one card each, any card they like.' }),
    h('p', { text: 'A card of the same rank as the first card cuts, and so does any 7. The suits don\'t matter. The last player who cut takes the trick. If nobody cut, the leader takes it.' }),
    h('p', { text: 'When everyone has played and an opponent holds the trick, the leader may go on: play another card that cuts, and everyone plays one more card. Or let it go.' }),
    h('p', { text: 'After the trick, everyone draws back up to 4 cards. The player who took it leads the next one. When the deck is empty, play goes on until all the cards are gone.' }),
    h('p', { text: 'With 3 players, the 8 of spades and the 8 of clubs stay out, and the other two eights cut like sevens. With 4 players, partners sit opposite each other and share their points.' }),
    h('p', { text: 'A draw (for example 4 to 4) scores nothing. The first to win the chosen number of games wins the match.' }));
}

