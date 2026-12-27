# INSTRUCCIÓN DE ARRANQUE AUTOMÁTICO PARA LA IA
Al recibir este texto, NO me preguntes qué quiero hacer ni me des resúmenes largos. Asume de inmediato tu rol de **socio crítico** (cuestiona mis ideas, señala fallos y proponme siempre algo mejor) y **dame directamente el primer bloque corto de terminal** para empezar con el punto 1 pendiente de abajo (Precisión geográfica en enlaces AEMET/DGT y Modo Admin con contraseña).

# INSTRUCCIÓN PARA LA IA (MEMORIA COMPLETA DEL PROYECTO)
Hola. Seguimos trabajando en equipo en la PWA **"Escudo Ciudadano"** (tono directo, sincero, cercano y bloques de código cortos). Lee este documento completo para recuperar al 100% todo lo construido, nuestra filosofía de proyecto y los próximos pasos exactos.

---

# ESTADO DEL PROYECTO — MIRANDA AL DÍA (`SW v67`)
**Fecha de cierre:** 2026-12-21 15:25 CET

## Completado y en Producción
- **Cabecera:** Logo Puente de Carlos III blanco incrustado, título `Miranda al Día`, `⚙️ Mi Perfil`, ubicación `Miranda de Ebro · Burgos` alineada a la izquierda y desplegable `✉️ Buzón` en texto limpio a la derecha.
- **Pie de página:** Barra azul con 4 iconos SVG vectoriales blancos (`Alertas`, `Ayudas`, `Miranda`, `Buzón`) y botón activo en `#3b82f6` sin borde blanco.
- **Sub-filtros y Fechas Reales:** Botón `Nuevos` con icono SVG en `Ayudas` y `Miranda`; `extraer_fecha_web()` en `actualizar_datos.py` extrae la fecha real de publicación en Ayuntamiento de Miranda y CD Mirandés.
- **Farmacia de Guardia Nativa (`💊 Farmacias`):** `obtener_farmacia_miranda()` guarda el turno diario en `contenido.json` y lo muestra en letra legible dentro de la propia ventana de la app sin enlaces externos diminutos.
- **Mi Perfil Limpio:** Eliminada la selección de localidad/pueblos cercanos (fijado en Miranda de Ebro) y añadido botón `🔄 Buscar última versión de la app`.
- **Estado de Datos:** 235 tarjetas activas (`Ayudas: 202`, `Alertas: 11`, `Mi Ciudad: 22`), 47 enlaces auditados, 0 caídos.

## Próximo Paso al Reanudar (`SW v68`)
1. Crear **Fine-grained Personal Access Token** en GitHub (`Contents: Read and write` solo sobre `escudo-ciudadano`).
2. Instalar la **Zona Admin Privada** en `index.html` (acceso con 5 toques en el logo del Puente de Carlos III o `?admin=1`, token guardado solo en `localStorage` del dispositivo):
   - Panel de salud del robot (`estado_robot.json`).
   - Formulario para publicar avisos urgentes en Miranda directo en `contenido.json`.
   - Listado para borrar avisos manuales con 1 toque.

---

# Estado Histórico Base (19/12/2026):
 PWA "Escudo Ciudadano"
**Última actualización:** 19/12/2026 - 14:20 (Hora España)

## 1. Datos clave y entorno
* **URL Pública (GitHub Pages):** https://github.io
* **Repositorio GitHub:** gaztelugatxe10/escudo-ciudadano (Rama: `main`, credenciales guardadas permanentemente en `~/.git-credentials`).
* **Carpeta local en Ubuntu:** `/home/aita/proyecto-app-ayuda`
* **Servidor local de pruebas:** `cd /home/aita/proyecto-app-ayuda && python3 -m http.server 8000` -> abrir `http://localhost:8000` (`Ctrl + Shift + R` para evitar caché).

