const CACHE_NAME = 'miranda-al-dia-v198';
const CACHE_ESTADO = 'miranda-estado-vistos';
const ASSETS = ['./', './index.html', './manifest.json', './icono.svg', './centros_educacion.js'];

async function aplicarGloboIcono(total, titulosNuevos, permitirAviso) {
  try {
    const nTotal = Math.max(0, Number(total) || 0);
    if (self.registration && 'setAppBadge' in self.registration) {
      if (nTotal > 0) await self.registration.setAppBadge(nTotal);
      else if ('clearAppBadge' in self.registration) await self.registration.clearAppBadge();
    }
    if (!self.registration || typeof Notification === 'undefined' || Notification.permission !== 'granted') return;
    if (nTotal === 0) {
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
    const cEst = await caches.open(CACHE_ESTADO);
    const rN = await cEst.match('/notificados.json');
    const yaNotif = rN ? await rN.json() : [];
    const nuevos = (Array.isArray(titulosNuevos) ? titulosNuevos : []).filter(x => x && !yaNotif.includes(x));
    for (let i = 0; i < Math.min(nuevos.length, 5); i++) {
      await self.registration.showNotification('Miranda al Día', {
        body: nuevos[i], icon: './icono.svg', badge: './icono.svg',
        tag: 'miranda-aviso-' + Date.now() + '-' + i, renotify: false, data: { url: './' }
      });
    }
    if (nuevos.length) {
      await cEst.put('/notificados.json', new Response(JSON.stringify(yaNotif.concat(nuevos).slice(-80))));
    }
  } catch (_) {}
}

async function comprobarNovedadesSegundoPlano() {
  try {
    const cEst = await caches.open(CACHE_ESTADO);
    const rV = await cEst.match('/vistos.json');
    if (!rV) return;
    const vistos = await rV.json();
    const res = await fetch('./contenido.json?t=' + Date.now(), { cache: 'no-store' });
    if (!res || !res.ok) return;
    const json = await res.json();
    const datos = json.contenido || [];
    const pendientes = [];
    ['Alertas', 'Ayudas', 'Miranda'].forEach(cat => {
      const items = datos.filter(i => cat === 'Miranda' ? (i.categoria === 'Miranda' || (i.categoria === 'Mi Ciudad' && !i.es_guia)) : i.categoria === cat);
      const arrV = Array.isArray(vistos[cat]) ? vistos[cat] : [];
      items.forEach(i => { if (i.titulo && !arrV.includes(i.titulo)) pendientes.push(i.titulo); });
    });
    await aplicarGloboIcono(pendientes.length, pendientes, true);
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
      .then(keys => Promise.all(keys.filter(k => k !== CACHE_NAME && k !== CACHE_ESTADO).map(k => caches.delete(k))))
      .then(() => self.clients.claim()).then(() => comprobarNovedadesSegundoPlano())
  );
});

self.addEventListener('message', event => {
  const msg = event.data || {};
  if (msg.type === 'SYNC_BADGE') {
    event.waitUntil((async () => {
      if (msg.vistos) {
        try {
          const cEst = await caches.open(CACHE_ESTADO);
          await cEst.put('/vistos.json', new Response(JSON.stringify(msg.vistos)));
        } catch (_) {}
      }
      await aplicarGloboIcono(Number(msg.total) || 0, msg.titulos || [], false);
    })());
  }
});

self.addEventListener('periodicsync', event => {
  if (event.tag === 'check-novedades') {
    event.waitUntil(comprobarNovedadesSegundoPlano());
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
    event.respondWith((async () => {
      try {
        const ctrl = new AbortController();
        const tid = setTimeout(() => ctrl.abort(), 4500);
        const res = await fetch('./index.html?v=' + Date.now(), { cache: 'no-store', signal: ctrl.signal });
        clearTimeout(tid);
        if (res && res.status === 200) {
          const c = await caches.open(CACHE_NAME);
          c.put('./index.html', res.clone()).catch(() => {});
          return res;
        }
      } catch (_) {}
      const cached = await caches.match('./index.html');
      return cached || fetch(event.request);
    })());
    return;
  }
  event.respondWith(
    fetch(event.request).then(res => {
      if (res && res.status === 200) {
        const copia = res.clone();
        caches.open(CACHE_NAME).then(c => c.put(event.request, copia)).catch(() => {});
      }
      return res;
    }).catch(() => caches.match(event.request))
  );
});
