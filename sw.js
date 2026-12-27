// Keeps the games' files on the phone so they open quickly and work offline.
// The page itself is always fetched fresh when online, so updates arrive straight away.
// Every game has its own store with its own number. When one game changes, only its number goes up, and the others are left alone.
// A second list names files that are not fetched at the start.
const STORES = {
  shared: ['vg-shared-1', ['./', './index.html', './theme.css', './theme.js', './font-bricolage.woff2', './font-figtree.woff2', './app.js', './three.module.min.js', './mqtt.min.js', './manifest.webmanifest', './icon-192.png', './icon-512.png', './apple-touch-icon.png', './qrcode.js']],
  cards: ['vg-cards-1', ['./oracle.html', './cards.html', './cards-hero.webp', './manifest-cards.webmanifest', './icon-cards-192.png', './icon-cards-512.png', './escoba.html', './septica.html', './schafkopf.html', './poker.html', './chess.html', './scores.html', './scores.js', './chat.js', './manifest-oracle.webmanifest', './manifest-escoba.webmanifest', './manifest-septica.webmanifest', './manifest-schafkopf.webmanifest', './manifest-poker.webmanifest', './manifest-chess.webmanifest', './icon-oracle-192.png', './icon-oracle-512.png', './icon-escoba-192.png', './icon-escoba-512.png', './icon-septica-192.png', './icon-septica-512.png', './icon-schafkopf-192.png', './icon-schafkopf-512.png', './icon-poker-192.png', './icon-poker-512.png', './icon-chess-192.png', './icon-chess-512.png']],
  racing: ['vg-racing-6', ['./fleet.js', './racing/bg.webp', './racing/capra.webp', './racing/car-bat.webp', './racing/car-bike.webp', './racing/car-cube.webp', './racing/car-egg.webp', './racing/car-insect.webp', './racing/car-saucer.webp', './racing/car-skull.webp', './racing/car-squid.webp', './racing/car-surf.webp', './racing/car-trex.webp', './racing/cars.webp', './racing/faces.webp', './racing/gogmog.webp', './racing/hero.webp', './racing/idada.webp', './racing/krix.webp', './racing/mask-bat.webp', './racing/mask-bike.webp', './racing/mask-cube.webp', './racing/mask-insect.webp', './racing/mask-saucer.webp', './racing/mask-skull.webp', './racing/mask-squid.webp', './racing/mask-surf.webp', './racing/mask-trex.webp', './racing/nocta.webp', './racing/nyx.webp', './racing/ramor.webp', './racing/riders.js', './racing/skin-bat.webp', './racing/skin-bike.webp', './racing/skin-cube.webp', './racing/skin-insect.webp', './racing/skin-saucer.webp', './racing/skin-skull.webp', './racing/skin-squid.webp', './racing/skin-surf.webp', './racing/skin-trex.webp', './racing/ssar.webp', './racing/vehicles.js', './racing/vespira.webp', './racing/vlad.webp', './racing/volt.webp', './racing/wing.webp', './racing/zsira.webp', './flight.html', './megaliths.bin', './darkmegaliths.bin', './manifest-flight.webmanifest', './icon-flight-192.png', './icon-flight-512.png']],
  hungry: ['vg-hungry-3', ['./vampire.html', './vampire-people.bin', './vampire-story.bin', './vampire-comic.bin', './vampire-comic2.bin', './vampire-machines.bin', './vampire-faces.webp', './vampire-faces-comic.webp', './vampire-city.bin', './vampire-city-real.bin', './vampire-city-comic.bin', './vampire-sounds.bin', './vampire-hero.webp', './vampire-hero-comic.webp', './vampire-moon.webp', './manifest-vampire.webmanifest', './icon-vampire-192.png', './icon-vampire-512.png'],
    ['./vampire-film.webm', './vampire-film.mp4', './vampire-film-comic.webm', './vampire-film-comic.mp4', './vampire-film.mp3', './vampire-house-1.bin', './vampire-house-2.bin', './vampire-house-3.bin', './vampire-house-real.bin', './vampire-house-comic.bin', './vampire-keeper.bin', './vampire-keeper-comic.bin', './vampire-keeper.webp', './vampire-keeper-comic.webp']] // these are big: kept only after they were needed for the first time
};
const NAMES = Object.values(STORES).map(s => s[0]), full = f => new URL(f, self.registration.scope).href;
const storeOf = url => { const u = url.split(/[?#]/)[0]; return (Object.values(STORES).find(([, L, later = []]) => [...L, ...later].some(f => full(f) === u)) || STORES.shared)[0]; };

self.addEventListener('install', e => {
  e.waitUntil((async () => {
    const have = await caches.keys();
    for (const [name, L] of Object.values(STORES)) {
      if (have.includes(name)) { const c = await caches.open(name), k = new Set((await c.keys()).map(r => r.url)); if (L.every(f => k.has(full(f)))) continue; } // this game has not changed
      await (await caches.open(name)).addAll(L.map(f => new Request(f, { cache: 'no-cache' })));
    }
    await self.skipWaiting();
  })());
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => !NAMES.includes(k)).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  if (req.mode === 'navigate') {
    const page = req.url.split(/[?#]/)[0]; // every page is kept under its own address
    e.respondWith(fetch(req.url, { cache: 'no-cache', credentials: 'same-origin' }).then(res => { if (res.ok) { const copy = res.clone(); caches.open(storeOf(page)).then(c => c.put(page, copy)); } return res; })
      .catch(() => caches.match(page).then(hit => hit || caches.match('./index.html'))));
    return;
  }
  const url = new URL(req.url);
  if (url.origin === location.origin || url.hostname === 'unpkg.com' || url.hostname.endsWith('gstatic.com') || url.hostname === 'fonts.googleapis.com') {
    if (req.cache === 'reload') { e.respondWith(fetch(req).catch(() => caches.match(req).then(hit => hit || Response.error()))); return; } // the Update button must get the new file, not the kept one
    e.respondWith(caches.match(req).then(hit => {
      const net = fetch(req).then(res => { if (res && (res.ok || res.type === 'opaque')) { const copy = res.clone(); caches.open(storeOf(req.url)).then(c => c.put(req, copy)); } return res; }).catch(() => hit);
      return hit || net;
    }));
  }
});
