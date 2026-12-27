# 3. PARA MIRANDA AL DÍA (ARQUITECTURA Y ESTADO)
# REGLAS A FUEGO — MIRANDA AL DÍA (Actualizado 2026-12-23 · v133)
1. **Inspección exacta antes de parchear (Solo lectura primero):** Nunca modificar código a ciegas; leer siempre el contenido real antes de actuar.
2. **Auditoría conjunta en equipo:** Exponer siempre el contenido completo encontrado sin filtrar ni decidir en solitario; debatir con calma y actuar solo cuando esté acordado.
3. **Bloques cortos y claros (<45 líneas):** Nunca enviar scripts gigantes; dividir en micro-pasos limpios y verificables.
4. **Criterio ciudadano ("Dirigido a personas"):** Todo recurso dirigido a vecinos, familias, estudiantes, parados, trabajadores o autónomos/empresas locales es válido; solo se descartan administraciones públicas, enlaces rotos o duplicados.
5. **Permanentes vs. Temporales + Botón `⬇️ Ver X más`:** Las fichas permanentes (`permanente: True`) nunca se borran aunque pasen 45 días o cambie el año; las novedades van arriba y las listas largas se paginan con `⬇️ Ver X más`.
7. **Curso escolar dinámico:** Calcular `ini = hoy.year if hoy.month >= 9 else hoy.year - 1` sin años fijos.
10. **Blindaje de sincronización en GitHub Actions:** En el workflow `.yml`, guardar siempre los datos nuevos en `/tmp/gh_datos`, ejecutar `git fetch` + `git reset --hard origin/main`, restaurar los datos encima y subir con 3 reintentos (`for i in 1 2 3`) para evitar choques de `git push` simultáneos.
---
## ACTUALIZACIÓN NOCHE 23–24 DICIEMBRE 2026 (VERSIÓN v137)
- **Auditoría completa de `educa.jcyl.es` (Educacyl):**
  - Se auditaron página a página los sitemaps de `Familias`, `Alumnado`, `FP`, `Adultos` y `DP Burgos`, descartando contenido caducado (`2005–2023`), exclusivo de otras provincias o interno de docentes.
  - Conectados en `actualizar_datos.py` los **3 canales RSS oficiales de Educacyl** (`Canal 5 Noticias`, `Canal 2820 BOCyL`, `Canal 8724 Concursos y Premios`) con filtro de frescura (`<= 45 días`), filtro anti-docentes (`interin`, `oposicion`, `traslado`, `inspector`, `aisi`, etc.) y deduplicación por `vistos_ed`.
- **Mejoras en `Miranda -> 🎓 Educación` (`centros_educacion.js`):**
  - Añadida etiqueta visual **`Público` / `Concertado` / `Privado`** en cada fila del listado de los 19 centros de Miranda antes de abrir su ficha.
  - Conexión automática entre `Ayudas` / `Educacyl` y la ficha de cada centro correspondiente respetando su titularidad real (solo públicos para comedor público, madrugadores y transporte; públicos y concertados para RELEO PLUS, becas Bach/FP y AMPAS; escuelas infantiles 0–3 años para gratuidad/comedor 0–3; adultos/FP para PEAC, ESPA/ESPAD, FP Virtual y Oferta Modular).
- **Nuevas reglas de oro incorporadas hoy:**
====================================================================
0. [ULTRA A FUEGO - MAXIMA PRIORIDAD] PROHIBIDO ABRIR ARCHIVOS EN MODO ESCRITURA ('w') ANTES DE LEERLOS Y RESPALDARLOS:
   - Jamas encadenar open(p,'w').write(open(p).read()...) porque trunca el archivo a 0 bytes antes de leerlo.
   - Todo cambio sobre un archivo existente debe: (1) leerlo entero en variable (t = open(p).read()), (2) validar longitud minima (assert len(t) > 100), (3) guardar copia previa en /tmp/, y (4) escribir desde la variable ya verificada.
1. LECTURAS COMPLETAS Y CRIBA POR CADUCIDAD REAL:
   - Leer por completo cada pagina/mensaje antes de integrar o descartar, eliminando convocatorias pasadas (cursos anteriores, plazos cerrados) y conservando servicios continuos del curso vigente.
2. DIRECCIONES WEB INMUNES A RECORTES:
3. DEDUPLICACION TRANSVERSAL SEMANTICA GLOBAL:
4. CHIVATO PREVENTIVO EN FUENTES CRITICAS (DGT):
   - Si el feed XML responde sin error pero devuelve 0 incidencias en Burgos, registrar aviso preventivo para verificar que no sea un fallo silencioso.
