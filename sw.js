// Keeps the game's files on the phone so the app opens quickly.
// The page itself is always fetched fresh when online, so updates arrive straight away.
const CACHE = 'vampire-games-v102';
const SHELL = ['./', './index.html', './theme.css', './theme.js', './font-bricolage.woff2', './font-figtree.woff2', './oracle.html', './cards.html', './app.js', './fleet.js', './cards-hero.webp', './manifest-cards.webmanifest', './icon-cards-192.png', './icon-cards-512.png', './racing/bg.webp', './racing/capra.webp', './racing/car-bat.webp', './racing/car-bike.webp', './racing/car-trex.webp', './racing/car-squid.webp', './racing/car-cube.webp', './racing/car-egg.webp', './racing/car-insect.webp', './racing/car-saucer.webp', './racing/car-skull.webp', './racing/car-surf.webp', './racing/faces.webp', './racing/gogmog.webp', './racing/idada.webp', './racing/krix.webp', './racing/nocta.webp', './racing/nyx.webp', './racing/ramor.webp', './racing/ssar.webp', './racing/vespira.webp', './racing/vlad.webp', './racing/volt.webp', './racing/zsira.webp', './racing/hero.webp', './escoba.html', './septica.html', './schafkopf.html', './poker.html', './chess.html', './flight.html', './megaliths.bin', './darkmegaliths.bin', './vampire.html', './vampire-people.bin', './vampire-comic.bin', './vampire-city.bin', './vampire-sounds.bin', './vampire-hero.webp', './vampire-hero-comic.webp', './vampire-moon.webp', './three.module.min.js', './scores.html', './scores.js', './chat.js', './mqtt.min.js', './manifest.webmanifest', './manifest-oracle.webmanifest', './manifest-escoba.webmanifest', './manifest-septica.webmanifest', './manifest-schafkopf.webmanifest', './manifest-poker.webmanifest', './manifest-chess.webmanifest', './manifest-flight.webmanifest', './manifest-vampire.webmanifest', './icon-192.png', './icon-512.png', './icon-oracle-192.png', './icon-oracle-512.png', './icon-escoba-192.png', './icon-escoba-512.png', './icon-septica-192.png', './icon-septica-512.png', './icon-schafkopf-192.png', './icon-schafkopf-512.png', './icon-poker-192.png', './icon-poker-512.png', './icon-chess-192.png', './icon-chess-512.png', './icon-flight-192.png', './icon-flight-512.png', './icon-vampire-192.png', './icon-vampire-512.png', './apple-touch-icon.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  if (req.mode === 'navigate') {
    const page = req.url.split(/[?#]/)[0]; // every page is kept under its own address
    e.respondWith(fetch(req.url, { cache: 'no-cache', credentials: 'same-origin' }).then(res => { if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(page, copy)); } return res; })
      .catch(() => caches.match(page).then(hit => hit || caches.match('./index.html'))));
    return;
  }
  const url = new URL(req.url);
  if (url.origin === location.origin || url.hostname === 'unpkg.com' || url.hostname.endsWith('gstatic.com') || url.hostname === 'fonts.googleapis.com') {
    e.respondWith(caches.match(req).then(hit => {
      const net = fetch(req).then(res => { if (res && (res.ok || res.type === 'opaque')) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); } return res; }).catch(() => hit);
      return hit || net;
    }));
  }
});
