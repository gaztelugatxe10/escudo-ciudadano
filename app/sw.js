const CACHE_NAME = 'escudo-ciudadano-v2';
const ASSETS = [
  './index.html',
  './contenido.json',
  './manifest.json',
  './icono.svg'
];

self.addEventListener('install', (event) => {
  event.waitUntil(caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS)));
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((cacheNames) => {
      return Promise.all(
        cacheNames
          .filter((name) => name !== CACHE_NAME)
          .map((name) => caches.delete(name))
      );
    })
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  // Solo manejar peticiones GET
  if (event.request.method !== 'GET') return;

  event.respondWith(
    caches.match(event.request).then((cachedResponse) => {
      // Siempre ir a la red para index.html para detectar cambios
      const fetchPromise = fetch(event.request).then((networkResponse) => {
        // Si la respuesta es válida, actualizar caché
        if (networkResponse && networkResponse.status === 200) {
          const responseClone = networkResponse.clone();
          caches.open(CACHE_NAME).then((cache) => {
            cache.put(event.request, responseClone);
          });
        }
        return networkResponse;
      }).catch(() => {
        // Si falla la red, devolver caché
        return cachedResponse;
      });

      // Para index.html: network-first (siempre intentar red primero)
      if (event.request.url.includes('index.html')) {
        return fetchPromise;
      }

      // Para otros assets: cache-first
      return cachedResponse || fetchPromise;
    })
  );
});

// Escuchar mensaje para forzar actualización
self.addEventListener('message', (event) => {
  if (event.data === 'skipWaiting') {
    self.skipWaiting();
  }
});