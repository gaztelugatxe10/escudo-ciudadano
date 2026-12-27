const CACHE_NAME = 'miranda-al-dia-v202';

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
    if (!permitirAviso) {
      const prev = await self.registration.getNotifications({ tag: 'miranda-resumen' });
      if (!prev.length) {
        await self.registration.showNotification('Miranda al Día', {
          body: nTotal === 1 ? 'Tienes 1 novedad sin leer' : 'Tienes ' + nTotal + ' novedades sin leer',
          icon: './icono.svg', badge: './icono.svg', tag: 'miranda-resumen', silent: true, data: { url: './' }
        });
      }
      return;
    }
    const lista = Array.isArray(titulosNuevos) ? titulosNuevos.filter(Boolean) : [];
    if (!lista.length || !self.registration || typeof self.registration.showNotification !== 'function') return;
    const titulo = lista.length === 1 ? 'Miranda al Día · 1 novedad' : 'Miranda al Día · ' + lista.length + ' novedades';
    const cuerpo = lista.slice(0, 3).join(' • ');
    await self.registration.showNotification(titulo, {
      body: cuerpo, icon: './icono.svg', badge: './icono.svg', tag: 'miranda-novedades', renotify: true, data: { url: './' }
    });
  } catch (e) {}
}

self.addEventListener('install', () => { self.skipWaiting(); });

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys => Promise.all(keys.map(k => caches.delete(k)))).then(() => self.clients.claim())
  );
});

self.addEventListener('message', event => {
  const d = event.data || {};
  if (d.type === 'SYNC_BADGE') event.waitUntil(aplicarGloboIcono(d.total, d.titulos, false));
});
