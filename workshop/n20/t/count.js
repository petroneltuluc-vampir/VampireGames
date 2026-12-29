// Plays many first rounds with the game's own code (rules, computer players) and counts how often everyone hits the bid.
// node count.js oracle.html [rounds]
const fs = require('fs'), f = process.argv[2], N = +(process.argv[3] || 4000), src = fs.readFileSync(f, 'utf8');
const cut = (a, b) => { const i = src.indexOf(a), j = src.indexOf(b, i); if (i < 0 || j < 0) throw Error('not found: ' + a); return src.slice(i, j); };
const body = name => { const i = src.indexOf('function ' + name + '('); let d = 0, j = src.indexOf('{', i); for (;; j++) { if (src[j] === '{') d++; else if (src[j] === '}' && !--d) return src.slice(i, j + 1); } };
const js = src.slice(src.indexOf('const SUITS'), src.indexOf('const isAuto')) + '\n' + body('dealRound');
const need = `const rnd = n => Math.floor(Math.random() * n);`;
let api; try { api = Function(`${/const rnd\b|function rnd\b/.test(js) ? '' : need} ${js}; return { forbiddenBid, botBid, botPlay, botTrump, trickWinner, isLegal, dealRound, isBlind };`)(); } catch (e) { console.log('cannot load', e.message); process.exit(1); }
const deltas = g => g.bids.map((b, i) => b === g.won[i] ? 1 : 0), out = [];
for (const n of [3, 4, 5, 6]) { let all = 0, zero = 0, stuck = 0, cases = { others0: 0, others1: 0, more: 0 }, allIn = { others0: 0, others1: 0, more: 0 };
  for (let k = 0; k < N; k++) { const g = { seats: Array.from({ length: n }, () => ({ bot: true })), round: 1, maxRounds: Math.floor(60 / n), dealer: k % n, scores: Array(n).fill(0), history: [] }; api.dealRound(g);
    if (g.phase === 'trump') { g.trump = api.botTrump(g, g.dealer); g.phase = 'bid'; g.turn = (g.dealer + 1) % n; }
    let kind; for (let i = 1; i <= n; i++) { const p = (g.dealer + i) % n, b = api.botBid(g, p); if (i === n) { const s = g.bids.reduce((a, x) => a + (x || 0), 0); kind = s === 0 ? 'others0' : s === 1 ? 'others1' : 'more'; cases[kind]++; if (b === api.forbiddenBid(g.bids, 1)) stuck++; } g.bids[p] = b; }
    const trick = Array.from({ length: n }, (_, i) => { const p = (g.dealer + 1 + i) % n; return { p, c: g.hands[p][0] }; }), w = api.trickWinner(trick, g.trump); g.won[w]++;
    const ok = deltas(g).reduce((a, b) => a + b, 0); if (ok === n) { all++; allIn[kind]++; } if (g.bids.every(b => !b)) zero++; }
  out.push(`${n} players: everyone wins ${(all / N * 100).toFixed(1)} % (others all bid 0: ${allIn.others0} of ${cases.others0}, others together 1: ${allIn.others1} of ${cases.others1}, more: ${allIn.more} of ${cases.more}); all bids 0: ${(zero / N * 100).toFixed(1)} %; wrong bids ${stuck}`); }
console.log(out.join('\n'));