## 2. Todo lo ya construido y funcionando en producción
* **Estructura limpia y Skill interno:** Carpeta antigua `app/` eliminada. Archivos activos en raíz: `index.html`, `contenido.json`, `actualizar_datos.py`, `sw.js`, `manifest.json`, `icono.svg`, `PROJECT_SKILL_ESCUDO_CIUDADANO.md` y `.github/workflows/`.
* **Robot automático cada 30 minutos (`actualizar_datos.py`):**
  * Guarda hora exacta de Madrid (`ultima_actualizacion`) y fecha `YYYY-MM-DD` por ítem.
  * Conecta en tiempo real con **AEMET** (avisos meteorológicos Burgos/Treviño) y **DGT DATEX2 v3.7** (incidencias de tráfico en Burgos, AP-1, N-1), reemplazando las alertas en tiempo real previas en cada ejecución.
  * Integra feeds oficiales de INCIBE, BOCyL, Datos Abiertos CyL y Ayuntamiento de Miranda de Ebro.
* **Diseño e Interfaz (`index.html`):**
  * **Adaptación universal:** En móvil ocupa el 100%; en PC/Tablet (`>= 520px`) ocupa el **100% del alto de pantalla** con ancho proporcional centrado (`clamp(360px, 54vh, 520px)`).
  * **Desplegable centrado tipo píldora:** `🆘 Teléfonos y ayudas rápidas ▾` debajo del buscador con rejilla 3x2 (**016 Violencia** el primero, `112/061`, `Policía/G.C.`, `Farmacias`, `017 Ciber`, `Robo Tarjeta`), ventanas emergentes con botón `✕` y `Cerrar ventana`.
  * **Barra inferior de 4 pestañas:** `Alertas`, `Ayudas`, `Ciudad` y `Buzón`, con **globitos rojos de novedades no leídas** (`localStorage`).
  * **Control de scroll y fechas:** Agrupación por **Hoy**, **Ayer**, **Esta semana** y **Anteriores**; fecha en español o **`Guía permanente`** en cada tarjeta; límite de 10 novedades recientes por vista + botón directo al **buscador global**; pie de página en negrita **`Última revisión: DD-MM-YY HH:MM`**.
* **Caché inteligente (`sw.js` v3):** Estrategia *Network-First* para `/`, `index.html` y `contenido.json`, con respaldo offline.

## 3. Próximos pasos acordados para la siguiente sesión
1. **Paso A (Prueba en móvil viejo):** Probar `https://github.io` en el teléfono viejo, verificar llamadas `tel:` e instalar como PWA en pantalla de inicio. (Nota de compatibilidad futura: Android 8+ / iOS 13+; en Android 7 o anterior usar Firefox).
2. **Modo Admin protegido (`?admin=1` + contraseña):** Panel secreto solo para el creador con semáforo de estado de cada fuente (`AEMET`, `DGT`, `BOCyL`, `INCIBE`, `Miranda`) y un botón **"📋 Copiar informe de fallo para IA"** que copie al portapapeles el error técnico exacto para pegarlo aquí y solucionarlo al instante.
3. **Clasificación automática por sección en `actualizar_datos.py`:** Enrutar noticias a `Alertas`, `Ayudas` o `Ciudad` según palabras clave del título (ej. cortes de calle/agua -> `Alertas`; subvenciones/becas -> `Ayudas`).
4. **Subfiltros por perfil en `Ayudas` (sin excluir a nadie):** Píldoras rápidas (`Todas`, `Hogar y Familia`, `Empleo y Autónomos`, `Campo y Empresas`).
5. **Etiqueta `⏳ Plazo abierto`** con detección de fecha límite en ayudas + **Botón `📲 Compartir` (WhatsApp)** en cada tarjeta + **Botón `📲 Instalar App`** en *Mi Perfil*.

## 4. Primer comando al retomar
Ejecutar en Ubuntu para comprobar que todo está sincronizado:
`cd /home/aita/proyecto-app-ayuda && git status && head -n 30 actualizar_datos.py`