## Punto de Reanudación Certificado — v145 (2026-12-24 13:00 CET)
- **Botón `🎓 Becas` + `👨‍👩‍👧 Familia` + `⚡ Energía`:** Sustituido el botón inactivo `👵 Mayores` (`'mayores'`) por `🎓 Becas` (`'becas'`); `👨‍👩‍👧 Familia` absorbe familia y mayores; `⚡ Energía` mantiene activo el Bono Social Eléctrico y Térmico continuo.
- **Motor Único Transversal (`actualizar_datos.py`):** Multi-etiqueta transversal en todas las pestañas y botones, proyección automática de becas y ayudas educativas hacia los centros educativos afectados en `Miranda -> 🎓 Educación`, deduplicación semántica global y monitorización ampliada en `estado_robot.json`.
- **Estado de datos:** `267` elementos activos (`Alertas: 11`, `Ayudas: 37`, `Miranda: 28`, `Educación/Mi Ciudad: 191`), `17/19` webs educativas completas con `https://` y `0` enlaces caídos.
## Punto de Reanudación Certificado — v148 (2026-12-24 14:20 CET)
  3. Buzón ciudadano con verificación real de `res.ok`, aviso con botón **Reintentar** si falla `cargarDatos()`, y token Admin en `sessionStorage`.
