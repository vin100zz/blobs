// Keeps the game on the device so that it opens without a connection.
// Online, every file comes from the network as usual and its copy is refreshed.
// Offline, or when the network takes too long to answer, the copy is used instead.
'use strict';
const CACHE = 'blobs';
const FILES = ['./', 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png',
  'icons/maskable-512.png', 'icons/apple-touch-icon.png', 'icons/favicon.png'];
const PATIENCE = 4000;    // ms to wait for the network before using the copy
const scope = new URL(self.registration.scope);

self.addEventListener('install', event => {
  event.waitUntil(caches.open(CACHE)
    .then(cache => cache.addAll(FILES.map(file => new Request(file, {cache: 'no-cache'}))))
    .then(() => self.skipWaiting()));
});

// The other games of vin100zz.github.io share this origin, hence its caches: only the
// game's own copies are ever removed (none so far, CACHE has kept the same name).
self.addEventListener('activate', event => {
  event.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(key => key.startsWith(CACHE + '-')).map(key => caches.delete(key))))
    .then(() => self.clients.claim()));
});

// the file of FILES a request asks for, or nothing for requests left to the browser
function fileOf(request) {
  const url = new URL(request.url);
  if (request.method !== 'GET' || url.origin !== scope.origin || !url.pathname.startsWith(scope.pathname)) return null;
  const path = url.pathname.slice(scope.pathname.length);
  if (path === '' || path === 'index.html') return './';
  return FILES.includes(path) ? path : null;
}

self.addEventListener('fetch', event => {
  const file = fileOf(event.request);
  if (!file) return;
  let copy = null;
  const network = fetch(file, {cache: 'no-cache'}).then(response => {
    if (response.ok) copy = response.clone();
    return response;
  });
  event.waitUntil(network.then(() => copy && caches.open(CACHE).then(cache => cache.put(file, copy))).catch(() => {}));
  event.respondWith((async () => {
    const late = new Promise(resolve => setTimeout(resolve, PATIENCE));
    try {
      const response = await Promise.race([network, late]);
      if (response && response.ok) return response;
    } catch {}
    return await caches.match(file) || network;
  })());
});