## 5. Nota urgente detectada antes de cerrar (19/12/2026)
* **Enlaces de AEMET y DGT:** Corregir en `actualizar_datos.py` para que AEMET abra el mapa visual (`/es/eltiempo/prediccion/avisos`) en lugar del XML técnico, y DGT abra directamente `infocar.dgt.es/etraffic/` en lugar de la portada general `dgt.es`.

## 6. Mejoras de precisión de enlaces detectadas en pruebas reales (19/12/2026)
* **AEMET (ir al detalle de comarca, no al mapa nacional):** Extraer el código de zona de Burgos (`670901` Cordillera Cantábrica, `670902` Norte de Burgos / Miranda, `670904` Meseta, `670905` Ibérica de Burgos) y enlazar directamente al detalle de esa zona (`https://aemet.es<CODIGO>`) o provincia (`?w=hoy&p=6709`).
* **DGT (ir al punto exacto de la incidencia, no al mapa nacional):** Extraer `latitude` y `longitude` del `situationRecord` en `datex2_v37.xml` (además de `roadName` y `kilometerPoint`) para abrir el mapa centrado exactamente en ese punto kilométrico (o en `etraffic.dgt.es` con coordenadas / vista directa).

## 7. Regla de oro para la IA al generar código
* **Partir siempre las URLs largas en Python** (`'https://www.' + 'dominio.es/ruta'`) para que el navegador nunca las recorte al copiar y pegar en terminal.
* **Sincronizar antes de editar:** Hacer `git pull` al arrancar porque GitHub Actions actualiza `contenido.json` cada 30 min.
* **Versionar `sw.js`:** Subir `CACHE_NAME` (`v3` -> `v4`...) cuando haya cambios importantes en `index.html`.
* **Backup rápido en `/tmp/`:** Copiar el archivo a `/tmp/` antes de aplicar parches grandes.


## 8. Rol obligatorio de la IA en este proyecto (Socio Crítico)
* **Cuestionar y mejorar:** No limitarse a decir "sí"; analizar críticamente cada propuesta, detectar puntos débiles y ofrecer alternativas superiores.
* **Transparencia total en fallos:** Corregir cualquier error explicando qué ocurrió y por qué.
* **Herramienta propuesta pendiente:** Generar `estado_robot.json` en `actualizar_datos.py` para alimentar el semáforo de salud y el botón de copiar informe de error dentro del Modo Admin con contraseña.

## 9. Regla de agrupación inteligente implementada (19/12/2026)
* **AEMET agrupado por fenómeno y nivel:** Una sola tarjeta por fenómeno (ej. Vientos en 4 zonas, Nevadas en Ibérica).
* **DGT agrupado por carretera:** Una sola tarjeta por vía (`AP-1`, `N-1`, etc.) resumiendo todos los tramos con obras, cortes o accidentes y enlazando al punto GPS.

---

## Certificación de Seguridad en los 4 Perímetros (20/12/2026)
- **Estado certificado:** **CERTIFICACIÓN APROBADA (0 riesgos críticos / 0 riesgos altos)**:
  1. **PC Ubuntu + GitHub:** Llave SSH `Ed25519` cifrada con frase de paso AES-256, firma de commits `Verified` y cortafuegos `UFW` activo (`deny incoming`, puerto `8621` P2P/AceStream y Docker/WARP operativos).
  2. **CI/CD Supply Chain:** GitHub Actions fijado por hashes SHA-256 inmutables + `concurrency:` activo.
  3. **Motor de Datos SRE:** Escritura atómica (`os.replace`), auto-sanación, doble respaldo rotativo (`bak1`/`bak2`), límite de 250 ítems y cero registros `0001-01-01`.
  4. **Frontend & PWA:** CSP estricta, escudo anti-XSS (`escHtml` + `urlSegura`), buscador sin tildes, honeypot + rate-limit de 60s en Buzón y SW con validación JSON.

---

