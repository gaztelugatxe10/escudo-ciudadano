const CACHE_NAME = 'escudo-ciudadano-v18';
const ASSETS = ['./', './index.html', './contenido.json', './buzon_ideas.json', './manifest.json', './icono.svg'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE_NAME).then(c => c.addAll(ASSETS))); self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE_NAME).map(k => caches.delete(k))))); self.clients.claim(); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const u = e.request.url;
  const esJson = u.includes('contenido.json') || u.includes('buzon_ideas.json');
  const din = e.request.mode === 'navigate' || u.endsWith('/') || u.includes('index.html') || esJson;
  if (din) {
    e.respondWith(caches.open(CACHE_NAME).then(cache => cache.match(e.request).then(cached => {
      const red = fetch(e.request).then(async res => {
        if (res && res.status === 200) {
          if (esJson) { const j = await res.clone().json().catch(() => null); if (j && (j.contenido || j.sinonimos)) cache.put(e.request, res.clone()); }
          else cache.put(e.request, res.clone());
        }
        return res;
      }).catch(() => cached);
      return cached || red;
    })));
    return;
  }
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request)));
});
