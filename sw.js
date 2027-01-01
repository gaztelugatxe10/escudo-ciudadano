/* © 2027 Gaztelugatxe10 · Service Worker Miranda al Día (v225) */
const CACHE_NAME = 'miranda-al-dia-v225';
const CACHE_ESTADO = 'miranda-estado-vistos';
const ACTIVOS_OFFLINE = ['./','./index.html','./manifest.json','./icono.svg','./seguridad_app.js?v=225','./motor_avisos.js?v=225','./servicios_fijos.js?v=225','./admin_panel.js?v=225','./centros_educacion.js?v=225'];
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
        const lista = Array.isArray(titulosNuevos) ? titulosNuevos : [];
        await self.registration.showNotification('Miranda al Día', {
          body: nTotal === 1 ? (lista[0] || '1 novedad hoy en Miranda al Día') : (nTotal + ' novedades recientes en Miranda al Día'),
          icon: './icono.svg', badge: './icono.svg', tag: 'miranda-novedad-0', renotify: false, silent: true, data: { url: './' }
        });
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
    ['Alertas', 'Ayudas', 'Miranda'].forEach(cat => {
      const diasMax = (cat === 'Alertas') ? 1 : 6;
      const limiteISO = new Date(Date.now() - diasMax * 86400000).toLocaleDateString('en-CA', { timeZone: 'Europe/Madrid' });
      const items = datos.filter(i => {
        const esCat = cat === 'Miranda' ? (i.categoria === 'Miranda' || (i.categoria === 'Mi Ciudad' && !i.es_guia)) : i.categoria === cat;
        if (!esCat || i.es_guia || i.permanente === true) return false;
        const fStr = String(i.fecha || '').slice(0, 10);
        if (fStr && /^\d{4}-\d{2}-\d{2}$/.test(fStr) && fStr < limiteISO) return false;
        return true;
      });
      const arrV = Array.isArray(vistos[cat]) ? vistos[cat] : [];
      items.forEach(i => { if (i.titulo && !arrV.includes(i.titulo)) pendientes.push(i.titulo); });
    });
    await aplicarGloboIcono(pendientes.length, pendientes);
  } catch (_) {}
}
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE_NAME).then(c => c.addAll(ACTIVOS_OFFLINE).catch(() => {})).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE_NAME && k !== CACHE_ESTADO).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const u = new URL(e.request.url);
  if (u.origin !== location.origin || u.pathname.endsWith('.json')) return;
  e.respondWith(fetch(e.request).then(r => { if (r && r.ok) { const cl = r.clone(); caches.open(CACHE_NAME).then(c => c.put(e.request, cl)).catch(() => {}); } return r; }).catch(() => caches.match(e.request)));
});
self.addEventListener('message', e => {
  const m = e.data || {};
  if (m.type === 'SYNC_BADGE') { e.waitUntil((async () => { if (m.vistos) { try { const c = await caches.open(CACHE_ESTADO); await c.put('/vistos.json', new Response(JSON.stringify(m.vistos))); } catch (_) {} } await aplicarGloboIcono(Number(m.total) || 0, m.titulos || []); })()); }
});
self.addEventListener('periodicsync', e => { if (e.tag === 'check-novedades') e.waitUntil(comprobarNovedadesSegundoPlano()); });
self.addEventListener('notificationclick', e => { e.notification.close(); e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(cs => { for (const c of cs) { if ('focus' in c) return c.focus(); } if (self.clients.openWindow) return self.clients.openWindow('./'); })); });