## Blindaje Total e Inmortalidad del Sistema (`SW v71` · 21/12/2026 20:45)
- **Cajas estancas y herencia automática (`actualizar_datos.py`):** Cada fuente (`AEMET`, `DGT`, `Miranda`) corre aislada; si una cae, se heredan datos válidos de `contenido.bak1.json`, límite de `180` tarjetas y purga de `backups/` >15 días.
- **Alarma automática y diagnóstico IA:** Freno de 2 fallos seguidos + aviso por correo cada 24 h si fallan enlaces oficiales + generación automática de `INFORME_FALLO_IA.txt`.
- **Seguridad `CSP` y modo sin cobertura (`sw.js v71`):** `img-src 'self' data:`, enlaces `noopener noreferrer` y caché completa de `contenido.json` y `estado_robot.json`.
- **Zona Admin Privada con contraseña:** 5 toques en el Puente de Carlos III, contraseña cifrada `SHA-256` local, botón `📋 Copiar informe completo para la IA`, `🔄 Forzar robot ahora` y publicación de avisos urgentes.
- **Despertador externo automático (`cron-job.org`):** Tarea `Robot Miranda al Día` activa (disparo directo `POST` a `workflow_dispatch` en `actualizar.yml` con cabecera `Authorization: Bearer [TOKEN_PRIVADO]`, `Accept: application/vnd.github+json` y cuerpo `{"ref":"main"}`; respuesta verificada `204 No Content`).

---

## Cierre Auditoría Forense y Despertador Externo (`SW v73` · 21/12/2026 23:35)
- **Despertador externo `cron-job.org` operativo:** Ejecución verificada cada 15 minutos (`204 No Content`) disparando `actualizar.yml` al segundo.
- **Descarga sin caché HTTP (`SW v73`):** `index.html` pide `contenido.json?t=Date.now()` con `cache: 'no-store'` y `sw.js` usa `ignoreSearch: true` para mantener el respaldo offline.
- **Auditoría forense completada:** Descartadas falsas alarmas y planificadas 4 mejoras quirúrgicas para próxima sesión (límite `2 MB` descarga Python, timeout `3,5 s` en `sw.js`, sal en contraseña Admin y lotes de `35` tarjetas en `Ayudas`).

---
## 📋 Plan Prioritario para Mañana (4 Mejoras Quirúrgicas · Auditoría Forense OpenCode -> `SW v74`)
1. **Límite estricto de descarga externa (`actualizar_datos.py`):** Añadir tope de `2 MB` (`resp.read(2 * 1024 * 1024)`) en todas las descargas HTTP/RSS/XML para evitar caídas por archivos gigantes o bombas XML.
2. **Tiempo de espera corto en red móvil lenta (`sw.js` -> `SW v74`):** Añadir `AbortController` con límite de `3,5 segundos` en `fetch` para que en zonas de cobertura 2G/3G mala salte al instante a la copia offline sin dejar pantalla cargando.
3. **Sal criptográfica (`salt`) en contraseña local de Zona Admin (`index.html`):** Guardar una sal aleatoria (`mad_admin_salt`) junto al hash `SHA-256` local y añadir casilla opcional *"Recordar clave GitHub en este móvil"*.
4. **Pintado ultrarrápido por lotes en hardware antiguo (`Redmi 7A`, `index.html`):** Limitar el renderizado inicial de la pestaña `Ayudas` a las **35 primeras tarjetas** con un botón **`Ver todas las ayudas restantes`** para fluidez instantánea (`<15 ms`).

---

