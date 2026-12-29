from conv import *
import re
s = common('schafkopf.html', 'Schafkopf', '.27', keep=r'^\.bidsay')
# the old styles that only the old table used
s = re.sub(r"\n/\* small phones: everything a bit tighter[\s\S]*?\n\}\n", "\n", s, 1)
s = re.sub(r"\n\.handbar [^\n]*", "", s); s = re.sub(r"\n\.(bidarea|bidrow|bidbtn)[^\n]*", "", s); s = re.sub(r"\n#toast\{bottom:auto[^\n]*", "", s)
s = swap(s, ".card .tchip{position:absolute;left:calc(var(--w)*.045);bottom:calc(var(--w)*.07);", ".card .tchip{position:absolute;left:calc(var(--w)*.045);top:calc(var(--w)*.41);")
s = swap(s, ".bidsay{background:var(--felt);", ".bidsay{font-size:var(--t);background:var(--felt);")
a = s.index("let pick = null, pickKey = '';"); b = s.index("function whyNot(c) {")
s = s[:a] + r'''let pick = null, pickKey = ''; // the game you are about to announce
// The table lies on its side (land.js): the players, the trick and the game that is played on the left, the announcing and your cards on the right.
function renderGame() {
  const me = V.me, off = pending || lostHost, ended = V.phase === 'roundEnd' || V.phase === 'over', bidding = V.phase === 'bid', live = !ended, myTurn = isMyTurn(V) && !off, k = V.code + ':' + V.round + ':' + V.bids.join();
  if (pickKey !== k || !bidding) { pickKey = k; pick = null; }
  const old = !V.trick.length && V.lastTrick && (Date.now() < holdUntil || ended), trick = V.trick.length ? V.trick : old ? V.lastTrick.cards : [], wi = trick.length ? winIndex(trick, V.ctr) : -1; // the finished trick stays a moment
  const o = orderOf(shownGame()), ok = V.phase === 'play' && isMyTurn(V) ? legal(V.myHand, V.trick, V.ctr, V.searched) : null, c = V.ctr || V.high, last = ended && V.history[V.history.length - 1], SAY = { pass: 'Pass', ruf: 'I play!', wenz: 'Wenz!', geier: 'Geier!', solo: 'Solo!' };
  land.show({
    ...status(old), turn: live ? V.turn : null, key: V.code + ':' + V.round,
    side: bidding ? V.turn === me ? [h('button', { type: 'button', disabled: off, onclick: () => act({ t: 'pass' }), text: 'Pass' }), h('button', { type: 'button', class: 'primary accept', disabled: off || !pick, onclick: () => { const b = pick; pick = null; act({ t: 'bid', type: b.type, suit: b.suit }); }, text: 'Accept' })] : null
      : ended || me < 0 ? null : [V.trick.length ? land.chip('In trick', pointsIn(V.trick.map(x => x.c))) : null, land.chip('Tricks', V.tricks[me])],
    bid: bidding ? V.turn === me && me >= 0 ? bidArea(!off) : null : ended ? null : [h('p', { class: 'sub', text: roleText() }), lastTrick(old)],
    left: land.seats({ n: 4, me,
      seat: i => { const s = V.seats[i], turn = live && V.turn === i;
        return { name: nameOf(i), turn, dealer: i === V.dealer, off: !s.online && !s.autoplay, cpu: s.bot ? 'CPU' : s.autoplay ? 'auto' : null, tag: turn ? bidding ? 'Thinking' : 'Playing' : null,
          meta: !s.online && !s.autoplay ? 'Away' : [`${V.tricks[i]} trick${V.tricks[i] === 1 ? '' : 's'}`, V.ctr && V.ctr.by === i ? h('span', { class: 'lbadge', text: 'Player' }) : V.ctr && V.ctr.type === 'ruf' && V.partner === i ? h('span', { class: 'lbadge', text: 'Partner' }) : null] }; },
      cards: i => bidding ? V.bids[i] ? [h('span', { class: 'bidsay' + (V.bids[i] === 'pass' ? '' : ' yes'), text: SAY[V.bids[i]] })] : null : trick.map((x, j) => x.p === i ? cardEl(x.c, { state: j === wi ? 'win' : '' }) : null).filter(Boolean),
      mid: bidding && !V.bids.some(Boolean) ? [V.redealt ? h('span', { text: 'Everyone passed: new cards' }) : null, h('span', { text: 'Who plays?' })] : !trick.length && V.phase === 'play' ? h('span', { text: V.turn === me ? 'You lead' : `${nameOf(V.turn)} leads` }) : null,
      corner: c ? land.corner(c.by >= 0 ? `${nameOf(c.by)} ${c.by === me ? 'play' : 'plays'}` : null, cardEl(c.type === 'ruf' || c.type === 'solo' ? c.suit + 14 : c.type === 'wenz' ? 'E11' : c.type === 'geier' ? 'E12' : 'H14'), h('span', { class: 'gm' }, c.suit ? pipEl(c.suit) : null, gameName(c)), null, false, trumpWord(c)) : null }),
    cards: me < 0 ? [] : orderedHand().map(x => ({ c: x, sig: o.cls[x] === 'T' ? 'T' : '', note: o.cls[x] === 'T' ? ', trump' : '', no: !off && ok && !ok.includes(x), make: () => { const e = cardEl(x); if (o.cls[x] === 'T') e.append(h('span', { class: 'tchip', text: 'T' })); return e; } })),
    pick: 'one', only: myTurn && !bidding, mid: ended ? result(last) : null,
    play: ended ? () => V.phase === 'roundEnd' ? { text: `Deal game ${V.round + 1}`, off: off || me < 0, go: () => act({ t: 'next' }) } : role === 'host' ? { text: 'Back to the lobby', off, go: () => act({ t: 'end' }) } : null
      : bidding || me < 0 ? null : x => !x ? null : ok && !off && !ok.includes(x) ? { note: whyNot(x) } : { text: 'Play', name: cardWord(x), off: !myTurn, go: () => act({ t: 'play', c: x }) },
    sort: () => { handOrder = sortHand(V.myHand, shownGame()); render(); }, moved: l => { handOrder = l; },
    board: [land.points(V.scores.map((x, i) => ({ name: nameOf(i), value: signed(x), first: x > 0 && x === Math.max(...V.scores) }))), ended ? resultPanel() : null, scorePanel()],
    info: land.about(['Game', `${V.round} of ${V.target}`], [c && c.by >= 0 ? `${nameOf(c.by)} ${c.by === me ? 'play' : 'plays'}` : 'Announced', c ? h('span', { class: 'gm' }, c.suit ? pipEl(c.suit) : null, gameName(c)) : 'Nothing yet']),
  });
}
const cardWord = c => `${SUITNAME[suitOf(c)]} ${{ 11: 'Unter', 12: 'Ober', 13: 'king', 14: 'ace' }[rankOf(c)] || rankOf(c)}`;
const trumpWord = c => 'Trump: ' + (c.type === 'wenz' ? 'Unter' : c.type === 'geier' ? 'Ober' : SUITNAME[c.type === 'solo' ? c.suit : 'H']);
function lastTrick(old) {
  const m = V.lastTrick; if (!m || old) return null;
  return h('div', { class: 'lmove' }, h('b', { text: nameOf(m.by) }), 'took', h('span', { class: 'lcards' }, m.cards.map((x, i) => cardEl(x.c, { small: true, state: i === m.win ? 'win' : '' }))), h('strong', { text: `${m.pts} points` }));
}
function item(label, val) { return h('div', { class: 'item' }, h('span', { class: 'label', text: label }), val instanceof Node ? h('span', { class: 'val' }, val) : h('span', { class: 'val', text: val })); }

''' + s[b:]
s = cut(s, "function playCard(c) {", "const shownGame = ", "")
s = cut(s, "function handBar() {", "function roleText() {", "")
s = cut(s, "function bidArea(on) {", "const has = i =>", r'''function bidArea(on) {
  const g = { hands: { [V.me]: V.myHand }, high: V.high, geier: V.geier }, can = b => bidOk(g, V.me, b);
  const btn = (type, suit, kids, label) => { const b = { type, suit }, sel = !!pick && pick.type === type && pick.suit === suit; return h('button', { type: 'button', class: sel ? 'on' : '', 'aria-pressed': String(sel), 'aria-label': label, title: label, disabled: !on || !can(b), onclick: () => { pick = sel ? null : b; handOrder = sortHand(V.myHand, pick || V.high); render(); } }, kids); };
  const group = (label, kids) => h('div', { class: 'lgroup' }, h('span', { text: label }), h('div', null, kids));
  return h('div', { class: 'lgroups' }, V.high ? null : group('Call an ace', ['E', 'G', 'S'].map(s => btn('ruf', s, pipEl(s), `Play with the ${SUITNAME[s]} ace`))),
    can({ type: 'solo', suit: 'E' }) ? group('Solo', SUITS.map(s => btn('solo', s, pipEl(s), `${SUITNAME[s]} Solo`))) : null,
    group('Alone', ['wenz', V.geier ? 'geier' : null].filter(Boolean).filter(t => can({ type: t, suit: null })).map(t => btn(t, null, GAMENAME[t], GAMENAME[t]))));
}
''')
a = s.index("function statusLine() {"); b = s.index("function resultPanel() {")
s = s[:a] + r'''function status(old) {
  const mine = V.turn === V.me;
  if (V.phase === 'bid') {
    const hi = V.high ? `${nameOf(V.high.by)} ${V.high.by === V.me ? 'play' : 'plays'}: ${gameName(V.high)}. ` : '';
    return mine ? { mine, say: pick ? `${pick.type === 'ruf' ? 'With the ' : ''}${gameName(pick)}?` : hi + (V.high ? 'Higher?' : 'Do you want to play?') } : { say: `${hi}Waiting for ${nameOf(V.turn)}.` };
  }
  if (V.phase === 'play') {
    if (old) return { mine, say: `${nameOf(V.lastTrick.by)} took the trick: ${V.lastTrick.pts} points.` + (mine ? ' You lead.' : '') };
    if (!mine) return { say: `Waiting for ${nameOf(V.turn)} to play.` };
    if (!V.trick.length) return { mine, say: 'Your lead. Tap a card, then Play.' };
    const l = orderOf(V.ctr).cls[V.trick[0].c]; return { mine, say: `Your turn. ${l === 'T' ? 'Trump' : SUITNAME[l]} was led.` };
  }
  if (V.phase === 'roundEnd') return { say: headline(V.history[V.history.length - 1]) };
  const top = Math.max(...V.scores), w = V.scores.map((x, i) => x === top ? i : -1).filter(i => i >= 0);
  return { mine: true, say: `${w.map(nameOf).join(' and ')} ${w.length > 1 || w[0] === V.me ? 'win' : 'wins'} the match with ${signed(top)}!` };
}
// what the finished game counts, in words
function countWords(r) {
  if (r.type === 'ramsch') return `Points: ${r.all.map((x, i) => `${nameOf(i)} ${x}`).join(', ')}.${r.virgins ? ` ${r.virgins} without a trick: the price doubles${r.virgins > 1 ? ' each time' : ''}.` : ''}`;
  const parts = [r.type === 'ruf' ? 'Game 20' : `${GAMENAME[r.type]} 50`];
  if (r.schneider) parts.push('Schneider 10'); if (r.schwarz) parts.push('Schwarz 10'); if (r.run) parts.push(`${r.run} runners ${r.run * 10}`);
  return `${r.pts} points against ${120 - r.pts}. ${parts.join(' + ')}${parts.length > 1 ? ' = ' + r.value : ''}.${r.type === 'ruf' ? '' : ' The player settles with each of the three.'}`;
}
const result = r => [h('b', { class: 'gm' }, r.suit ? pipEl(r.suit) : null, r.type === 'ramsch' ? 'Ramsch' : gameName(r)), V.phase === 'over' ? h('p', { text: headline(r) }) : null, h('p', { class: 'sub', style: 'text-align:center', text: countWords(r) }), land.points(r.delta.map((d, i) => ({ name: nameOf(i), value: signed(d), first: d > 0 })))];
''' + s[b:]
a = s.index("function resultPanel() {"); b = s.index("function scorePanel() {")
s = s[:a] + r'''function resultPanel() {
  const r = V.history[V.history.length - 1];
  return h('section', { class: 'panel' }, h('h2', { text: r.type === 'ramsch' ? 'Ramsch' : gameName(r) }), h('p', { text: headline(r) }), h('p', { class: 'sub', text: countWords(r) }));
}
''' + s[b:]
save('schafkopf.html', s)
