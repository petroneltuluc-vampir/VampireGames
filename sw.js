// Keeps the games' files on the phone: every file is loaded once, then the games open quickly and without the internet.
// files.json names every file with a fingerprint of its contents. A file is loaded again only when its fingerprint has changed,
// so after every change of a file run tools/files.py, which writes files.json.
// The page itself is always asked for first when there is a connection, so updates arrive straight away.
// A game's files are loaded when that game is opened, not before: store.js in the page sends the names of its lists.
const STORE = 'vg-files', ROOT = self.registration.scope, LIST = 'files.json', NONE = { lists: {}, files: {} };
const full = n => new URL(n, ROOT).href, nameOf = url => { const u = url.split(/[?#]/)[0]; return u.startsWith(ROOT) ? u.slice(ROOT.length) || 'index.html' : null; };
const kept = async n => (await caches.open(STORE)).match(full(n)), markOf = r => r ? r.headers.get('x-mark') : null;
const print = async buf => [...new Uint8Array(await crypto.subtle.digest('SHA-256', buf))].slice(0, 5).map(b => b.toString(16).padStart(2, '0')).join('');
let list = null; // what belongs to the games right now
let asIs = false; // no connection, or hardly any: the page came from the store, so its files do too

async function ask(name, cache, ms) { // ms: how long to wait for the beginning of an answer (0: as long as it takes)
  const a = new AbortController(), t = ms ? setTimeout(() => a.abort(), ms) : 0;
  try { return await fetch(full(name), { cache, credentials: 'same-origin', signal: a.signal }); } finally { clearTimeout(t); }
}
async function keep(name, r) { // the copy says which contents it has; gives back the fingerprint
  const copy = r.clone(), type = copy.headers.get('content-type'), buf = await copy.arrayBuffer(), mark = await print(buf);
  if (markOf(await kept(name)) !== mark) await (await caches.open(STORE)).put(full(name), new Response(buf, { headers: { 'x-mark': mark, ...(type && { 'content-type': type }) } }));
  return mark;
}
async function oldList() { const r = await kept(LIST); return r ? r.json() : NONE; }
async function newList(ms, sure) { // sure: not a copy that is on its way somewhere
  try {
    const r = await ask(sure ? LIST + '?fresh=' + Date.now() : LIST, sure ? 'no-store' : 'no-cache', ms);
    if (r.ok) { const L = await r.clone().json(); await keep(LIST, r); return L; }
  } catch (x) {}
  return oldList();
}
const coming = new Map(); // one request for a file, however many ask for it
function load(name, cache, ms) {
  let p = coming.get(name);
  if (!p) {
    p = ask(name, cache, ms).then(r => ({ r, done: r.ok ? keep(name, r) : Promise.resolve() })); coming.set(name, p);
    p.then(x => x.done).catch(() => {}).then(() => coming.delete(name));
  }
  return p;
}

async function page(e, name) {
  const mine = await kept(name), ms = mine ? 5000 : 0, L = newList(ms);
  try {
    const r = await ask(name, 'no-cache', ms); if (r.status >= 500 && mine) throw r;
    list = L; asIs = false;
    // page and list come from the same moment? If not, the list is asked for once more
    if (r.ok) e.waitUntil(Promise.all([keep(name, r), L]).then(([mark, l]) => { if (l.files[name] && l.files[name] !== mark) return list = newList(0, true); }).catch(() => {}));
    return r;
  } catch (x) { asIs = true; list ||= oldList(); return mine || await kept('index.html') || Response.error(); }
}
async function file(e, name) {
  const mark = (await (list ||= oldList())).files[name], mine = await kept(name);
  if (mine && (asIs || markOf(mine) === mark)) return mine;
  if (!mark) return fetch(e.request).catch(x => { if (mine) return mine; throw x; }); // nothing that belongs to the games
  try {
    const { r, done } = await load(name, 'no-cache', mine ? 8000 : 0); if (!r.ok && mine) return mine;
    e.waitUntil(done.catch(() => {})); return r.clone();
  } catch (x) { if (mine) return mine; throw x; }
}
async function fill(lists, look) { // loads what is missing or old in these lists, one file after the other. look: checks the contents too
  const L = await (list ||= oldList()), c = await caches.open(STORE);
  for (const n of new Set(['start', ...lists].flatMap(l => L.lists[l] || []))) {
    const r = await c.match(full(n)); if (markOf(r) === L.files[n]) { if (!look || await print(await r.arrayBuffer()) === L.files[n]) continue; await c.delete(full(n)); } // damaged
    await (await load(n, look ? 'reload' : 'no-cache')).done;
  }
  if (Object.keys(L.files).length) for (const q of await c.keys()) { const n = nameOf(q.url); if (n !== LIST && !L.files[n]) await c.delete(q); } // no game has this file any more
}
const earlier = async () => (await caches.keys()).filter(n => /^vg-/.test(n) && n !== STORE); // the stores of earlier versions

self.addEventListener('install', e => e.waitUntil((async () => {
  const L = await (list = newList()); if (!L.lists.start) throw new Error('no list of the files');
  // what is still right in the stores of earlier versions is copied, so nothing is loaded twice
  const had = new Set(), before = await earlier(); // had: every file that was on this phone, also an old copy
  for (const s of before) {
    const o = await caches.open(s);
    for (const q of await o.keys()) { const n = nameOf(q.url), r = n && L.files[n] ? await o.match(q) : null; had.add(n); if (r && await print(await r.clone().arrayBuffer()) === L.files[n]) await keep(n, r); }
  }
  // the start page, and the games that are on this phone already: those with a quarter of their files here (games grow, and a few files belong to several games)
  for (const q of await (await caches.open(STORE)).keys()) had.add(nameOf(q.url));
  await fill(Object.keys(L.lists).filter(l => L.lists[l].filter(n => had.has(n)).length > L.lists[l].length / 4)).catch(x => { if (before.length) throw x; }); // the connection broke: the earlier version stays, complete, until this one is complete
  await self.skipWaiting();
})()));
self.addEventListener('activate', e => e.waitUntil(earlier().then(l => Promise.all(l.map(s => caches.delete(s)))).then(() => self.clients.claim())));
self.addEventListener('message', e => {
  const m = e.data; if (!m || !m.keep) return;
  if (m.look) { list = newList(0, true); asIs = false; } // the Update button
  else if (asIs || (navigator.connection && navigator.connection.saveData)) return; // the phone saves data: only what is really used
  e.waitUntil(fill(m.keep, m.look).catch(() => {}).then(() => { if (e.ports[0]) e.ports[0].postMessage('done'); }));
});
self.addEventListener('fetch', e => {
  const q = e.request, name = q.method === 'GET' ? nameOf(q.url) : null; if (name === null) return;
  if (q.mode === 'navigate') { e.respondWith(page(e, name)); return; }
  if (name === LIST || q.cache === 'no-store' || q.cache === 'reload' || q.headers.has('range')) return; // somebody wants it fresh
  e.respondWith(file(e, name));
});
