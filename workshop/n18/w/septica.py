from conv import *
s = common('septica.html', 'Șeptică', '.27')
a = s.index("function renderGame() {"); b = s.index("function scorePanel() {")
s = s[:a] + r'''const listOr = a => a.length < 2 ? a[0] : a.slice(0, -1).join(', ') + ' or ' + a[a.length - 1], points = n => `${n} point${n === 1 ? '' : 's'}`;
// "a 9 or a 7": the cards that cut the trick on the table
function cutWords() { const r = [rankOf(V.trick[0].c), 7]; if (V.seats.length === 3) r.push(8); return listOr([...new Set(r)].map(x => RANKWORD[x])); }
const holderNow = () => V.trick[winIndex(V.trick, V.seats.length)].p;
// The table lies on its side (land.js): the players and the trick on the left, your cards on the right.
// Each player's cards of the trick lie in front of them, the one that takes it is marked.
function renderGame() {
  const n = V.seats.length, me = V.me, off = pending || lostHost, ended = V.phase !== 'play', myTurn = isMyTurn(V) && !off, mine = me >= 0 ? sideOfV(me) : -1;
  const old = !V.trick.length && V.lastTrick && (Date.now() < holdUntil || ended), trick = V.trick.length ? V.trick : old ? V.lastTrick.cards : [], wi = trick.length ? winIndex(trick, n) : -1; // the finished trick stays a moment
  const cut = c => V.trick.length > 0 && cuts(c, V.trick[0].c, n), nxt = !ended && !V.decide && (V.trick.length + 1) % n ? (V.turn + 1) % n : null, pts = pointsIn(trick.map(x => x.c)), last = ended && V.history[V.history.length - 1];
  land.show({
    ...status(old), turn: ended ? null : V.turn, key: V.code + ':' + V.round, look: 'small',
    side: ended ? null : [trick.length ? land.chip('In trick', pts) : null, mine < 0 ? null : land.chip(V.teams ? 'Your team' : 'You have', V.points[mine])],
    bid: lastTrick(old),
    left: [...land.seats({ n, me,
      seat: i => { const s = V.seats[i], turn = !ended && V.turn === i, side = sideOfV(i);
        return { name: nameOf(i), turn, dealer: i === V.dealer, off: !s.online && !s.autoplay, cpu: s.bot ? 'CPU' : s.autoplay ? 'auto' : null, badge: V.teams ? 'AB'[side] : null, tag: turn ? V.decide ? 'Goes on?' : 'Playing' : i === nxt ? 'Next' : null,
          meta: !s.online && !s.autoplay ? 'Away' : `${V.handCounts[i]} card${V.handCounts[i] === 1 ? '' : 's'} · ${V.points[side]} pts` }; },
      cards: i => trick.map((x, k) => x.p === i ? cardEl(x.c, { state: k === wi ? 'win' : '' }) : null).filter(Boolean),
      mid: !trick.length && !ended ? h('span', { text: V.turn === me ? 'You lead' : `${nameOf(V.turn)} leads` }) : null,
      corner: ended ? null : land.corner('What cuts', null, V.trick.length ? cutWords().replace(/\ban? /g, '') : n === 3 ? '7 or 8' : '7') }),
      land.corner(null, V.deckCount ? cardEl('X') : null, `${V.deckCount} left`, 'Deck empty', true)],
    cards: me < 0 ? [] : orderedHand().map(c => ({ c, make: () => cardEl(c), no: myTurn && V.decide && !cut(c), open: myTurn && cut(c) })), pick: 'one', only: myTurn && !V.decide,
    mid: ended ? [h('p', { class: 'sub', text: `Points in game ${last.round}` }), land.points(last.pts.map((x, i) => ({ name: sideName(i), value: x, first: i === last.win })))] : null,
    play: ended ? () => V.phase === 'roundEnd' ? { text: `Deal game ${V.round + 1}`, off: off || me < 0, go: () => act({ t: 'next' }) } : role === 'host' ? { text: 'Back to the lobby', off, go: () => act({ t: 'end' }) } : null
      : me < 0 ? null : c => {
        const stop = V.decide && V.turn === me ? { text: 'Let it go', name: `${nameOf(holderNow())} takes it`, second: !!c, off, go: () => act({ t: 'stop' }) } : null;
        if (!c) return stop;
        if (stop && !cut(c)) return [{ note: `You need ${cutWords()} to go on.` }, stop];
        return [{ text: stop ? 'Go on' : 'Play', name: cardWord(c) + (cut(c) ? ', cuts' : ''), off: !myTurn, go: () => act({ t: 'play', c }) }, stop]; },
    sort: () => { handOrder = sortHand(V.myHand); render(); }, moved: o => { handOrder = o; },
    board: [land.points(V.scores.map((x, i) => ({ name: sideName(i), value: x, sub: x === 1 ? 'game won' : 'games won', first: x > 0 && x === Math.max(...V.scores) }))), scorePanel()],
    info: land.about(['Game', V.round], ['To win', `${V.target} game${V.target === 1 ? '' : 's'}`], ['Deck', `${V.deckCount} left`]),
  });
}
const cardWord = c => `${{ 11: 'Jack', 12: 'Queen', 13: 'King', 14: 'Ace' }[rankOf(c)] || rankOf(c)} of ${SUITNAME[suitOf(c)]}`;
function lastTrick(old) {
  const m = V.lastTrick; if (!m || old || V.phase !== 'play') return null;
  return h('div', { class: 'lmove' + (m.cards.length > 4 ? ' many' : '') }, h('b', { text: nameOf(m.by) }), 'took', h('span', { class: 'lcards' }, m.cards.map((x, i) => cardEl(x.c, { small: true, state: i === m.win ? 'win' : '' }))), m.pts ? h('strong', { text: points(m.pts) }) : 'no points');
}
function status(old) {
  if (V.phase === 'play') {
    const mine = V.turn === V.me;
    if (old) return { mine, say: `${nameOf(V.lastTrick.by)} took the trick${V.lastTrick.pts ? ` with ${points(V.lastTrick.pts)}` : ''}.` + (mine ? ' You lead.' : '') };
    if (V.decide) return mine ? { mine, say: `${nameOf(holderNow())} cut. Go on, or let it go?` } : { say: `${nameOf(V.turn)} can go on or let it go.` };
    return mine ? { mine, say: V.trick.length ? 'Your turn. Tap a card, then Play.' : 'Your lead. Play any card.' } : { say: `Waiting for ${nameOf(V.turn)} to play.` };
  }
  const r = V.history[V.history.length - 1];
  if (V.phase === 'over') { const top = Math.max(...V.scores), name = sideName(V.scores.indexOf(top)); return { mine: true, say: `${name} ${V.teams || name === 'You' ? 'win' : 'wins'} the match with ${top} game${top === 1 ? '' : 's'}!` }; }
  if (r.win < 0) return { say: `Game ${V.round} is a draw. Nobody scores.` };
  const name = sideName(r.win); return { say: `${name} ${V.teams || name === 'You' ? 'win' : 'wins'} game ${V.round}, ${r.pts[r.win]} to ${r.pts.filter((_, i) => i !== r.win).join(' and ')}.` };
}
''' + s[b:]
save('septica.html', s)
