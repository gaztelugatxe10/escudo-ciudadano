const CACHE_NAME = 'miranda-al-dia-v201';
const CACHE_ESTADO = 'miranda-estado-vistos';
const ASSETS = ['./', './index.html', './manifest.json', './icono.svg', './centros_educacion.js'];

async function aplicarGloboIcono(total, titulosNuevos, permitirAviso) {
  try {
    const nTotal = Math.max(0, Number(total) || 0);
    if (self.registration && typeof self.registration.setAppBadge === 'function') {
      if (nTotal > 0) await self.registration.setAppBadge(nTotal);
      else if (typeof self.registration.clearAppBadge === 'function') await self.registration.clearAppBadge();
    }
    if (nTotal === 0 && self.registration && typeof self.registration.getNotifications === 'function') {
      const prev = await self.registration.getNotifications();
      prev.forEach(n => { if ((n.tag || '').startsWith('miranda-')) n.close(); });
      return;
    }
    if (!permitirAviso) return;
    const lista = Array.isArray(titulosNuevos) ? titulosNuevos.filter(Boolean) : [];
    if (!lista.length || !self.registration || typeof self.registration.showNotification !== 'function') return;
    const titulo = lista.length === 1 ? 'Miranda al Día · 1 novedad' : 'Miranda al Día · ' + lista.length + ' novedades';
    const cuerpo = lista.slice(0, 3).join(' • ');
    await self.registration.showNotification(titulo, {
      body: cuerpo,
      icon: './icono.svg',
      badge: './icono.svg',
      tag: 'miranda-novedades',
      renotify: true,
      data: { url: './' }
    });
  } catch (e) {}
}

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(ASSETS)).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(ASSETS)).then(() =>
      caches.keys().then(keys => Promise.all(
        keys.filter(key => key !== CACHE_NAME && key !== CACHE_ESTADO).map(key => caches.delete(key))
      ))
    ).then(() => self.clients.claim())
  );
});

self.addEventListener('message', event => {
  const d = event.data || {};
  if (d.type === 'SYNC_BADGE') {
    event.waitUntil(aplicarGloboIcono(d.total, d.titulos, false));
  }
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
            return res;
          }
          return caches.match('./index.html').then(r => r || res);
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
