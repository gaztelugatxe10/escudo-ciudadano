const CACHE_NAME = 'miranda-al-dia-v84';
const ASSETS = ['./', './index.html', './manifest.json', './contenido.json', './estado_robot.json'];

self.addEventListener('install', e => {
  self.skipWaiting();
  e.waitUntil(caches.open(CACHE_NAME).then(c => c.addAll(ASSETS)));
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE_NAME).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const u = new URL(e.request.url);
  const clave = (u.origin === location.origin && u.search) ? u.origin + u.pathname : e.request;
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), 3500);
  e.respondWith(
    fetch(e.request, { signal: ctrl.signal })
      .then(res => {
        clearTimeout(t);
        if (res && res.ok) {
          const copia = res.clone();
          caches.open(CACHE_NAME).then(c => c.put(clave, copia)).catch(() => {});
        }
        return res;
      })
      .catch(() => {
        clearTimeout(t);
        return caches.match(clave, { ignoreSearch: true });
      })
  );
});