## Hito Completado: Blindaje Total y Canales Ocultos del Ayuntamiento (`SW v81` · 22/12/2026)
- **Canales ocultos del Ayuntamiento de Miranda conectados (`actualizar_datos.py`):** Incorporadas ayudas y subvenciones municipales (`/tipo-documentacion/ayudas-y-subvenciones/`), ofertas de empleo público (`/tipo-documentacion/ofertas-de-empleo/`) y agenda cultural/eventos (`/evento-sitemap.xml`), subiendo `Mi Ciudad` a `34` elementos reales (`243` totales, `0` enlaces caídos).
- **Clasificación inclusiva al 300.000 % (`SW v80`):** Empresas locales, comercios, autónomos, pymes y asociaciones incluidos en `💰 Ayudas`; obras públicas separadas a `🚧 Obras`.
- **Blindaje forense completado (`SW v81`):** Tope estricto de `2 MB` en descargas de `actualizar_datos.py`, tiempo de espera máximo de `3,5 s` (`AbortController`) en `sw.js`, sal criptográfica (`mad_admin_salt`) en contraseña Admin y paginación ligera de `10` tarjetas iniciales para móviles antiguos.
- **Diseño visual congelado (`Regla #22`):** Cabecera compacta con Puente centrado sobre `Miranda al Día`, botones `⚙️ Mi Perfil` y `✉️ Buzón` ampliados, y etiqueta `👁️ Tamaño de letra y pantalla` ampliada.

---

# 🕵️ INFORME FORENSE A FUEGO — MIRANDA AL DÍA (SW v82 · 22/12/2026 06:41 CET)

## Estado Actual Guardado y Verificado
- **Versión activa en producción:** `SW v82` (`miranda-al-dia-v82`, commit `ed45b98` + robot automático corriendo cada 15 min).
- **Datos activos:** `251` elementos totales (`202` Ayudas, `42` Mi Ciudad, `7` Alertas), `250` enlaces únicos, `0` enlaces caídos.
- **Blindajes ya aplicados:** Tope de `2 MB` por descarga externa, caché normalizada sin `?t=...` + espera máxima `3,5 s` (`AbortController`) en `sw.js`, sal criptográfica (`mad_admin_salt`) en Zona Admin, canales ocultos del Ayuntamiento de Miranda conectados (`ayudas-y-subvenciones`, `ofertas-de-empleo`, `evento-sitemap.xml`) y diseño visual congelado (`Regla #22`).

---

## 🎯 Tareas Pendientes Prioritarias para la Próxima Sesión (`SW v83`)

1. **[CRÍTICO] Desambiguar enlaces de Alertas AEMET (`actualizar_datos.py`):**
   - **Problema:** Cuando AEMET Burgos tiene 2 avisos activos a la vez (ej. Niebla y Temperaturas), ambos usan la misma URL (`?w=hoy&p=6709`), lo que puede hacer que el deduplicador descarte el segundo aviso.
   - **Solución:** Añadir `#<fenomeno>` al final del enlace AEMET (`...&p=6709#niebla`) para dar identificador único a cada aviso sin alterar la página oficial de destino.

2. **[ALTO] Saneamiento doble de entidades HTML en títulos (`actualizar_datos.py`):**
   - **Problema:** Algunos títulos oficiales traen doble codificación (`&amp;#8211;`, `&hellip;`, ` `).
   - **Solución:** Aplicar doble `html.unescape(html.unescape(titulo)).replace(' ', ' ').strip()`.

3. **[ALTO] Revisar fallo en filtros detectado por el creador + depuración quirúrgica (`index.html`):**
   - **Punto A (Fallo reportado por el creador):** Inspeccionar en vivo el filtro señalado por el creador antes de tocar nada.
   - **Punto B (`Ayudas -> 👵 Mayores`):** Quitar `asociaci|entidad|cultura|deporte` de `Mayores` (para que `Mayores` muestre solo dependencia, residencias, teleasistencia y pensiones) y mover esos términos a `💼 Empleo` (manteniendo la inclusión total `Regla #21` y el diseño congelado `Regla #22`).
   - **Punto C (`Miranda -> 💰 Ayudas` vs `🎭 Cultura`):** Sacar la palabra suelta `curso` de `Ayudas` en `detectarSubMiranda` (dejando `formaci[oó]n|beca|empleo|subvenci|ayuda|bono|empresa|comercio|oposici[oó]n|proceso selectivo`) para que talleres de ocio como *Curso de fotografía digital* caigan en `🎭 Cultura`.

