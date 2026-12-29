// helper for the card table tests: opens real tables with their own message server
const { chromium } = require('playwright'), S = process.env.S, server = require(S + '/mq/tb.js'), sleep = ms => new Promise(r => setTimeout(r, ms));
let base = 10000 + process.pid % 220 * 100; // below the ports that the system hands out itself
 const errs = [];
const HOOK = o => { if (o.fast) { const F = o.fast, st = window.setTimeout, si = window.setInterval, d = Date.now, t0 = d(); window.setTimeout = (f, ms = 0, ...a) => st(f, ms / F, ...a); window.setInterval = (f, ms = 0, ...a) => si(f, Math.max(20, ms / F), ...a); Date.now = () => Math.round(t0 + (d() - t0) * F); }
  window.__WIZ_BROKERS = o.brokers; Object.defineProperty(navigator, 'wakeLock', { value: { request: async () => { const l = new EventTarget(); l.release = async () => l.dispatchEvent(new Event('release')); return l; } } });
  if (o.theme) localStorage.setItem('vg-theme', o.theme);
  if (o.app) { window.__WIZ_LOCAL = { app: true, port: 8080, addresses: [] }; localStorage.setItem('wizard-mode', '"online"'); window.VGApp = { version: () => '1.999', setDark() {}, update() {}, screen(x) { window.__app = x; }, turn(x) { (window.__turns = window.__turns || []).push(x); } }; } };
const NAMES = ['V', 'G', 'role', 'lostHost', 'pending', 'myToken', 'broadcast', 'cardEl', 'render', 'act', 'legal', 'isLegal', 'land', 'legalMoves', 'botChoose', 'sel', 'aim', 'chat', 'botBid', 'botPlay', 'botTrump', 'botMove', 'botCard', 'seatOfColor', 'applyAction', 'render'];
async function browser(o = {}) { return chromium.launch({ args: ['--window-size=1600,1500', '--disable-features=LocalNetworkAccessChecks,PrivateNetworkAccessChecks,BlockInsecurePrivateNetworkRequests'], ...o }); }
function table(b, name = 'x') {
  const port = base; base += 10; const s1 = server(port), s2 = server(port + 5), url = [`ws://127.0.0.1:${port}`, `ws://127.0.0.1:${port + 5}`], T = 'T' + port;
  const ctx = async (c = {}) => { const x = await b.newContext({ viewport: c.size || { width: 760, height: 360 }, deviceScaleFactor: c.dpr || 1, hasTouch: c.touch !== false, isMobile: !!c.mobile, serviceWorkers: 'block' }); await x.addInitScript(HOOK, { brokers: url, app: c.app, theme: c.theme, fast: c.fast });
    await x.route(/\/(oracle|escoba|septica|schafkopf|poker|chess)\.html/, async r => { const q = await r.fetch(); let t = await q.text(); t = t.replace(/let V = null; /, `for (const [k, f] of Object.entries({ ${NAMES.map(n => `${n}: () => ${n}`).join(', ')} })) Object.defineProperty(window, k, { get: () => { try { return f(); } catch { return undefined; } }, configurable: true });\nlet V = null; `); await r.fulfill({ response: q, body: t }); }); return x; };
  const page = async (who, { port: v = 8766, game = 'oracle', how = 'join', ...c } = {}) => { const x = c.ctx || await ctx(c), p = await x.newPage(); p.setDefaultTimeout(12000); p.on('pageerror', e => errs.push(name + ' ' + who + ' ' + e.message.slice(0, 300) + ' ' + (e.stack || '').split('\n')[1])); p.on('console', m => { if (m.type() === 'error' && !/WebSocket|Failed to load/.test(m.text())) errs.push(name + ' ' + who + ' console: ' + m.text().slice(0, 200)); }); p.on('dialog', d => d.accept());
    await p.goto(`http://127.0.0.1:${v}/${game}.html`); await p.fill('#name', who); await p.fill('#table', T); await p.locator('button', { hasText: how === 'create' ? /create/i : /join/i }).first().click(); await p.waitForFunction(() => V, null, { polling: 50 }); return p; };
  return { T, ctx, page, close: () => { s1.close(); s2.close(); } };
}
const until = async (p, f, a, ms = 12000) => { const t = Date.now(); try { await p.waitForFunction(f, a, { timeout: ms, polling: 50 }); return (Date.now() - t) / 1000 || .001; } catch { return null; } };
const start = async (A, bots = 1) => { for (let i = 0; i < bots; i++) { await A.click('text=Add a computer player'); await sleep(150); } await A.click('text=Start game'); await until(A, () => V.phase !== 'lobby'); };
module.exports = { S, browser, table, until, start, sleep, errs, NAMES };