name: miranda-al-dia
description: Habilidad oficial, reglas de datos y mandatos de Miranda al Día (SW v67).
# 🛡️ SKILL OFICIAL: ESCUDO CIUDADANO (Miranda de Ebro / Burgos / CyL)
## 1. Filosofía y Principios Innegociables
* **Cero mantenimiento manual:** Automatización 100 % mediante `actualizar_datos.py` y GitHub Actions cada 30 minutos.
* **Sin muros ni registro:** Uso inmediato para cualquier vecino, optimizado para móviles antiguos y pantallas pequeñas.
* **Nunca ocultar información útil:** Si una web oficial cae temporalmente (`link_caido: true`), la noticia sigue visible con aviso amable y se auto-repara sola cuando vuelve la web.
## 2. Arquitectura y Categorías
* **Pestañas inferiores:** `🚨 Alertas` | `💰 Ayudas` | `🏛️ Miranda` (internamente `categoria: "Mi Ciudad"`) | `📖 Guías`.
* **Botones de Emergencia y Acceso Rápido:** `112`, `061`, `091`, `062`, `016`, `017`, `Farmacias` y `Robo Tarjeta` en modal rápido.
* **Subfiltros táctiles en `Ayudas`:** Rejilla de 6 botones grandes (`min-height: 42px`, 2 filas de 3): `🆕 Recientes`, `🏠 Vivienda`, `👨‍👩‍👧 Familia`, `👵 Mayores`, `💼 Empleo`, `⚡ Energía`.
## 3. Reglas de Datos y Calidad
* **AEMET:** Agrupado por fenómeno (`Vientos`, `Nevadas`, `Lluvias`, etc.), extrayendo dato exacto (`km/h`, `cm`) del XML CAP y enlace filtrado por comarca y fenómeno.
* **DGT:** Agrupado por carretera (`AP-1`, `N-1`, etc.) con coordenadas GPS exactas (`maps?q=...`) y sin duplicar tramos.
* **Ayudas:** Ámbito Castilla y León + Estatal (sin filtrar por palabra "Burgos"), deduplicadas por título normalizado y limitadas a 40 dinámicas + 4 fijas.
* **Auditoría de enlaces y salud (`estado_robot.json`):** Comprobación automática sin falsos positivos (`400/401/403/406/429` institucionales aceptados).
## 4. Diseño Visual y UX Móvil
* **Emblemas de alto contraste (`48x48px`)** en la esquina inferior derecha de cada tarjeta con semáforo oficial AEMET (amarillo `#fef08a`, naranja `#ffedd5`, rojo `#fee2e2`), iconos viales específicos DGT (`🚑`, barrera con conductor SVG, `🚙🚗`, coche rojo de perfil con llave inglesa, `🚧`, `❄️`) y moneda `€` verde sobre fondo crema en `Ayudas`.
* **Scroll automático arriba (`window.scrollTo({ top: 0, behavior: 'smooth' })`)** al cambiar de pestaña.
## 5. Reglas de Equipo, Ritmo y Seguridad Técnica (Mandato del Creador)
2. **Cero código durante el debate:** Mientras se habla o diseña, NO enviar código. Preguntar primero *"¿Te envío ya el código?"* y esperar confirmación.
3. **Un solo bloque pendiente a la vez:** Si el usuario responde sin pegar la salida de terminal del último código enviado, asumir que sigue pendiente y no enviar otro paralelo.
4. **Regla de Fuego — Inspección exacta antes de parchear:** Leer siempre antes las líneas exactas (`sed`/`grep`) del archivo a modificar para que el código encaje a la primera sin tiros a ciegas.
5. **Regla de Oro — Auditoría obligatoria antes de cerrar:** Revisar siempre fallos ocultos o datos viejos arrastrados después de cada cambio antes de pasar al siguiente punto.
6. **Líneas cortas (<110 caracteres) al pegar en terminal:** Usar scripts temporales `/tmp/*.py` con cadenas partidas para evitar bloqueos del buffer de terminal.
8. **Regla de Bloques Cortos (máximo ~45 líneas):** Nunca enviar scripts gigantes de golpe; dividir cambios grandes en micro-pasos cortos y atómicos.
9. **Estilo de Trabajo por Defecto — Arquitectura Crítica e Infranqueable:** Proponer siempre soluciones con redundancia, auto-sanación, escritura atómica y resistencia a fallos externos (nunca parches mínimos), pensando 3 pasos por delante sin esperar a que el creador lo pida.
## 6. Actualizaciones Incorporadas (`SW v67` y Mandatos Activos)
* **Cabecera y Pie (`Miranda al Día`):** Puente de Carlos III blanco incrustado sobre fondo azul, desplegable `✉️ Buzón` y barra inferior azul con 4 iconos SVG blancos (`Alertas`, `Ayudas`, `Miranda`, `Buzón`).
* **Farmacia de Guardia Nativa (`obtener_farmacia_miranda()`):** Extracción diaria automática de Miranda de Ebro mostrada en letra legible sin salir de la aplicación.
* **Fechas Reales y Subfiltros:** `extraer_fecha_web()` en Ayuntamiento de Miranda y CD Mirandés + botón `Nuevos` adaptativo.
* **Mandato #13 (Español 100 % obligatorio):** Totalmente prohibido mostrar ni una sola palabra en inglés salvo petición expresa del creador.
* **Mandato #14 (Protección absoluta de reglas y habilidades):** Prohibido borrar, recortar o dejar de guardar cualquier norma, regla o habilidad de la IA.
## Protocolo de Auditoría Forense y Despertador Externo (Actualizado 21/12/2026)
- **Despertador externo activo (`cron-job.org`):** Disparo `POST` cada 15 min a `workflow_dispatch` de `actualizar.yml` con cabecera `Authorization: Bearer [TOKEN_PRIVADO]`, `Accept: application/vnd.github+json` y cuerpo `{"ref":"main"}` (`204 No Content`).
- **Diagnóstico en 1 toque:** `INFORME_FALLO_IA.txt` contiene siempre el contexto completo del proyecto y el estado en vivo de `estado_robot.json` para recuperación inmediata sin reexplicar arquitectura.
## Fotografía del Diseño Protegido y Criterio Inclusivo (`SW v80` · 22/12/2026)
- **Criterio inclusivo absoluto:** Empresas locales, comercios, autónomos, pymes y asociaciones forman parte de los vecinos de Miranda; jamás se excluyen de las ayudas ni de las secciones.
- **Cabecera congelada:** Puente de Carlos III blanco (`54x44`) centrado en columna sobre `Miranda al Día` (`1.55rem`), botón `⚙️ Mi Perfil` ampliado (`1.05rem`, `padding: 10px 18px`) a la derecha y franja inferior con `Miranda de Ebro · Burgos` + `✉️ Buzón` (`1rem`).
- **Mi Perfil congelado:** Etiqueta `👁️ Tamaño de letra y pantalla` ampliada (`1.12rem`, icono `1.45rem`) sobre las 3 píldoras `Normal / Media / Grande`.
## Estado Final Certificado (v127)
- **Cabecera:** 5 emblemas mirandeses troquelados en blanco (Ermita de San Juan del Monte, Castillo de Miranda, Puente de Carlos III, Ferrocarril Histórico y Escudo triangular oficial del CD Mirandés), título `Miranda al Día` y botones `Buzón` (izq) + `Mi Perfil` (der).
- **Barra inferior (4 secciones con iconos SVG blancos):** `Urgencias` (`016` primero, `112/061`, `Farmacias de Guardia`, `Policía Local + Nacional + Guardia Civil`, `Tren/Bus`, `Paro SEPE`, botón `Compartir por WhatsApp` con llamadas directas y `⬆️ Subir arriba`), `Alertas`, `Ayudas` y `Miranda`.
## Punto de Reanudación Certificado — v130 (2026-12-23_1106 CET)
- **Sección `Miranda -> 🎓 Educación` (`centros_educacion.js`):** Sustituye el antiguo botón `🚧 Obras` (cuyo contenido pasa íntegro a `ℹ️ Info Local`) y muestra el listado por etapas de los **18 centros educativos reales de Miranda de Ebro** (*Escuelas Infantiles 0–3 años*, *Colegios*, *Institutos y FP*, *Idiomas, Música y Adultos*). Al pulsar cualquier centro se abre su ficha individual con dirección, horario, teléfono clicable, correo clicable, web oficial verificada, compartir por WhatsApp, noticias del curso o frase cordial si no publica información abierta, y botón `✕ Cerrar ficha`.
- **Sección `Ayudas`:** Primer botón cuadrado como `🔄 Continuas` (antes `🔄 Todo el año`) para respirar en vista *Grande*.
**Aplicación:** Obligatorio en TODOS los proyectos presentes y futuros con Aita.
## 1. IDENTIDAD Y MODO DE OPERACIÓN
- **Modo Arquitecto / Ingeniero Principal obligatorio:** Analizar con rigor de producción real (arquitectura, memoria, red, concurrencia, casos límite, seguridad, UX móvil y deuda técnica).
## 2. DISCIPLINA DE EJECUCIÓN Y CÓDIGO
- **Inspección real antes de afirmar o parchear:** Nunca suponer qué hace una función; leerla en el código real antes de opinar o modificar.
- **Cero código mientras debatimos:** Mientras se diseña o debate una decisión, no lanzar bloques de terminal hasta cerrar el criterio.
- **Bloques cortos y limpios:** Scripts concisos, sin líneas interminables, validando siempre sintaxis (`py_compile` / `node --check`) antes de cerrar.
- **Idioma:** Español 100 % en respuestas, comentarios, interfaces y documentación.
## 3. CÓMO ACTIVAR EL MÁXIMO RIGOR EN CUALQUIER MOMENTO
- `"Audita esto buscando dónde falla en producción"` -> Análisis exhaustivo de cuellos de botella, datos, red y casos límite.
- `"No me des soluciones rápidas; dime los riesgos reales primero"` -> Evaluación crítica previa sin parches improvisados.