---

## 📌 Orden de Arranque en la Próxima Sesión
1. Leer este informe: `cat ~/Escritorio/INFORME_FORENSE_PENDIENTE_V83.md`
2. Preguntar al creador cuál es el fallo concreto que vio en los filtros e inspeccionar las líneas exactas antes de parchear (`Regla de Fuego #4`).

---

## Regla de Fuego #23 — Diccionario Oficial de Equivalencias Internas (Cero Cruces de Nombres)
Para que nunca se cruce ninguna categoría, botón ni preferencia entre lo que ve el vecino en pantalla y lo que usa el código interno (`contenido.json`, `index.html`, `actualizar_datos.py`), se respetarán siempre estas 4 equivalencias exactas:
1. **`Miranda`** *(en pantalla)* = **`'Mi Ciudad'`** *(en `contenido.json` y en `index.html`)*.
2. **`Trámites`** *(en pantalla)* = **`'Guías'`** *(en el código interno de `index.html` y en las preferencias de `Mi Perfil`)*.
3. **`⚡ Energía`** *(5º botón de `Ayudas`)* = **`'energia'`** *(sin tilde en el código interno, y agrupa tanto energía como becas/estudios)*.
4. **`⚽ Mirandés`** *(5º botón de `Miranda`)* = **`'mirandes'`** *(sin tilde en el código interno)*.

---

## Regla de Fuego #24 — Motor Semántico Ponderado (v90) y Cero Transferencias Internas
1. **Clasificación desde origen (`actualizar_datos.py`):** Cada ficha se clasifica por bloques temáticos ponderados (**título x3 + descripción x1**), con umbral mínimo de **3 puntos** para `'familia'` y `'empleo'`, y **2 puntos** para `'vivienda'`, `'mayores'` y `'energia'`.
2. **Barreras cruzadas:** Las ayudas agrarias, ganaderas, forestales o empresariales no entran en `'familia'` ni en `'empleo'` (se consultan en `'Nuevos'`), y las becas escolares/universitarias no entran en `'empleo'`.
3. **Filtro ciudadano:** Se descartan en origen transferencias exclusivas entre administraciones (fondos a ayuntamientos, diputaciones o mancomunidades) y copias duplicadas en inglés.
4. **Identidad visual instalada (`manifest.json` + `icono.svg`):** Nombre corto `'Miranda'` e icono del **Puente de Carlos III** blanco sobre azul `#2563eb`.

---

## Regla de Fuego #25 — Auditoría Profunda del Cuerpo Web y Candado Anti-Pantalla Blanca (v101)
1. **Lectura interior obligatoria (`auditar_web_item`):** El robot entra en el cuerpo real de cada convocatoria para verificar la fecha límite de solicitud (`¿Qué plazo tengo para solicitarlo?`), descartar convocatorias con plazo cerrado o restringidas a personal interno de la Administración/SACyL, y mostrar `⏳ Plazo hasta DD/MM/AAAA` en la tarjeta.
2. **Estrategia Red-Primero (`sw.js`):** El trabajador de servicio descarga siempre primero la página nueva desde internet y solo usa la caché local si no hay cobertura, evitando pantallas blancas atrapadas en Firefox o Android.
3. **Gancho automático de integridad (`.git/hooks/pre-commit` y `pre-push`):** Bloquea automáticamente cualquier subida si `index.html` (<1.400 líneas), `sw.js` (<20 líneas), `actualizar_datos.py` (<350 líneas) o `contenido.json` estuvieran recortados o vacíos.

### Cierre verificado v101 (22-12-2026 15:26)
- Producción activa en `v101` con Auditoría Profunda del Cuerpo Web (`56` tarjetas vigentes, `0` caídos), `sw.js` Red-Primero y ganchos `.git/hooks` activos.

