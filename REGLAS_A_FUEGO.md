# REGLAS A FUEGO — MIRANDA AL DÍA (Actualizado 2026-12-23 · v133)

1. **Inspección exacta antes de parchear (Solo lectura primero):** Nunca modificar código a ciegas; leer siempre el contenido real antes de actuar.
2. **Auditoría conjunta en equipo:** Exponer siempre el contenido completo encontrado sin filtrar ni decidir en solitario; debatir con calma y actuar solo cuando esté acordado.
3. **Bloques cortos y claros (<45 líneas):** Nunca enviar scripts gigantes; dividir en micro-pasos limpios y verificables.
4. **Criterio ciudadano ("Dirigido a personas"):** Todo recurso dirigido a vecinos, familias, estudiantes, parados, trabajadores o autónomos/empresas locales es válido; solo se descartan administraciones públicas, enlaces rotos o duplicados.
5. **Permanentes vs. Temporales + Botón `⬇️ Ver X más`:** Las fichas permanentes (`permanente: True`) nunca se borran aunque pasen 45 días o cambie el año; las novedades van arriba y las listas largas se paginan con `⬇️ Ver X más`.
6. **Protección Anti-Ráfagas HTTP:** Guardar URLs fijas verificadas para recursos permanentes y hacer solo 1 petición ligera al `/feed/` (con filtro `<= 45 días` y respaldo `contenido.bak1.json`).
7. **Curso escolar dinámico:** Calcular `ini = hoy.year if hoy.month >= 9 else hoy.year - 1` sin años fijos.
8. **Sincronización Git completa:** Incluir siempre `contenido.bak1.json` y `contenido.bak2.json` en `git add` antes de `git pull` / `git push`.
9. **Protección intocable del Escritorio:** Jamás borrar, mover ni sobrescribir archivos `.md`, `.zip` o documentos del Escritorio del usuario.
10. **Blindaje de sincronización en GitHub Actions:** En el workflow `.yml`, guardar siempre los datos nuevos en `/tmp/gh_datos`, ejecutar `git fetch` + `git reset --hard origin/main`, restaurar los datos encima y subir con 3 reintentos (`for i in 1 2 3`) para evitar choques de `git push` simultáneos.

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

====================================================================
REGLA ULTRA A FUEGO #0 Y REGLAS DE ARQUITECTURA (2026-12-24 · v143)
====================================================================
0. [ULTRA A FUEGO - MAXIMA PRIORIDAD] PROHIBIDO ABRIR ARCHIVOS EN MODO ESCRITURA ('w') ANTES DE LEERLOS Y RESPALDARLOS:
   - Jamas encadenar open(p,'w').write(open(p).read()...) porque trunca el archivo a 0 bytes antes de leerlo.
   - Todo cambio sobre un archivo existente debe: (1) leerlo entero en variable (t = open(p).read()), (2) validar longitud minima (assert len(t) > 100), (3) guardar copia previa en /tmp/, y (4) escribir desde la variable ya verificada.
1. LECTURAS COMPLETAS Y CRIBA POR CADUCIDAD REAL:
   - Leer por completo cada pagina/mensaje antes de integrar o descartar, eliminando convocatorias pasadas (cursos anteriores, plazos cerrados) y conservando servicios continuos del curso vigente.
2. DIRECCIONES WEB INMUNES A RECORTES:
   - Construir toda URL larga por union de segmentos ('/'.join(...)) para evitar cortes en chat o terminal.
3. DEDUPLICACION TRANSVERSAL SEMANTICA GLOBAL:
   - Cruzar URL y huella normalizada (encabezado + cuerpo limpio) entre Alertas, Ayudas, Miranda y Educacion en todas las secciones y botones.
4. CHIVATO PREVENTIVO EN FUENTES CRITICAS (DGT):
   - Si el feed XML responde sin error pero devuelve 0 incidencias en Burgos, registrar aviso preventivo para verificar que no sea un fallo silencioso.

## Punto de Reanudación Certificado — v145 (2026-12-24 13:00 CET)
- **Versión en producción (`sw.js` e `index.html`):** `v145` (commit `fe4914f`).
- **Botón `🎓 Becas` + `👨‍👩‍👧 Familia` + `⚡ Energía`:** Sustituido el botón inactivo `👵 Mayores` (`'mayores'`) por `🎓 Becas` (`'becas'`); `👨‍👩‍👧 Familia` absorbe familia y mayores; `⚡ Energía` mantiene activo el Bono Social Eléctrico y Térmico continuo.
- **Motor Único Transversal (`actualizar_datos.py`):** Multi-etiqueta transversal en todas las pestañas y botones, proyección automática de becas y ayudas educativas hacia los centros educativos afectados en `Miranda -> 🎓 Educación`, deduplicación semántica global y monitorización ampliada en `estado_robot.json`.
- **Estado de datos:** `267` elementos activos (`Alertas: 11`, `Ayudas: 37`, `Miranda: 28`, `Educación/Mi Ciudad: 191`), `17/19` webs educativas completas con `https://` y `0` enlaces caídos.

## Punto de Reanudación Certificado — v148 (2026-12-24 14:20 CET)
- **Versión en producción (`sw.js` e `index.html`):** `v148` (commit `6b3680e`).
- **Auditoría OpenCode completada y aplicada:**
  1. Reparadas las 17 URLs `https://` de `centros_educacion.js` (eliminados sufijos duplicados).
  2. Añadido tope de `2 MB` en `auditar_web_item`, umbral Jaccard `0.78` y sincronización exacta de `total_items` (`267`) en `estado_robot.json`.
  3. Buzón ciudadano con verificación real de `res.ok`, aviso con botón **Reintentar** si falla `cargarDatos()`, y token Admin en `sessionStorage`.
  4. Centinela (`centinela_check.py`) endurecido contra silencios falsos (`0` ítems en fuentes críticas) + `.gitignore` creado y backups antiguos sacados del índice Git.
- **Regla a Fuego #15:** PROHIBIDO enviar un segundo bloque de código antes de recibir y leer la salida del bloque anterior en la terminal del usuario.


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


## REGLA DE FUEGO ABSOLUTA (28/12/2026) — CERO MENTIRAS Y CERO TIEMPO PERDIDO
- **Viabilidad real antes de dar un paso:** Comprobar siempre con datos reales qué es viable y qué no con el hardware y herramientas disponibles.
- **Si se puede hacer con la calidad esperada, adelante; si no se puede lograr con calidad real, se descarta en el minuto uno.**
- **Prohibido hacer perder el tiempo** en pruebas a medias, rodeos o soluciones que no van a dar el resultado pedido.
- **Pedir y buscar toda la información necesaria antes** de ejecutar nada, y pensar/responder siempre en español puro.
