/* © 2027 Gaztelugatxe10 · Servicios Fijos y Buzón (v228) */
    let tipoBuzon = 'Propuesta / Nueva etiqueta';
    let cfgBuzon = { sinonimos: {}, ideas_registradas: [] };
    fetch('buzon_ideas.json').then(r => r.ok ? r.json() : cfgBuzon).then(d => { cfgBuzon = d; }).catch(() => {});

    function selTipoBuzon(tipo, btn) {
      tipoBuzon = tipo;
      document.querySelectorAll('.btn-tb').forEach(b => {
        const d = b.querySelector('.rb-dot'); b.style.borderColor = '#cbd5e1'; b.style.background = '#fff';
        if (d) { d.style.borderColor = '#94a3b8'; d.innerHTML = ''; }
      });
      if (btn) {
        const d = btn.querySelector('.rb-dot'); btn.style.borderColor = '#2563eb'; btn.style.background = '#eff6ff';
        if (d) { d.style.borderColor = '#2563eb'; d.innerHTML = '<span style="display:block;width:10px;height:10px;border-radius:50%;background:#2563eb;"></span>'; }
      }
    }
    function esOfensivoBuzon(txt) {
      const n = String(txt || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/@/g,'a').replace(/4/g,'a').replace(/3/g,'e').replace(/1/g,'i').replace(/0/g,'o').replace(/[^a-z\s]/g,' ').replace(/\s+/g,' ');
      return /\b(subnormal|imbecil|idiota|tonto|tonta|atasca burras|atascaburras|tu mujer|tu madre|tu hermana|payaso|payasa|sinverguenza|ladrones|corruptos|basura|escoria|estafa|spam|insulto)\b/.test(n);
    }
    function temaBuzonGmail(txt, tipo) {
      if (tipo === 'Aviso') return 'Error o enlace';
      const n = String(txt || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
      if (/\b(perro|perros|gato|gatos|mascota|mascotas|pipican)\b/.test(n)) return 'Mascotas';
      if (/\b(bus|autobus|tren|renfe|taxi|bici|aparcamiento)\b/.test(n)) return 'Transporte';
      if (/\b(cultura|concierto|teatro|fiesta|deporte|piscina)\b/.test(n)) return 'Cultura y Deporte';
      if (/\b(parque|limpieza|basura|farola|acera|obra|calle)\b/.test(n)) return 'Via Publica';
      if (/\b(farmacia|medico|salud|urgencia|hospital)\b/.test(n)) return 'Salud';
      if (/\b(ayuda|beca|subvencion|tramite|alquiler|vivienda)\b/.test(n)) return 'Ayudas';
      return 'General';
    }
    function mostrarGraciasBuzon() {
      tipoBuzon = '';
      document.getElementById('contenedor-tarjetas').innerHTML = `<div class="tarjeta" style="margin-top:16px;border-top:4px solid #16a34a;text-align:center;padding:24px 18px;"><h2 style="font-size:1.12rem;font-weight:800;color:#14532d;margin-bottom:10px;">Muchas gracias</h2><p style="font-size:0.94rem;font-weight:700;color:#1e293b;line-height:1.5;margin-bottom:18px;">Tu mensaje ha sido registrado y recibido por el equipo de Miranda al Día.</p><button type="button" onclick="filtrar('Alertas')" style="width:100%;min-height:46px;background:#2563eb;color:#fff;border:none;border-radius:10px;font-weight:800;font-size:0.95rem;cursor:pointer;">Cerrar</button></div>`;
    }
    async function enviarBuzon() {
      const est = document.getElementById('est-buzon');
      var _hp = document.getElementById('hp-buzon'); if (_hp && _hp.value) return;
      if (!tipoBuzon) { est.innerHTML = '<p style="color:#b45309;font-weight:700;margin-top:10px;">Marque una opción</p>'; return; }
      var _tb = document.getElementById('txt-buzon'); const msg = ((_tb && _tb.value) || '').trim();
      if (msg.length < 6) { est.innerHTML = '<p style="color:#b45309;font-weight:700;margin-top:10px;">Escribe un poco más de detalle.</p>'; return; }
      if (esOfensivoBuzon(msg)) { mostrarGraciasBuzon(); return; }
      const tema = temaBuzonGmail(msg, tipoBuzon);
      const k = 'mad_bz_' + tema;
      if (Date.now() - Number(localStorage.getItem(k) || 0) >= 21600000) {
        try {
          const r = await fetch(['https:/','formsubmit'+'.co','ajax','a78b2502ec257c7c8af1f62655814cf6'].join('/'), {
            method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
            body: JSON.stringify({ _subject: '[Miranda al Dia · ' + tipoBuzon + ' · ' + tema + ']', tema, tipo: tipoBuzon, email_contacto: ((document.getElementById('email-buzon') && document.getElementById('email-buzon').value) || 'No facilitado').trim(), mensaje: msg.replace(/[<>]/g,'').slice(0,1000) })
          });
          if (!r.ok) throw new Error(r.status);
          localStorage.setItem(k, String(Date.now()));
        } catch (e) { est.innerHTML = '<p style="color:#b91c1c;font-weight:700;margin-top:10px;">No se pudo enviar. Revisa tu conexión.</p>'; return; }
      }
      mostrarGraciasBuzon();
    }
    function vistaBuzon() {
      tipoBuzon = '';
      const b = 'min-height:44px;border-radius:10px;padding:9px 12px;font-size:0.86rem;font-weight:700;cursor:pointer;width:100%;text-align:left;display:flex;align-items:center;gap:10px;border:1.5px solid #cbd5e1;background:#fff;color:#1e293b;';
      const rb = '<span class="rb-dot" style="display:inline-flex;align-items:center;justify-content:center;width:18px;height:18px;border-radius:50%;border:2px solid #94a3b8;background:#fff;flex-shrink:0;"></span>';
      return `<div class="tarjeta" style="margin-top:10px;border-top:4px solid #2563eb;padding-bottom:18px;"><div style="background:#eff6ff;border:1px solid #bfdbfe;border-radius:10px;padding:10px 12px;margin-bottom:12px;"><h2 style="font-size:1.06rem;font-weight:800;color:#1e3a8a;margin-bottom:4px;">📬 Buzón Ciudadano</h2><p style="font-size:0.84rem;color:#1e3a8a;line-height:1.45;margin:0;">¿Echas en falta alguna etiqueta (ej. transporte, cultura), quieres proponer una mejora o avisar de un fallo? Escríbenos aquí sin registro.</p></div><div style="display:flex;flex-direction:column;gap:8px;margin-bottom:12px;"><button type="button" class="btn-tb" onclick="selTipoBuzon('Propuesta', this)" style="${b}">${rb}<span>Propuesta o nueva etiqueta</span></button><button type="button" class="btn-tb" onclick="selTipoBuzon('Aviso', this)" style="${b}">${rb}<span>Avisar de un error o enlace roto</span></button><button type="button" class="btn-tb" onclick="selTipoBuzon('Otro', this)" style="${b}">${rb}<span>Otro comentario</span></button></div><input type="text" id="hp-buzon" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px;opacity:0;" aria-hidden="true"><textarea id="txt-buzon" rows="4" placeholder="Escribe aquí tu propuesta o aviso..." style="width:100%;border:1.5px solid #cbd5e1;border-radius:10px;padding:10px;font-size:0.9rem;font-family:inherit;margin-bottom:8px;"></textarea><input type="text" inputmode="email" autocomplete="off" data-lpignore="true" id="email-buzon" placeholder="Déjanos un correo de contacto por si tenemos dudas (opcional)" style="width:100%;border:1.5px solid #cbd5e1;border-radius:10px;padding:10px;font-size:0.86rem;font-family:inherit;margin-bottom:10px;"><div style="display:flex;gap:8px;"><button type="button" onclick="enviarBuzon()" style="flex:2;min-height:46px;background:#2563eb;color:#fff;border:none;border-radius:10px;font-weight:800;font-size:0.92rem;cursor:pointer;">Enviar</button><button type="button" onclick="filtrar('Alertas')" style="flex:1;min-height:46px;background:#f1f5f9;color:#1e293b;border:1.5px solid #cbd5e1;border-radius:10px;font-weight:700;font-size:0.9rem;cursor:pointer;">Cerrar</button></div><div id="est-buzon"></div><div id="sello-buzon"><div style="background:#eff6ff;border:1px solid #bfdbfe;border-radius:10px;padding:9px 11px;font-size:0.78rem;color:#1e3a8a;margin:18px 0 6px;text-align:left;"><b>🛡️ Información ciudadana verificada:</b> Sin registro, sin cookies rastreadoras y 100 % conectada a organismos oficiales públicos.</div></div></div>`;
    }

    const _ICO_WA_SVG = '<svg width="16" height="16" viewBox="0 0 32 32" aria-hidden="true"><path fill="#25D366" d="M16 3C8.8 3 3 8.8 3 16c0 2.3.6 4.5 1.8 6.5L3 29l6.7-1.8c1.9 1 4.1 1.6 6.3 1.6 7.2 0 13-5.8 13-13S23.2 3 16 3z"/><path fill="#fff" d="M22.5 19.3c-.3-.2-2-.9-2.3-1.1-.3-.1-.5-.2-.7.2-.2.3-.8 1.1-1 1.3-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.3-.2-.3 0-.5.1-.7.1-.1.3-.4.5-.6.2-.2.2-.3.3-.5.1-.2 0-.4 0-.6-.1-.2-.7-1.8-1-2.4-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.4c.2.2 2.4 3.6 5.8 5.1.8.3 1.4.6 1.9.7.8.3 1.6.2 2.2.1.7-.1 2-.8 2.3-1.6.3-.8.3-1.5.2-1.6-.1-.1-.3-.2-.6-.4z"/></svg>';
    function btnWhatsAppFicha(btn) {
      const card = btn.closest('.tarjeta');
      var _h2 = card.querySelector('h2'); const tit = (_h2 && _h2.textContent ? _h2.textContent.trim() : '') || 'Miranda al Día';
      const lineas = ['*Miranda al Día · ' + tit + '*'];
      card.querySelectorAll('a.fila-rapida').forEach(a => {
        var _dv = a.querySelector('div > div:first-child'); const nom = (_dv && _dv.textContent ? _dv.textContent.trim() : '');
        const href = a.getAttribute('href') || '';
        if (href.startsWith('tel:')) {
          const num = href.replace('tel:', '').trim();
          if (num.length <= 4) {
            lineas.push('\n' + nom + ' (' + num + '):\n' + location.origin + location.pathname + '?llamar=' + encodeURIComponent(num));
          } else {
            lineas.push('\n' + nom + ':\n' + num);
          }
        } else if (href.startsWith('http')) {
          lineas.push('\n' + nom + ':\n' + href);
        }
      });
      window.open('https://api.whatsapp' + '.com/send?text=' + encodeURIComponent(lineas.join('\n')), '_blank', 'noopener');
    }
    const _BTN_WA_FICHA = `<div style="margin-top:10px;padding-top:8px;border-top:1px solid #f1f5f9;"><button type="button" onclick="btnWhatsAppFicha(this)" style="background:transparent;border:none;padding:2px 0;color:#1e293b;font-size:0.83rem;font-weight:700;display:inline-flex;align-items:center;gap:6px;cursor:pointer;">${_ICO_WA_SVG}<span>Compartir por WhatsApp</span></button></div>`;
    function _accionTel(e, tel) {
      const esMovil = ('ontouchstart' in window || navigator.maxTouchPoints > 0) && window.innerWidth < 900;
      if (!esMovil) {
        e.preventDefault();
        
        
      }
    }
    function filaTel(tit, sub, tel) {
      return `<a href="tel:${tel}" onclick="_accionTel(event, '${tel}')" class="fila-rapida"><div><div style="font-weight:700;font-size:0.9rem;color:#1e293b;">${tit}</div>${sub ? `<div style="font-size:0.78rem;color:#64748b;margin-top:2px;">${sub}</div>` : ''}</div><span class="fila-rapida-ico" aria-hidden="true">📞</span></a>`;
    }
    function filaLink(tit, sub, url) {
      return `<a href="${url}" target="_blank" rel="noopener" class="fila-rapida"><div><div style="font-weight:700;font-size:0.9rem;color:#1e293b;">${tit}</div>${sub ? `<div style="font-size:0.78rem;color:#64748b;margin-top:2px;">${sub}</div>` : ''}</div><span class="fila-rapida-ico" aria-hidden="true">↗</span></a>`;
    }
    function renderTarjetaUrgencias() {
      const mir = perfil.localidad === 'miranda' ? filaTel('Hospital Santiago Apóstol (Urgencias)', '947 34 90 17 · Ctra. Orón', '947349017') + filaTel('Urgencias Ambulatorio (SUAP)', '947 31 09 67 · Tardes, noches y festivos', '947310967') + filaTel('Centro de Salud Miranda Este', '947 33 12 12 · Cita previa', '947331212') + filaTel('Centro de Salud Miranda Oeste', '947 33 13 13 · Cita previa', '947331313') : '';
      return `<div class="tarjeta" style="background:#ffffff;border-left:4px solid #2563eb;"><span class="etiqueta" style="background:#eff6ff;color:#1d4ed8;">Salud y Emergencias</span><h2>Urgencias y Centros Sanitarios</h2><div style="margin-top:6px;">${filaTel('Emergencias 112', 'Atención gratuita 24 horas', '112')}${filaTel('Urgencias Sanitarias 061', 'Ambulancias y emergencias médicas', '061')}${mir}</div></div>`;
    }
    function renderTarjetaPolicia() {
      const polLoc = perfil.localidad === 'miranda' ? filaTel('Policía Local Miranda', '947 34 91 30 · Seguridad municipal', '947349130') : '';
      const bombLoc = perfil.localidad === 'miranda' ? filaTel('Bomberos Miranda (Parque)', '947 31 00 80', '947310080') : '';
      return `<div class="tarjeta" style="background:#ffffff;border-left:4px solid #2563eb;"><span class="etiqueta" style="background:#eff6ff;color:#1d4ed8;">Seguridad</span><h2>Seguridad y Protección</h2><div style="margin-top:6px;">${polLoc}${filaTel('Policía Nacional', '091 · Urgencias seguridad ciudadana', '091')}${filaTel('Guardia Civil', '062 · Urgencias y carreteras', '062')}${bombLoc}${filaTel('INCIBE Ciberseguridad (017)', '017 · Estafas online, SMS falsos y cuentas', '017')}<div class="fila-rapida" style="cursor:default;"><div><div style="font-weight:700;font-size:0.9rem;color:#1e293b;">Robo o pérdida de tarjeta</div><div style="font-size:0.78rem;color:#64748b;margin-top:2px;">Bloquéala en la app de tu banco y denuncia en 091 / 062</div></div></div></div></div>`;
    }
    function renderTarjetaFarmacias() {
      const esBurgos = (LOCALIDADES[perfil.localidad] || LOCALIDADES.miranda).provincia === 'Burgos';
      const esCyL = perfil.localidad !== 'resto';
      const fg = farmaciaGuardia && farmaciaGuardia.nombre ? farmaciaGuardia : null;
      const mapsUrl = fg && fg.direccion ? 'https://google.com' + encodeURIComponent(fg.direccion + ', Miranda de Ebro') : 'https://google.com';
      const cajaGuardia = fg ? `<div style="background:#eff6ff;border:1px solid #bfdbfe;border-radius:10px;padding:10px 12px;margin:8px 0;color:#1e3a8a;"><div style="font-size:0.76rem;font-weight:700;color:#1e3a8a;margin-bottom:2px;">Guardia hoy · ${escHtml(fg.fecha_texto)}</div><div style="font-size:0.95rem;font-weight:800;color:#1e293b;line-height:1.3;">${escHtml(fg.nombre)}</div>${fg.direccion ? `<div style="font-size:0.86rem;font-weight:600;color:#334155;margin-top:2px;">${escHtml(fg.direccion)}</div>` : ''}<div style="font-size:0.78rem;color:#64748b;margin-top:3px;">${escHtml(fg.horario)} · Con receta desde las 24:00h</div></div>` : filaLink('Farmacias de Guardia · Burgos', 'Buscador oficial 24h (día, noche y festivos)', 'https://farmaciasguardia.farmaceuticos.com/web_guardias/publico/Provincia_p.asp?id=09');
      return `<div class="tarjeta" style="background:#ffffff;border-left:4px solid #2563eb;"><span class="etiqueta" style="background:#eff6ff;color:#1d4ed8;">Salud · Miranda de Ebro</span><h2>Farmacias de Guardia</h2><div style="margin-top:6px;">${cajaGuardia}<button type="button" onclick="buscarFarmaciaGPS(this)" class="fila-rapida"><div><div style="font-weight:700;font-size:0.9rem;color:#1e293b;">Farmacia Abierta Más Cercana (GPS)</div><div style="font-size:0.78rem;color:#64748b;margin-top:2px;">Información real de 09:30 a 21:30</div></div><span class="fila-rapida-ico" aria-hidden="true">↗</span></button>${filaTel('Llamar al 012 · Info Salud', 'Atención: L-V 08:00 a 22:00 · Sáb 09:00 a 14:00', '012')}</div></div>`;
    }
    function renderTarjetaInfoLocalMiranda() {
      return `
        <div class="tarjeta" style="background:#ffffff;border-left:4px solid #2563eb;">
          <span class="etiqueta" style="background:#eff6ff;color:#1d4ed8;">Ayuntamiento · Miranda de Ebro</span>
          <h2>Atención Ciudadana y Trámites</h2>
          <div style="margin-top:6px;">
            ${filaTel('Atención Ciudadana (SAC)', '947 349 100 · Plaza de España, 8', '947349100')}
            ${filaLink('Sede Electrónica Municipal', 'Trámites online y carpeta ciudadana', 'https://mirandadeebro.es')}
            ${filaLink('Cita Previa Ayuntamiento', 'Reserva turno presencial sin esperas', 'https://mirandadeebro.es')}
            ${filaLink('Volante de Empadronamiento', 'Descarga inmediata con certificado o Cl@ve', 'https://mirandadeebro.es')}
          </div>
        </div>
        <div class="tarjeta" style="background:#ffffff;border-left:4px solid #2563eb;">
          <span class="etiqueta" style="background:#eff6ff;color:#1d4ed8;">Movilidad y Servicios</span>
          <h2>Transporte y Equipamientos Locales</h2>
          <div style="margin-top:6px;">
            ${filaLink('Autobús Urbano de Miranda', 'Líneas, paradas y horarios municipales', 'https://mirandadeebro.es')}
            ${filaLink('Estación de Trenes Renfe Miranda', 'Horarios de trenes y media/larga distancia', 'https://renfe.com')}
            ${filaLink('Casa de Cultura y Biblioteca', 'Préstamo, salas de estudio y actividades', 'https://mirandadeebro.es')}
            ${filaLink('Punto Limpio y Voluminosos', 'Recogida gratuita de enseres y reciclaje', 'https://mirandadeebro.es')}
          </div>
        </div>
      `;
    }
    function renderTarjetaViolencia() {
      return `<div class="tarjeta" style="border-left:4px solid #2563eb;background:#ffffff;"><span class="etiqueta" style="background:#eff6ff;color:#1d4ed8;">Violencia de Género</span><h2>Apoyo Confidencial 016</h2><p style="font-size:0.8rem;color:#64748b;margin-bottom:4px;">Atención gratuita 24h. Borra la llamada de tu historial tras usar este servicio.</p><div>${filaTel('Llamar al 016', 'Teléfono gratuito y confidencial 24 horas', '016')}${filaLink('WhatsApp 016', '600 000 016 · Chat confidencial', 'https://wa.me/34600000016')}</div></div>`;
    }
