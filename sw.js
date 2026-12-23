const CACHE_NAME = 'miranda-al-dia-v128';
const ASSETS = ['./', './index.html', './manifest.json', './icono.svg', './centros_educacion.js'];

async function aplicarGloboIcono(total) {
  try {
    if (self.registration && 'setAppBadge' in self.registration) {
      if (total > 0) await self.registration.setAppBadge(total);
      else if ('clearAppBadge' in self.registration) await self.registration.clearAppBadge();
    }
    if (self.registration && typeof Notification !== 'undefined' && Notification.permission === 'granted') {
      const prev = await self.registration.getNotifications();
      prev.forEach(n => {
        if ((n.tag || '').startsWith('miranda-')) n.close();
      });
      if (total > 0) {
        await self.registration.showNotification('Miranda al Día', {
          body: total === 1 ? 'Tienes 1 novedad sin leer' : `Tienes ${total} novedades sin leer`,
          icon: './icono.svg', './centros_educacion.js',
          badge: './icono.svg', './centros_educacion.js',
          tag: 'miranda-pendientes-' + total + '-' + Date.now(),
          silent: true,
          data: { url: './' }
        });
      }
    }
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
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== CACHE_NAME).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('message', event => {
  const msg = event.data || {};
  if (msg.type === 'SYNC_BADGE') {
    event.waitUntil(aplicarGloboIcono(Number(msg.total) || 0));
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
  if (event.request.mode === 'navigate') {
    event.respondWith(
      Promise.race([
        fetch(event.request).then(res => {
          if (res && res.status === 200) {
            const copia = res.clone();
            caches.open(CACHE_NAME).then(c => c.put('./index.html', copia)).catch(() => {});
          }
          return res;
        }),
        new Promise((_, rej) => setTimeout(rej, 3000))
      ]).catch(() => caches.match('./index.html').then(r => r || fetch(event.request)))
    );
    return;
  }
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