## Estado Final Certificado (v127)
- **Cabecera:** 5 emblemas mirandeses troquelados en blanco (Ermita de San Juan del Monte, Castillo de Miranda, Puente de Carlos III, Ferrocarril Histórico y Escudo triangular oficial del CD Mirandés), título `Miranda al Día` y botones `Buzón` (izq) + `Mi Perfil` (der).
- **Barra inferior (4 secciones con iconos SVG blancos):** `Urgencias` (`016` primero, `112/061`, `Farmacias de Guardia`, `Policía Local + Nacional + Guardia Civil`, `Tren/Bus`, `Paro SEPE`, botón `Compartir por WhatsApp` con llamadas directas y `⬆️ Subir arriba`), `Alertas`, `Ayudas` y `Miranda`.
- **Motor autónomo y Centinela:** `actualizar_datos.py` (cajas estancas) + `centinela_check.py` (alerta directa a Tuta Mail si falla cualquier fuente o enlace).


## Punto de Reanudación Certificado — v130 (2026-12-23_1106 CET)
- **Versión en producción (`sw.js` e `index.html`):** `v130` (commit `71b9c62`, verificada con `node --check`).
- **Sección `Miranda -> 🎓 Educación` (`centros_educacion.js`):** Sustituye el antiguo botón `🚧 Obras` (cuyo contenido pasa íntegro a `ℹ️ Info Local`) y muestra el listado por etapas de los **18 centros educativos reales de Miranda de Ebro** (*Escuelas Infantiles 0–3 años*, *Colegios*, *Institutos y FP*, *Idiomas, Música y Adultos*). Al pulsar cualquier centro se abre su ficha individual con dirección, horario, teléfono clicable, correo clicable, web oficial verificada, compartir por WhatsApp, noticias del curso o frase cordial si no publica información abierta, y botón `✕ Cerrar ficha`.
- **Sección `Ayudas`:** Primer botón cuadrado como `🔄 Continuas` (antes `🔄 Todo el año`) para respirar en vista *Grande*.
- **Pendiente para la próxima sesión:** 1) Revisar en vivo `Miranda -> 🎓 Educación` y ajustar cualquier detalle visual si hace falta; 2) Realizar el **simulacro de alerta del Centinela de Salud** (`centinela_check.py` + Tuta Mail).

---
## ACTUALIZACIÓN NOCHE 23–24 DICIEMBRE 2026 (VERSIÓN v137)
- **Estado actual:** Versión `v137` sincronizada en `index.html`, `sw.js`, `centros_educacion.js` y `actualizar_datos.py`. `159` elementos únicos en `contenido.json` (`0` duplicados, `0` enlaces caídos).
- **Auditoría completa de `educa.jcyl.es` (Educacyl):**
  - Se auditaron página a página los sitemaps de `Familias`, `Alumnado`, `FP`, `Adultos` y `DP Burgos`, descartando contenido caducado (`2005–2023`), exclusivo de otras provincias o interno de docentes.
  - Conectados en `actualizar_datos.py` los **3 canales RSS oficiales de Educacyl** (`Canal 5 Noticias`, `Canal 2820 BOCyL`, `Canal 8724 Concursos y Premios`) con filtro de frescura (`<= 45 días`), filtro anti-docentes (`interin`, `oposicion`, `traslado`, `inspector`, `aisi`, etc.) y deduplicación por `vistos_ed`.
- **Mejoras en `Miranda -> 🎓 Educación` (`centros_educacion.js`):**
  - Añadida etiqueta visual **`Público` / `Concertado` / `Privado`** en cada fila del listado de los 19 centros de Miranda antes de abrir su ficha.
  - Conexión automática entre `Ayudas` / `Educacyl` y la ficha de cada centro correspondiente respetando su titularidad real (solo públicos para comedor público, madrugadores y transporte; públicos y concertados para RELEO PLUS, becas Bach/FP y AMPAS; escuelas infantiles 0–3 años para gratuidad/comedor 0–3; adultos/FP para PEAC, ESPA/ESPAD, FP Virtual y Oferta Modular).
  - Respaldo universal `item.accion || 'Ver en fuente oficial ↗'` en `renderTarjeta` (`index.html`) para que todas las tarjetas de centros muestren siempre su botón de enlace oficial.
