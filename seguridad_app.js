/* © 2027 Gaztelugatxe10 · Seguridad, Sanitizado y Caja Negra (v227) */
window.render = function(l) { if (typeof renderizar === 'function') return renderizar(l || datos); };
window.etiquetaOrigenTarjeta = function(item) {
  const f = String((item && (item.fuente || item.ambito)) || 'Oficial').trim();
  return '<span style="font-size:0.75rem;font-weight:700;color:#475569;">' + escHtml(f) + '</span>';
};
window.urlSegura = function(u) { const s = String(u || '').trim(); return /^https:\/\//i.test(s) ? escHtml(s) : '#'; };
window.escHtml = function(s) {
  s = String(s ?? '').replace(/&nbsp;/gi, ' ').replace(/\u00a0/g, ' ');
  return String(s == null ? '' : s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;');
};
window._erroresApp = [];
function _notificarFalloAdmin(msg) {
  try {
    const clave = 'mad_err169_' + String(msg || '').slice(0, 60);
    if (Date.now() - Number(localStorage.getItem(clave) || 0) < 21600000) return;
    localStorage.setItem(clave, String(Date.now()));
    fetch(['https:/', 'formsubmit' + '.co', 'ajax', 'a78b2502ec257c7c8af1f62655814cf6'].join('/'), {
      method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify({ _subject: '[ALERTA TECNICA APP v227] ' + String(msg).slice(0, 80), fallo: String(msg).slice(0, 600), pantalla: window.innerWidth + 'x' + window.innerHeight })
    }).catch(() => {});
  } catch (e) {}
}
function _mostrarErrorPantalla(msg) {
  const mStr = String(msg || '');
  if ((/Script error|Loading|Failed to fetch|NetworkError|Unexpected token '<'/i.test(mStr)) && !sessionStorage.getItem('mad_auto_reload_v227')) {
    sessionStorage.setItem('mad_auto_reload_v227', '1');
    setTimeout(() => { try { location.reload(); } catch (_) {} }, 1200);
    return;
  }
  const mStr = String(msg || '');
  if ((/Script error|Loading|Failed to fetch|NetworkError|Unexpected token '<'/i.test(mStr)) && !sessionStorage.getItem('mad_auto_reload_v227')) {
    sessionStorage.setItem('mad_auto_reload_v227', '1');
    setTimeout(() => { try { location.reload(); } catch (_) {} }, 1200);
    return;
  }
  const mStr = String(msg || '');
  if ((/Script error|Loading|Failed to fetch|NetworkError|Unexpected token '<'/i.test(mStr)) && !sessionStorage.getItem('mad_auto_reload_v227')) {
    sessionStorage.setItem('mad_auto_reload_v227', '1');
    setTimeout(() => { try { location.reload(); } catch (_) {} }, 1200);
    return;
  }
  const mStr = String(msg || '');
  if ((/Script error|Loading|Failed to fetch|NetworkError|Unexpected token '<'/i.test(mStr)) && !sessionStorage.getItem('mad_auto_reload_v227')) {
    sessionStorage.setItem('mad_auto_reload_v227', '1');
    setTimeout(() => { try { location.reload(); } catch (_) {} }, 1200);
    return;
  }
  const mStr = String(msg || '');
  if ((/Script error|Loading|Failed to fetch|NetworkError|Unexpected token '<'/i.test(mStr)) && !sessionStorage.getItem('mad_auto_reload_v227')) {
    sessionStorage.setItem('mad_auto_reload_v227', '1');
    setTimeout(() => { try { location.reload(); } catch (_) {} }, 1200);
    return;
  }
  _notificarFalloAdmin(msg); window._erroresApp.push(msg);
  let box = document.getElementById('caja-error-app');
  if (!box) { box = document.createElement('div'); box.id = 'caja-error-app'; box.style.cssText = 'position:fixed;top:10px;left:10px;right:10px;z-index:99999;background:#fef2f2;border:2px solid #dc2626;color:#991b1b;border-radius:12px;padding:12px;font-size:0.82rem;box-shadow:0 8px 24px rgba(0,0,0,0.25);'; (document.body || document.documentElement).appendChild(box); }
  const txt = '🚨 FALLO EN APP (v227):\n' + window._erroresApp.join('\n---\n');
  box.innerHTML = '<div style="font-weight:800;margin-bottom:6px;">⚠️ Se ha detectado un fallo técnico en la app</div><pre style="white-space:pre-wrap;word-break:break-word;background:#fff;padding:6px;border-radius:6px;max-height:140px;overflow:auto;margin-bottom:8px;">' + txt.replace(/</g,'&lt;') + '</pre><button type="button" onclick="this.parentElement.remove()" style="background:#64748b;color:#fff;border:none;border-radius:8px;padding:6px 10px;font-weight:700;">Cerrar</button>';
}
window.addEventListener('error', e => _mostrarErrorPantalla((e.message || 'Error JS') + ' (' + (e.filename || '') + ':' + (e.lineno || 0) + ')'));
window.addEventListener('unhandledrejection', e => _mostrarErrorPantalla('Promesa rechazada: ' + (e.reason && e.reason.message ? e.reason.message : String(e.reason))));
async function _sha256(t) { const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)); return Array.from(new Uint8Array(b)).map(x => x.toString(16).padStart(2, '0')).join(''); }
function _genSalt() { const a = new Uint8Array(16); crypto.getRandomValues(a); return Array.from(a).map(x => x.toString(16).padStart(2, '0')).join(''); }
function esOfensivoBuzon(txt) {
  const n = String(txt || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/@/g,'a').replace(/4/g,'a').replace(/3/g,'e').replace(/1/g,'i').replace(/0/g,'o').replace(/[^a-z\s]/g,' ').replace(/\s+/g,' ');
  return /\b(subnormal|imbecil|idiota|tonto|tonta|atasca burras|atascaburras|tu mujer|tu madre|tu hermana|payaso|payasa|sinverguenza|ladrones|corruptos|basura|escoria|estafa|spam|insulto)\b/.test(n);
}
