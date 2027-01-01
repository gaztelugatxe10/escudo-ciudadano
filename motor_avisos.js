/* © 2027 Gaztelugatxe10 · Motor Único de Novedades, Fechas y Globitos (v231) */
window._nuevasSesion = window._nuevasSesion || new Set();
function esItemDeCatBadge(i, cat) { if (!i) return false; if (cat === 'Miranda') return i.categoria === 'Miranda' || (i.categoria === 'Mi Ciudad' && !i.es_guia); return i.categoria === cat; }
function esItemVigenteParaAviso(item, diasCustom) {
  if (!item || !item.titulo || item.es_guia) return false;
  const cat = item.categoria === 'Alertas' ? 'Alertas' : (item.categoria === 'Ayudas' ? 'Ayudas' : 'Miranda');
  const esCont = item.permanente === true || item.subcategoria === 'todo_el_ano' || (Array.isArray(item.subcategorias) && item.subcategorias.includes('todo_el_ano'));
  if (esCont && !item.prorroga && typeof diasCustom !== 'number') return false;
  if (cat === 'Alertas' || typeof diasCustom === 'number') {
    const diasMax = (typeof diasCustom === 'number') ? diasCustom : 1;
    const limiteISO = new Date(Date.now() - diasMax * 86400000).toLocaleDateString('en-CA', { timeZone: 'Europe/Madrid' });
    const fStr = String(item.fecha || '').slice(0, 10);
    if (fStr && /^\d{4}-\d{2}-\d{2}$/.test(fStr) && fStr < limiteISO) return false;
  }
  return true;
}
function _leerVistosSeguro() { try { const raw = localStorage.getItem('escudo_vistos'); if (!raw) return {}; const p = JSON.parse(raw); return (p && typeof p === 'object' && !Array.isArray(p)) ? p : {}; } catch (e) { try { localStorage.setItem('escudo_vistos', '{}'); } catch (e) {} return {}; } }
function _guardarVistosSeguro(v) { try { localStorage.setItem('escudo_vistos', JSON.stringify(v || {})); } catch (e) {} }
function esTarjetaNuevaVisual(item) {
  if (!esItemVigenteParaAviso(item)) return false;
  if (window._nuevasSesion.has(item.titulo)) return true;
  const vistos = _leerVistosSeguro();
  const yaVista = Object.values(vistos).some(arr => Array.isArray(arr) && arr.includes(item.titulo));
  if (!yaVista) { window._nuevasSesion.add(item.titulo); return true; }
  return false;
}
function _getNotifOff() { try { return JSON.parse(localStorage.getItem('mad_notif_off') || '{}'); } catch (e) { return {}; } }
function actualizarBadges() {
  const vistos = _leerVistosSeguro(); let huboInitDia0 = false; const setUnicosApp = new Set();
  ['Alertas', 'Ayudas', 'Miranda'].forEach(cat => {
    const b = document.getElementById('badge-' + cat);
    const items = (typeof datos !== 'undefined' ? datos : []).filter(i => esItemDeCatBadge(i, cat));
    if (!Array.isArray(vistos[cat])) { vistos[cat] = items.filter(i => !esItemVigenteParaAviso(i, 1)).map(i => i.titulo).filter(Boolean); huboInitDia0 = true; }
    const offN = _getNotifOff();
    const esSubActiva = (i) => {
      if (cat === 'Alertas') return true;
      if (cat === 'Ayudas') { const arr = Array.isArray(i.subcategorias) ? i.subcategorias : [i.subcategoria]; return arr.some(s => s && !offN['Ayudas:' + s]); }
      const sm = i.categoria === 'Mi Ciudad' ? 'educacion' : (i.subcategoria || (typeof detectarSubMiranda === 'function' ? detectarSubMiranda(i) : 'info_local'));
      return !offN['Miranda:' + sm];
    };
    const nuevos = items.filter(i => esItemVigenteParaAviso(i) && !vistos[cat].includes(i.titulo));
    const nuevosAvisables = nuevos.filter(esSubActiva);
    if (b) { b.textContent = nuevosAvisables.length > 9 ? '9+' : nuevosAvisables.length; b.classList.toggle('visible', nuevosAvisables.length > 0); }
    nuevosAvisables.forEach(x => { if (x.titulo) setUnicosApp.add(x.titulo); });
    const subs = cat === 'Ayudas' ? ['todo_el_ano','vivienda','familia','becas','empleo','energia'] : (cat === 'Miranda' ? ['info_local','educacion','cultura','ayudas','empleo','mirandes'] : []);
    subs.forEach(s => {
      const sb = document.getElementById('sbadge-' + cat + '-' + s); if (!sb) return;
      const cnt = nuevos.filter(i => cat === 'Ayudas' ? (Array.isArray(i.subcategorias) ? i.subcategorias.includes(s) : i.subcategoria === s) : (s === 'educacion' ? i.categoria === 'Mi Ciudad' : (i.subcategoria || (typeof detectarSubMiranda === 'function' ? detectarSubMiranda(i) : 'info_local')) === s)).length;
      sb.textContent = cnt > 9 ? '9+' : cnt; sb.classList.toggle('visible', cnt > 0 && !offN[cat + ':' + s]);
    });
  });
  if (huboInitDia0) _guardarVistosSeguro(vistos);
  const totalAppNuevos = setUnicosApp.size; window._totalAppNuevos = totalAppNuevos;
  if ('Notification' in window && Notification.permission === 'default' && !window._permBadgePedido) { window._permBadgePedido = true; document.addEventListener('click', () => { Notification.requestPermission().then(() => actualizarBadges()).catch(() => {}); }, { once: true }); }
  if ('setAppBadge' in navigator) {
    if (totalAppNuevos > 0) { navigator.setAppBadge(totalAppNuevos).catch(() => {}); if (navigator.serviceWorker && navigator.serviceWorker.ready) navigator.serviceWorker.ready.then(r => { if (r.setAppBadge) r.setAppBadge(totalAppNuevos).catch(() => {}); }).catch(() => {}); }
    else if ('clearAppBadge' in navigator) navigator.clearAppBadge().catch(() => {});
  }
  if ('serviceWorker' in navigator) {
    navigator.serviceWorker.ready.then(reg => {
      if (reg.active) reg.active.postMessage({ type: 'SYNC_BADGE', total: totalAppNuevos, titulos: Array.from(setUnicosApp), vistos });
      if ('periodicSync' in reg) reg.periodicSync.register('check-novedades', { minInterval: 15 * 60 * 1000 }).catch(() => {});
    }).catch(() => {});
  }
}
function marcarVisto(cat, sub) {
  if (!['Alertas', 'Ayudas', 'Miranda'].includes(cat)) return;
  const vistos = _leerVistosSeguro(); if (!Array.isArray(vistos[cat])) vistos[cat] = [];
  const items = (typeof datos !== 'undefined' ? datos : []).filter(i => {
    if (!esItemDeCatBadge(i, cat)) return false;
    if (!sub || cat === 'Alertas') return true;
    if (cat === 'Ayudas') return Array.isArray(i.subcategorias) ? i.subcategorias.includes(sub) : i.subcategoria === sub;
    if (sub === 'educacion') return false;
    return (i.subcategoria || (typeof detectarSubMiranda === 'function' ? detectarSubMiranda(i) : 'info_local')) === sub;
  });
  items.forEach(i => { if (i.titulo && !vistos[cat].includes(i.titulo)) { esTarjetaNuevaVisual(i); vistos[cat].push(i.titulo); } });
  _guardarVistosSeguro(vistos); actualizarBadges();
}
