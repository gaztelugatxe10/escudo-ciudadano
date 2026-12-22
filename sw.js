const CACHE_NAME = 'miranda-al-dia-v105';
const ASSETS = ['./', './index.html', './manifest.json', './icono.svg'];

async function aplicarGloboIcono(total) {
  try {
    if (self.registration && 'setAppBadge' in self.registration) {
      if (total > 0) await self.registration.setAppBadge(total);
      else if ('clearAppBadge' in self.registration) await self.registration.clearAppBadge();
    }
    if (self.registration && Notification.permission === 'granted') {
      if (total > 0) {
        await self.registration.showNotification('Miranda al Día', {
          body: total === 1 ? 'Tienes 1 novedad sin leer' : `Tienes ${total} novedades sin leer`,
          icon: './icono.svg',
          badge: './icono.svg',
          tag: 'miranda-novedades',
          silent: true,
          renotify: false,
          data: { url: './' }
        });
      } else {
        const prev = await self.registration.getNotifications({ tag: 'miranda-novedades' });
        prev.forEach(n => n.close());
      }
    }
  } catch (_) {}
}

async function revisarNovedadesSegundoPlano() {
  try {
    const cache = await caches.open('miranda-estado-sw');
    const respVistos = await cache.match('/vistos-json');
    if (!respVistos) return;
    const vistos = await respVistos.json();
    const res = await fetch('./contenido.json?t=' + Date.now(), { cache: 'no-store' });
    if (!res.ok) return;
    const data = await res.json();
    const items = Array.isArray(data.contenido) ? data.contenido : [];
    let total = 0;
    ['Alertas', 'Ayudas', 'Miranda'].forEach(cat => {
      if (Array.isArray(vistos[cat])) {
        total += items.filter(i => i.categoria === cat && !vistos[cat].includes(i.titulo)).length;
      }
    });
    await aplicarGloboIcono(total);
  } catch (_) {}
}

self.addEventListener('install', event => {
  self.skipWaiting();
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(ASSETS)).catch(() => {})
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys =>
      Promise.all(keys.filter(k => k !== CACHE_NAME && k !== 'miranda-estado-sw').map(k => caches.delete(k)))
    ).then(() => self.clients.claim()).then(() => revisarNovedadesSegundoPlano())
  );
});

self.addEventListener('message', event => {
  const msg = event.data || {};
  if (msg.type === 'SYNC_BADGE') {
    event.waitUntil((async () => {
      try {
        const cache = await caches.open('miranda-estado-sw');
        await cache.put('/vistos-json', new Response(JSON.stringify(msg.vistos || {})));
      } catch (_) {}
      await aplicarGloboIcono(Number(msg.total) || 0);
    })());
  }
});

self.addEventListener('periodicsync', event => {
  if (event.tag === 'check-novedades') {
    event.waitUntil(revisarNovedadesSegundoPlano());
  }
});

self.addEventListener('notificationclick', event => {
  event.notification.close();
  event.waitUntil(
    self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(clis => {
      for (const c of clis) {
        if ('focus' in c) return c.focus();
      }
      if (self.clients.openWindow) return self.clients.openWindow('./');
    })
  );
});

self.addEventListener('fetch', event => {
  if (event.request.method !== 'GET') return;
  event.respondWith(
    fetch(event.request)
      .then(res => {
        if (res && res.status === 200) {
          const copia = res.clone();
          caches.open(CACHE_NAME).then(c => c.put(event.request, copia)).catch(() => {});
        }
        return res;
      })
      .catch(() => caches.match(event.request))
  );
});