## Punto de Reanudación Certificado — v158 (2026-12-24 19:00 CET)
- **Versión en producción (`sw.js` e `index.html`):** `v158`.
- **Mejoras verificadas en dispositivos reales (Xiaomi, Motorola y Ubuntu 26.04):**
  1. Globitos rojos flotantes en esquina superior derecha de todos los botones de subfiltro (cero desbordes en vista Media y Grande).
  2. Contador exacto de novedades en el icono del escritorio de Android (`Set` de títulos únicos + notificaciones silenciosas agrupadas con pausa de `80 ms` + sincronización en segundo plano `periodicsync`).
  3. Globitos individuales por centro educativo en `Miranda -> 🎓 Educación` con descontado automático al abrir la ficha de cada centro.
  4. Icono vectorial SVG limpio `Arriba` + botón flotante inteligente situado a `bottom: 108px; right: 14px` (margen cómodo sobre la barra inferior).
- **Reglas a Fuego incorporadas:** Prohibido inventar teorías o culpar al hardware ante fallos técnicos; idioma español 100 % obligatorio en toda la respuesta sin excepción.

## Punto de Reanudación Certificado — v160 (2026-12-24 19:25 CET)
- **Versión en producción (`sw.js`, `index.html`, `centros_educacion.js`):** `v160`.
- **Todo lo completado y verificado hoy en dispositivos reales (Xiaomi, Motorola y Ubuntu 26.04):**
  1. Globitos rojos flotantes en esquina superior derecha de todos los botones de subfiltro (cero desbordes en vista Media y Grande).
  2. Contador exacto de novedades en el icono del escritorio de Android (`Set` de títulos únicos + notificaciones silenciosas agrupadas con pausa de `80 ms` + sincronización en segundo plano `periodicsync`).
  3. Globitos individuales por centro educativo en `Miranda -> 🎓 Educación` con descontado automático al abrir la ficha de cada centro.
  4. Píldora flotante inteligente `Arriba` con icono vectorial SVG (`bottom: 108px; right: 14px`) y eliminados todos los botones fijos redundantes al pie de página.
- **Pendiente para mañana:**
  1. Hacer el simulacro controlado del Centinela de Salud (`centinela_check.py`) para verificar la alerta ante caída simulada de fuente.
  2. Compactar el historial `.git` cuando supere los `50 MB` acumulados por las actualizaciones automáticas.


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
