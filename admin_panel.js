/* © 2027 Gaztelugatxe10 · Panel Privado Admin (v228) */
let _tPuente = 0, _tTimer = null, _adminOk = false;
function toquePuenteAdmin() {
  _tPuente++; clearTimeout(_tTimer);
  _tTimer = setTimeout(() => { _tPuente = 0; }, 3000);
  if (_tPuente >= 5) { _tPuente = 0; abrirAdmin(); }
}
function cerrarAdmin() { document.getElementById('modal-admin').style.display = 'none'; }
async function abrirAdmin() {
  const m = document.getElementById('modal-admin'), c = document.getElementById('admin-cuerpo');
  m.style.display = 'flex';
  const hashGuardado = localStorage.getItem('mad_admin_hash');
  if (!_adminOk) {
    c.innerHTML = hashGuardado ? `
      <p style="font-size:0.9rem;color:#334155;">Introduce tu contraseña privada de administración:</p>
      <input id="adm-pass" type="password" placeholder="Contraseña" style="width:100%;padding:10px;border:1px solid #cbd5e1;border-radius:8px;margin-bottom:10px;">
      <button type="button" onclick="validarPassAdmin()" style="width:100%;background:#2563eb;color:#fff;border:none;padding:10px;border-radius:8px;font-weight:700;cursor:pointer;">Entrar</button>
    ` : `
      <p style="font-size:0.9rem;color:#334155;"><b>Primera vez en este móvil:</b> crea tu contraseña privada (se guarda cifrada solo en tu teléfono):</p>
      <input id="adm-new1" type="password" placeholder="Nueva contraseña (mín. 4 caracteres)" style="width:100%;padding:10px;border:1px solid #cbd5e1;border-radius:8px;margin-bottom:8px;">
      <input id="adm-new2" type="password" placeholder="Repite la contraseña" style="width:100%;padding:10px;border:1px solid #cbd5e1;border-radius:8px;margin-bottom:10px;">
      <button type="button" onclick="crearPassAdmin()" style="width:100%;background:#2563eb;color:#fff;border:none;padding:10px;border-radius:8px;font-weight:700;cursor:pointer;">Guardar contraseña y entrar</button>
    `;
    return;
  }
  c.innerHTML = '<p style="color:#475569;">Cargando salud del robot...</p>';
  let st = {}, inf = '';
  try { st = await (await fetch('./estado_robot.json?t=' + Date.now())).json(); } catch(e) {}
  try { inf = await (await fetch('./INFORME_FALLO_IA.txt?t=' + Date.now())).text(); } catch(e) {}
  window._ultimoInformeIA = '=== FICHA MAESTRA MIRANDA AL DIA (v228) ===\nDiccionario: pantalla Miranda = interna Mi Ciudad | Tramites = Guias\nBotones actuales (2x3): Ayudas [Continuas, Vivienda, Familia(+Mayores), Becas(+Educacion), Empleo, Energia] | Miranda [Local(+Obras), Educacion, Cultura, Ayudas, Empleo, Mirandes]\n\n' + (inf || JSON.stringify(st));
  const tok = (localStorage.removeItem('mad_gh_token'), sessionStorage.getItem('mad_gh_token')) || '';
  c.innerHTML = `
    <div style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:10px;padding:10px;font-size:0.85rem;margin-bottom:10px;">
      <div><b>Última revisión:</b> ${escHtml(st.ultima_revision || 'Desconocida')}</div>
      <div><b>Tarjetas activas:</b> ${st.total_items || 0} · <b>Enlaces caídos:</b> ${(st.fuentes && st.fuentes.Enlaces_Web && st.fuentes.Enlaces_Web.caidos !== undefined ? st.fuentes.Enlaces_Web.caidos : 0)}</div>
    </div>
    <button type="button" onclick="navigator.clipboard.writeText(window._ultimoInformeIA).then(()=>alert('✅ Informe copiado. Pégalo directo en el chat con tu IA.'))" style="width:100%;background:#1d4ed8;color:#fff;border:none;padding:10px;border-radius:8px;font-weight:700;margin-bottom:10px;cursor:pointer;">📋 Copiar informe completo para la IA</button>
    <details style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:10px;padding:10px;font-size:0.84rem;">
      <summary style="font-weight:700;color:#1d4ed8;cursor:pointer;">⚙️ Control remoto GitHub (Aviso urgente / Forzar robot)</summary>
      <input id="adm-tok" type="password" value="${escHtml(tok)}" placeholder="Clave personal GitHub (solo en tu móvil)" style="width:100%;padding:8px;border:1px solid #cbd5e1;border-radius:8px;margin:8px 0;">
      <button type="button" onclick="sessionStorage.setItem('mad_gh_token',document.getElementById('adm-tok').value.trim());alert('✅ Clave guardada solo en este móvil.');" style="background:#2563eb;color:#fff;border:none;padding:7px 10px;border-radius:8px;font-weight:700;margin-bottom:8px;cursor:pointer;">Guardar clave en móvil</button>
      <button type="button" onclick="forzarRobotRemoto()" style="width:100%;background:#0f766e;color:#fff;border:none;padding:9px;border-radius:8px;font-weight:700;margin-bottom:8px;cursor:pointer;">Forzar ejecución del robot ahora</button>
      <input id="adm-av-tit" type="text" placeholder="Título aviso urgente en Miranda" style="width:100%;padding:8px;border:1px solid #cbd5e1;border-radius:8px;margin-bottom:6px;">
      <textarea id="adm-av-des" rows="2" placeholder="Detalle breve del aviso" style="width:100%;padding:8px;border:1px solid #cbd5e1;border-radius:8px;margin-bottom:6px;"></textarea>
      <select id="adm-av-horas" style="width:100%;padding:8px;border:1px solid #cbd5e1;border-radius:8px;margin-bottom:6px;background:#fff;"><option value="6">Caducidad: 6 horas</option><option value="24" selected>Caducidad: 24 horas</option><option value="48">Caducidad: 48 horas</option></select>
      <button type="button" onclick="publicarAvisoUrgente()" style="width:100%;background:#dc2626;color:#fff;border:none;padding:9px;border-radius:8px;font-weight:700;margin-bottom:6px;cursor:pointer;">🚨 Publicar aviso urgente en vivo</button>
      <button type="button" onclick="publicarAvisoUrgente(true)" style="width:100%;background:#475569;color:#fff;border:none;padding:7px;border-radius:8px;font-weight:700;cursor:pointer;">🗑️ Retirar aviso urgente activo</button>
    </details>
  `;
}
async function crearPassAdmin() {
  const p1 = document.getElementById('adm-new1').value, p2 = document.getElementById('adm-new2').value;
  if (p1.length < 4 || p1 !== p2) { alert('⚠️ Mínimo 4 caracteres y deben coincidir.'); return; }
  const sal = _genSalt();
  localStorage.setItem('mad_admin_salt', sal);
  localStorage.setItem('mad_admin_hash', await _sha256(sal + ':' + p1));
  _adminOk = true; abrirAdmin();
}
async function validarPassAdmin() {
  const bloq = Number(localStorage.getItem('mad_bloqueo_ts') || 0);
  if (Date.now() < bloq) { alert('⏳ Acceso bloqueado 15 min por seguridad tras 3 intentos fallidos.'); return; }
  const pass = document.getElementById('adm-pass').value;
  const sal = localStorage.getItem('mad_admin_salt'), guardado = localStorage.getItem('mad_admin_hash');
  const ok = sal ? ((await _sha256(sal + ':' + pass)) === guardado) : ((await _sha256(pass)) === guardado);
  if (ok) {
    localStorage.removeItem('mad_intentos_fallidos');
    if (!sal) { const s = _genSalt(); localStorage.setItem('mad_admin_salt', s); localStorage.setItem('mad_admin_hash', await _sha256(s + ':' + pass)); }
    sessionStorage.setItem('mad_token_ts', String(Date.now())); _adminOk = true; abrirAdmin(); return;
  }
  const n = Number(localStorage.getItem('mad_intentos_fallidos') || 0) + 1;
  localStorage.setItem('mad_intentos_fallidos', String(n));
  if (n >= 3) { localStorage.setItem('mad_bloqueo_ts', String(Date.now() + 900000)); localStorage.removeItem('mad_intentos_fallidos'); }
  alert('❌ Contraseña incorrecta (' + n + '/3).');
}
function compartirAvisoUrgenteVivo() {
  const a = window._avisoUrgenteActual || {};
  compartirTarjeta('🚨 ' + (a.tit || 'Aviso urgente Miranda') + (a.des ? ' — ' + a.des : ''), window.location.href);
}
function cerrarAvisoUrgenteVivo() {
  const a = window._avisoUrgenteActual || {};
  if (a.exp) sessionStorage.setItem('mad_av_visto', a.exp);
  const b = document.getElementById('banner-urgente-vivo');
  if (b) { b.style.display = 'none'; b.innerHTML = ''; }
}
async function comprobarAvisoUrgente() {
  try {
    const r = await fetch('./aviso_urgente.json?t=' + Date.now(), { cache: 'no-store' });
    if (!r.ok) return;
    const av = await r.json(), box = document.getElementById('banner-urgente-vivo');
    if (!box) return;
    if (av && av.activo === true && Number(av.expira_ts || 0) > Date.now() / 1000 && av.titulo && sessionStorage.getItem('mad_av_visto') !== String(av.expira_ts)) {
      const tit = escHtml(String(av.titulo).slice(0, 120)), des = escHtml(String(av.descripcion || '').slice(0, 400));
      box.style.display = 'block';
      window._avisoUrgenteActual = { tit: String(av.titulo).slice(0, 120), des: String(av.descripcion || '').slice(0, 400), exp: String(av.expira_ts) };
      box.innerHTML = '<div style="background:#dc2626;color:#fff;border-radius:12px;padding:12px 14px;box-shadow:0 4px 12px rgba(220,38,38,0.25);">'
        + '<div style="font-weight:800;font-size:0.95rem;margin-bottom:4px;">🚨 ' + tit + '</div>'
        + '<div style="font-size:0.86rem;line-height:1.4;margin-bottom:8px;">' + des + '</div>'
        + '<div style="display:flex;gap:8px;flex-wrap:wrap;"><button type="button" onclick="compartirAvisoUrgenteVivo()" style="background:#fff;color:#dc2626;border:none;padding:6px 10px;border-radius:7px;font-weight:700;font-size:0.8rem;cursor:pointer;">Compartir aviso</button>'
        + '<button type="button" onclick="cerrarAvisoUrgenteVivo()" style="background:rgba(255,255,255,0.2);color:#fff;border:1px solid #fff;padding:6px 10px;border-radius:7px;font-weight:700;font-size:0.8rem;cursor:pointer;">Entendido</button></div></div>';
    } else { box.style.display = 'none'; box.innerHTML = ''; }
  } catch (e) {}
}
document.addEventListener('visibilitychange', () => { if (!document.hidden) comprobarAvisoUrgente(); });
setTimeout(comprobarAvisoUrgente, 400);
async function forzarRobotRemoto() {
  const t = (localStorage.removeItem('mad_gh_token'), sessionStorage.getItem('mad_gh_token')); if (!t) return alert('⚠️ Guarda primero tu clave de GitHub.');
  const u = ['https:/', 'api.github' + '.com', 'repos', 'gaztelugatxe10', 'escudo-ciudadano', 'actions', 'workflows', 'actualizar.yml', 'dispatches'].join('/');
  const r = await fetch(u, { method: 'POST', headers: { 'Authorization': 'Bearer ' + t, 'Accept': 'application/vnd.github+json' }, body: JSON.stringify({ ref: 'main' }) });
  alert(r.ok ? '✅ Robot lanzado. En ~40s tendrás los datos frescos.' : '❌ Error (' + r.status + '). Revisa tu clave.');
}
async function publicarAvisoUrgente(retirar = false) {
  const tsTok = Number(sessionStorage.getItem('mad_token_ts') || 0);
  if (tsTok && Date.now() - tsTok > 900000) { sessionStorage.removeItem('mad_gh_token'); return alert('⏳ Sesión caducada (15 min). Vuelve a guardar tu clave.'); }
  const t = (localStorage.removeItem('mad_gh_token'), sessionStorage.getItem('mad_gh_token'));
  const tit = document.getElementById('adm-av-tit').value.replace(/[<>\r\n]+/g, ' ').trim().slice(0, 120);
  const des = document.getElementById('adm-av-des').value.replace(/[<>]/g, '').trim().slice(0, 400);
  var _ah = document.getElementById('adm-av-horas'); const hrs = Number((_ah && _ah.value) || 24);
  if (!t || (!retirar && (!tit || !des))) return alert('⚠️ Rellena clave, título y detalle.');
  const u = ['https:/', 'api.github' + '.com', 'repos', 'gaztelugatxe10', 'escudo-ciudadano', 'contents', 'aviso_urgente.json'].join('/');
  const gr = await fetch(u, { headers: { 'Authorization': 'Bearer ' + t } });
  const g = gr.ok ? await gr.json() : {};
  const payload = retirar ? { activo: false, expira_ts: 0 } : { activo: true, titulo: tit, descripcion: des, expira_ts: Math.floor(Date.now() / 1000) + hrs * 3600 };
  const b64 = btoa(unescape(encodeURIComponent(JSON.stringify(payload, null, 2))));
  const body = { message: retirar ? 'Retirar aviso urgente' : 'Aviso urgente en vivo', content: b64 };
  if (g.sha) body.sha = g.sha;
  const p = await fetch(u, { method: 'PUT', headers: { 'Authorization': 'Bearer ' + t, 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  alert(p.ok ? '✅ Aviso urgente publicado en Miranda.' : '❌ Error al publicar (' + p.status + ').');
}
if (location.search.includes('admin=1')) setTimeout(abrirAdmin, 400);
comprobarAvisoUrgente(); setInterval(comprobarAvisoUrgente, 90000);
