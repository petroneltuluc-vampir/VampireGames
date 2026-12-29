from conv import *
s = common('escoba.html', 'Escoba', '.3')
s = swap(s, "let pendingCard = null, picked = []; // the card you just played, and the table cards you picked to take with it", "let picked = [], pickedFor = ''; // the table cards you want to take with the card of yours that has popped up")
s = swap(s, """  if (!isMyTurn(V) || (pendingCard && !(V.myHand || []).includes(pendingCard))) { pendingCard = null; picked = []; }
  picked = picked.filter(x => (V.table || []).includes(x));
""", "")
s = cut(s, "function renderGame() {", "function scorePanel() {", r'''// The table lies on its side (land.js): the players and the open cards on the left, your cards on the right.
// Tap a card of yours and it pops up. If it can make 15, tap the open cards you want to take with it. Then Play.
function renderGame() {
  const n = V.seats.length, me = V.me, off = pending || lostHost, ended = V.phase !== 'play', myTurn = isMyTurn(V) && !off, mine = me >= 0 ? sideOfV(me) : -1, hand = V.myHand || [];
  let c = land.picked(); if (!hand.includes(c)) c = isMyTurn(V) && hand.length === 1 ? hand[0] : null;
  const ways = c && !ended ? captures(V.table, c) : [], key = c + '|' + V.table.join();
  if (pickedFor !== key) { pickedFor = key; picked = ways.length === 1 ? ways[0].slice() : []; } // only one way to take cards: they are chosen for you
  const done = ways.some(w => w.length === picked.length && picked.every(x => w.includes(x))), can = x => ways.some(w => w.includes(x)), nxt = ended ? null : (V.turn + 1) % n, last = ended && V.history[V.history.length - 1];
  const tapOpen = x => c ? can(x) ? () => { picked = picked.includes(x) ? picked.filter(y => y !== x) : ways.some(w => w.includes(x) && picked.every(y => w.includes(y))) ? [...picked, x] : [x]; render(); } : null
    : myTurn ? () => toast('First tap one of your own cards.') : null;
  land.show({
    ...status(c, ways, done), turn: ended ? null : V.turn, key: V.code + ':' + V.round, look: 'plain small',
    side: mine < 0 ? null : [land.chip('Taken', V.capturedCounts[mine]), land.chip(V.escobas[mine] === 1 ? 'Escoba' : 'Escobas', V.escobas[mine])],
    bid: lastMove(),
    left: land.seats({ n, me, row: true,
      seat: i => { const s = V.seats[i], turn = !ended && V.turn === i, side = sideOfV(i);
        return { name: nameOf(i), turn, dealer: i === V.dealer, off: !s.online && !s.autoplay, cpu: s.bot ? 'CPU' : s.autoplay ? 'auto' : null, badge: V.teams ? 'AB'[side] : null, tag: turn ? 'Playing' : i === nxt ? 'Next' : null,
          meta: !s.online && !s.autoplay ? 'Away' : `Taken ${V.capturedCounts[side]} · ${V.escobas[side]} esc.` }; },
      mid: V.table.length ? land.pile(V.table.map(x => cardEl(x, { onclick: tapOpen(x), state: picked.includes(x) ? 'took' : !ways.length ? '' : can(x) ? 'can' : 'dim' }))) : ended ? null : h('span', { text: 'The table is empty' }),
      corner: land.corner(null, V.deckCount ? cardEl('X') : null, `${V.deckCount} left`, 'Deck empty') }),
    cards: me < 0 ? [] : orderedHand().map(x => ({ c: x, make: () => cardEl(x) })), pick: 'one', only: myTurn, picked: () => render(), mid: ended ? handResult(last, 'result') : hand.length ? null : h('p', { class: 'sub', text: 'Waiting for the next cards.' }),
    play: ended ? () => V.phase === 'roundEnd' ? { text: `Deal hand ${V.round + 1}`, off: off || me < 0, go: () => act({ t: 'next' }) } : role === 'host' ? { text: 'Back to the lobby', off, go: () => act({ t: 'end' }) } : null
      : me < 0 ? null : x => { if (!x) return null;
        const go = take => () => act({ t: 'play', c: x, take }), k = picked.length;
        if (!ways.length) return { text: 'Play', name: 'stays on the table', off: !myTurn, go: go([]) };
        return [{ text: 'Play', name: !done ? 'tap the cards to take' : k === V.table.length ? 'takes all: escoba!' : `takes ${k} card${k > 1 ? 's' : ''}`, off: !myTurn || !done, go: go(picked.slice()) },
          V.mustTake ? null : { text: 'Leave it', name: 'on the table', second: true, off: !myTurn, go: go([]) }]; },
    sort: () => { handOrder = sortHand(V.myHand); render(); }, moved: o => { handOrder = o; },
    board: scorePanel(), info: land.about(['Hand', V.round], ['Deck', `${V.deckCount} left`], ['To win', `${V.target} points`]),
  });
}
function status(c, ways, done) {
  if (V.phase === 'play') {
    if (V.turn !== V.me) return { say: `Waiting for ${nameOf(V.turn)} to play.` };
    if (!c) return { mine: true, say: 'Your turn. Tap a card, then Play.' };
    if (!ways.length) return { mine: true, say: 'This card can\'t make 15. It stays on the table.' };
    const sum = picked.reduce((a, x) => a + valueOf(x), 0) + valueOf(c);
    return { mine: true, say: done ? 'That makes 15.' : picked.length ? `That makes ${sum}. Tap ${15 - sum} more on the table.` : `Tap open cards that make ${15 - valueOf(c)}.` };
  }
  if (V.phase === 'over') { const top = Math.max(...V.scores), name = sideName(V.scores.indexOf(top)); return { mine: true, say: `Game over. ${name} ${V.teams || name === 'You' ? 'win' : 'wins'} with ${top} points.` }; }
  const l = V.lastTable; return { say: `Hand ${V.round} is over.` + (l ? ` ${nameOf(l.by)} took the last ${l.cards.length === 1 ? 'card' : l.cards.length + ' cards'} on the table.` : '') };
}
function lastMove() { // the last move, with small cards
  const m = V.lastMove; if (!m || V.phase !== 'play') return null;
  const esc = m.deal > 1 ? 'Two escobas!' : m.deal || m.escoba ? '¡Escoba!' : null, small = m.take.map(x => cardEl(x, { small: true }));
  return h('div', { class: 'lmove' + (m.take.length > 4 ? ' many' : '') }, h('b', { text: nameOf(m.by) }), m.deal ? 'took the first cards' : cardEl(m.c, { small: true }), m.deal ? null : small.length ? 'took' : 'stays on the table', small.length ? h('span', { class: 'lcards' }, small) : null, esc ? h('strong', { text: esc }) : null);
}
function handResult(last, cls = '') { // what every side got for the finished hand
  const S = V.scores.length, plus = (k, s) => last.win[k] === s ? ' +1' : '', rows = [['Escobas', s => last.escobas[s] ? `+${last.escobas[s]}` : '0'], ['Most cards', s => `${last.cards[s]}${plus('cards', s)}`], ['Most oros', s => `${last.oros[s]}${plus('oros', s)}`],
    ['7 de oros', s => last.win.velo === s ? '+1' : ''], ['Most sevens', s => `${last.sevens[s]}${plus('sevens', s)}`]], line = (label, f, k) => h('tr', { class: k }, h('td', { style: 'text-align:left', text: label }), Array.from({ length: S }, (_, s) => h('td', { text: f(s) })));
  return h('table', { class: 'sheet ' + cls }, h('thead', null, h('tr', null, h('th', { text: `Hand ${last.round}` }), Array.from({ length: S }, (_, s) => h('th', { text: sideName(s) })))),
    h('tbody', null, rows.map(([l, f]) => line(l, f)), line('Points', s => '+' + last.pts[s], 'total')));
}
''')
a = s.index("  if (last && V.phase !== 'play') {\n    const t = h('table', { class: 'sheet' });"); b = s.index("  const t2 = h('table', { class: 'sheet' });", a)
s = s[:a] + "  if (last && V.phase !== 'play') sec.append(h('div', { class: 'scroll' }, handResult(last)));\n" + s[b:]
save('escoba.html', s)
