// offline cache: network first for the page, cache fallback
const C = 'passonc-v1';
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(C).then(c => c.addAll(['./', 'index.html', 'img/icon-96.png', 'img/icon-192.png']))); });
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || /notices\.json|version\.json|data\.json|mp\.json/.test(e.request.url)) return;
  // Masters Series: leave other sites (video hosts, slide viewers) and large media files to the browser
  if (new URL(e.request.url).origin !== self.location.origin || /\.(mp4|webm|m4v|mov|m3u8|ts|pdf|pptx?)(\?|$)/i.test(e.request.url) || e.request.headers.has('range')) return;
  e.respondWith(fetch(e.request).then(r => { const cp = r.clone(); caches.open(C).then(c => c.put(e.request, cp)); return r; }).catch(() => caches.match(e.request)));
});
