/*
© 2026 Gaztelugatxe10. Todos los derechos reservados.
Obra original: 'Miranda al Día' (código fuente, arquitectura, robots y diseño).
Huella criptográfica de autoría (SHA-256): 523d389952ee13fe6ebcb44ce055bddf49046dc32a93c5d385b49c7d2820e8d8
Prohibida su reproducción, distribución, modificación, alojamiento o uso por cualquier
organismo público, administración o empresa privada sin autorización previa y por escrito.
*/
const CACHE_NAME = 'miranda-al-dia-v224';
const CACHE_ESTADO = 'miranda-estado-vistos';

async function aplicarGloboIcono(total, titulosNuevos) {
  try {
    const nTotal = Math.max(0, Number(total) || 0);
    if (self.registration && 'setAppBadge' in self.registration) {
      if (nTotal > 0) await self.registration.setAppBadge(nTotal);
      else if ('clearAppBadge' in self.registration) await self.registration.clearAppBadge();
    }
    if (self.registration && typeof Notification !== 'undefined' && Notification.permission === 'granted') {
      const prev = await self.registration.getNotifications();
      prev.forEach(n => { if ((n.tag || '').startsWith('miranda-')) n.close(); });
      if (nTotal > 0) {
        const tope = Math.min(nTotal, 20), lista = Array.isArray(titulosNuevos) ? titulosNuevos : [];
        for (let idx = 0; idx < tope; idx++) {
          const txt = lista[idx] || ('Novedad ciudadana #' + (idx + 1) + ' en Miranda al Día');
          await self.registration.showNotification('Miranda al Día', {
            body: txt, icon: './icono.svg', badge: './icono.svg', tag: 'miranda-novedad-' + idx, renotify: false, silent: true, data: { url: './' }
          });
          await new Promise(r => setTimeout(r, 80));
        }
      }
    }
  } catch (_) {}
}

async function comprobarNovedadesSegundoPlano() {
  try {
    const cEst = await caches.open(CACHE_ESTADO), rV = await cEst.match('/vistos.json');
    if (!rV) return;
    const vistos = await rV.json(), res = await fetch('./contenido.json?t=' + Date.now(), { cache: 'no-store' });
    if (!res || !res.ok) return;
    const json = await res.json(), datos = json.contenido || [], pendientes = [];
    const hoy = new Date(Date.now() - (new Date()).getTimezoneOffset() * 60000).toISOString().slice(0, 10);
    ['Alertas', 'Ayudas', 'Miranda'].forEach(cat => {
      const items = datos.filter(i => {
        const esCat = cat === 'Miranda' ? (i.categoria === 'Miranda' || (i.categoria === 'Mi Ciudad' && !i.es_guia)) : i.categoria === cat;
        if (!esCat || i.es_guia || i.permanente === true) return false;
        if (i.fecha && i.fecha < hoy) return false;
        return true;
      });
      const arrV = Array.isArray(vistos[cat]) ? vistos[cat] : [];
      items.forEach(i => { if (i.titulo && !arrV.includes(i.titulo)) pendientes.push(i.titulo); });
    });
    const nTotal = pendientes.length;
    if (self.registration && 'setAppBadge' in self.registration) {
      if (nTotal > 0) await self.registration.setAppBadge(nTotal);
      else if ('clearAppBadge' in self.registration) await self.registration.clearAppBadge();
    }
    if (self.registration && typeof Notification !== 'undefined' && Notification.permission === 'granted') {
      const prev = await self.registration.getNotifications();
      prev.forEach(n => { if ((n.tag || '').startsWith('miranda-')) n.close(); });
      if (nTotal > 0) {
        await self.registration.showNotification('Miranda al Día', {
          body: nTotal === 1 ? pendientes[0] : (nTotal + ' novedades hoy en Miranda al Día'),
          icon: './icono.svg', badge: './icono.svg', tag: 'miranda-novedad-0', renotify: false, silent: true, data: { url: './' }
        });
      }
    }
  } catch (_) {}
}

self.addEventListener('install', () => { self.skipWaiting(); });
self.addEventListener('activate', event => {
  event.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE_ESTADO).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('message', event => {
  const msg = event.data || {};
  if (msg.type === 'SYNC_BADGE') {
    event.waitUntil((async () => {
      if (msg.vistos) { try { const cEst = await caches.open(CACHE_ESTADO); await cEst.put('/vistos.json', new Response(JSON.stringify(msg.vistos))); } catch (_) {} }
      await aplicarGloboIcono(Number(msg.total) || 0, msg.titulos || []);
    })());
  }
});
self.addEventListener('periodicsync', event => { if (event.tag === 'check-novedades') event.waitUntil(comprobarNovedadesSegundoPlano()); });
self.addEventListener('notificationclick', event => {
  event.notification.close();
  event.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(clis => {
    for (const c of clis) { if ('focus' in c) return c.focus(); }
    if (self.clients.openWindow) return self.clients.openWindow('./');
  }));
});