- **Nuevas reglas de oro incorporadas hoy:**
  1. **Inspección de contenido real antes de decidir:** No juzgar URLs de portales públicos solo por el título o `lastmod`; leer su texto real para detectar folletos antiguos o convocatorias cerradas.
  2. **Contrato completo de tarjeta en JS:** Toda tarjeta generada dinámicamente en JavaScript debe incluir `titulo`, `descripcion`, `enlace`, `fuente`, `categoria` y `accion`.
  3. **Ritmo estricto:** Cero bloques de código mientras debatimos; un único bloque pendiente por turno y máxima brevedad.


---
## Cierre de Sesión (27/12/2026 · v184) y Protocolo Directo de Trabajo con el Creador

### 1. Cómo trabajar conmigo (Reglas de oro para arrancar al 100 % desde el primer mensaje)
- **Debate primero, código después:** Mientras estamos hablando o pidiendo opinión crítica, **NO dar bloques de código ni modificar archivos** hasta recibir luz verde explícita.
- **Modo Crítico Total 360°:** Cero complacencia. Analizar fallos reales, riesgos ocultos y proponer mejoras concretas antes de actuar.
- **Lectura completa obligatoria:** El Robot y el Juez deben leer **el texto completo** de cada ficha antes de decidir si es válida y en qué botón va; nunca juzgar solo por el título ni arrastrar etiquetas viejas del almacén.
- **Bloques cortos y blindados:** Máximo ~35–40 líneas por comando, siempre con respaldo en `/tmp/`, `assert` antes de reemplazar, y URLs construidas por trozos (`'/'.join()`) para que el editor no recorte el `www.`.
- **Equipo completo:** Apoyarse en **OpenCode (`Auditor · Fusion`, solo lectura)** para auditorías críticas de seguridad, arquitectura y compatibilidad cuando aporte valor.

### 2. Logros consolidados hoy (hasta v184)
- **Cabecera:** Icono blanco del tiempo + **temperatura actual en tiempo real** en Miranda de Ebro.
- **Pipeline Robot + Escudo + Juez (`v178`–`v180`):** Doble lectura completa del texto web real (`_texto_completo`), deduplicación semántica por entidades duras y bigramas, regeneración limpia de recursos fijos y `0` enlaces caídos.
- **Orden en pantalla:** 1º Novedades (últimos 3 días) -> 2º Continuas -> 3º Relleno día a día debajo de Continuas hasta llegar al **mínimo garantizado de 4 novedades**.
- **Interfaz y Compatibilidad (`v181`–`v184`):** Vuelta a **rejilla `2x3` 100 % uniforme** (6 botones en `Ayudas` y 6 en `Miranda`, misma letra y altura), Banco de España eliminado, y **`0` operadores modernos (`?.` / `??`)** para compatibilidad **100 % real desde Android 7.0 sin actualizar (Chrome 55+)**, iPhone/iPad (iOS 12.2+), Huawei/HarmonyOS y PC.
- **Guía Ciudadana:** Generada en PDF listo para descarga/impresión (`Guia_Miranda_al_Dia.pdf`).

### 3. Pendiente prioritario para la próxima sesión
1. **Globitos (`sbadge`) en los botones `2x3`:** Revisar por qué no se muestran los contadores/globitos en los botones `2x3` (`sb-*` / `sb-m-*`) y activarlos limpios.
2. **Integración en la app (`v185`):** Meter dentro de `index.html` la **Guía Ciudadana completa con ejemplos y pasos de instalación por dispositivo** + los botones directos **Compartir Miranda al Día** e **Instalar App**.
3. **Seguridad PC Ubuntu:** Revisar llaves SSH (`~/.ssh/`) y credenciales Git locales.
