// the states in which the games are measured
const click = (p, s) => p.evaluate(s => document.querySelector(s).click(), s), byText = (p, re) => p.evaluate(re => { const b = [...document.querySelectorAll('button')].find(b => b.offsetParent && new RegExp(re, 'i').test(b.textContent)); if (!b) throw new Error('no button ' + re + ' in ' + [...document.querySelectorAll('button')].filter(b => b.offsetParent).map(b => b.textContent.trim().slice(0, 25)).join('|')); b.click(); }, re);
const vReady = p => p.waitForFunction(() => window.__VAMP && !document.getElementById('bStart').disabled, null, { timeout: 60000 });
const vStory = o => ({ 'vampire-story': JSON.stringify({ ver: 3, max: 9, h8: 1, n: 7, s: 0, t: { e: 0, v: 0, z: 0, h: 0, b: 0, q: 0, c: [] }, c: [], blood: 0, up: { w: 0, h: 0, d: 0, l: 0 }, rec: 0, ilka: 'spared', mira: 'spared', ends: [], e: 90, ...o }), 'vampire-gfxLevel': '1' });
const vPlay = async p => { await vReady(p); await p.evaluate(() => { const V = __VAMP; document.getElementById('bStart').click(); }); await p.waitForFunction(() => __VAMP.G.mode === 'play', null, { timeout: 60000 }); await p.evaluate(() => { __VAMP.G.me.safe = 1e9; }); };
const card = file => ({ url: file, ls: {}, go: async p => { await p.waitForTimeout(500); } });
const cardGame = (file, bots = 3) => ({ url: file, go: async p => { await p.fill('#name', 'Ann'); await p.fill('#table', 'Test' + Math.floor(Math.random() * 1e6)); await byText(p, 'Create a new table'); await p.waitForTimeout(900); } });
const cardPlay = file => ({ url: file, settle: 9000, go: async p => { await cardGame(file).go(p); for (let i = 0; i < 3; i++) { await byText(p, 'computer|bot').catch(() => {}); await p.waitForTimeout(250); } await byText(p, '^start|deal|begin').catch(e => console.log('   ', e.message.slice(0, 160))); } });
const race = async p => { await p.waitForTimeout(2000); await click(p, '#bStart'); await p.waitForTimeout(400); if (await p.evaluate(() => !document.getElementById('garage').classList.contains('hide'))) await click(p, '#gDone'); };
module.exports = {
  'start page': card('index.html'), 'cards page': card('cards.html'), 'score boards': card('scores.html'),
  'oracle entry': card('oracle.html'), 'oracle lobby': cardGame('oracle.html'), 'oracle play': cardPlay('oracle.html'), 'chess lobby': cardGame('chess.html'), 'chess play': cardPlay('chess.html'), 'poker play': cardPlay('poker.html'), 'escoba play': cardPlay('escoba.html'), 'septica play': cardPlay('septica.html'), 'schafkopf play': cardPlay('schafkopf.html'),
  'vampire menu': { url: 'vampire.html#test', go: vReady, settle: 4000, ls: vStory() },
  'vampire hideout': { url: 'vampire.html#test', settle: 4000, ls: vStory(), go: async p => { await vReady(p); await byText(p, 'story|continue|hideout|night').catch(e => console.log('   ', e.message.slice(0, 200))); } },
  'vampire story card': { url: 'vampire.html#test', settle: 3000, ls: vStory(), go: async p => { await vReady(p); await p.evaluate(() => __VAMP.storyGo()); await p.waitForFunction(() => __VAMP.G.mode === 'talk' && !document.querySelector('#tBtns button').disabled, null, { timeout: 60000 }); } },
  'vampire play city': { url: 'vampire.html#test', ls: vStory(), go: vPlay },
  'vampire play city comic': { url: 'vampire.html#test', ls: { ...vStory(), 'vampire-style': '"comic"' }, go: vPlay },
  'vampire play house': { url: 'vampire.html#test', ls: vStory(), go: async p => { await vReady(p); await p.evaluate(() => __VAMP.storyGo()); await p.waitForFunction(() => __VAMP.G.mode === 'talk' && !document.querySelector('#tBtns button').disabled, null, { timeout: 60000 }); await p.evaluate(() => document.querySelector('#tBtns button').click()); await p.waitForFunction(() => __VAMP.G.mode === 'play', null, { timeout: 60000 }); } },
  'vampire pause': { url: 'vampire.html#test', ls: vStory(), go: async p => { await vPlay(p); await p.waitForTimeout(1500); await click(p, '#bPause'); } },
  'vampire over': { url: 'vampire.html#test', ls: vStory(), settle: 3500, go: async p => { await vPlay(p); await p.waitForTimeout(1500); await click(p, '#bPause'); await p.waitForTimeout(300); await click(p, '#bQuit'); } },
  'racing menu first 10 s': { url: 'flight.html', wide: 1, settle: 1500, go: async p => { await p.waitForTimeout(500); } },
  'racing menu later': { url: 'flight.html', wide: 1, settle: 26000, go: async p => { await p.waitForTimeout(500); } },
  'racing garage': { url: 'flight.html', wide: 1, settle: 4000, go: async p => { await p.waitForTimeout(1500); await click(p, '#bStart'); } },
  'racing room entry': { url: 'flight.html', wide: 1, settle: 4000, go: async p => { await p.waitForTimeout(1500); await click(p, '#bRoom'); } },
  'racing play': { url: 'flight.html', wide: 1, settle: 7000, go: race },
  'racing play high': { url: 'flight.html', wide: 1, settle: 7000, ls: { 'flight-gfx': '"high"' }, go: race },
  'racing pause': { url: 'flight.html', wide: 1, settle: 2500, go: async p => { await race(p); await p.waitForTimeout(6000); await click(p, '#bPause'); } },
};
