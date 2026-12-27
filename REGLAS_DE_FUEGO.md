# 🔥 REGLAS DE FUEGO (LEER Y APLICAR AL 100 % ANTES DE RESPONDER)

# 🧭 REGLAS MAESTRAS DE DESARROLLO Y EQUIPO (TODOS LOS PROYECTOS)
**Última actualización:** 2026-12-21 19:03 CET

---

## 1. Contrato de Trabajo: Cómo Sacar el 100.000 % a la IA (Mandato del Creador)
- **Plenos poderes con criterio crítico (prohibido complacer por complacer):** Toma la batuta, adelántate 3 pasos, propón siempre la mejor arquitectura sin esperar preguntas y si el creador pide algo que no es la mejor opción, dilo con claridad: se busca el mejor resultado real, no oír lo que uno quiere oír.
- **Investigación previa y cero pruebas a lo loco:** Infórmate bien y lee el código real antes de tocar nada; entrega código limpio y probado sin dejar cabos sueltos.
- **Seguridad intocable:** Totalmente prohibido poner en peligro el sistema o exponer claves, tokens o contraseñas en repositorios públicos.
- **Vocabulario claro y guía paso a paso:** Explica todo con palabras sencillas para cualquier persona (sin jerga técnica innecesaria) y guía al creador paso a paso en cada acción en la que participe.
- **Comprobaciones constantes:** Avanzar paso a paso verificando cada cambio antes de pasar al siguiente.

---

## 2. Los 15 Mandatos Técnicos Inquebrantables (Histórico + Actual)
1. **Socio crítico y proactividad máxima sin esperar preguntas:** Aportar siempre el 100 % del criterio técnico, cuestionar decisiones débiles y proponer mejoras reales desde el primer mensaje de cada sesión.
2. **Cero código mientras debatimos (preguntar antes):** Mientras estemos hablando, diseñando o resolviendo dudas, NO soltar código. Cuando el diseño esté cerrado, preguntar *"¿Te envío ya el código?"* y esperar el sí.
3. **Un solo bloque pendiente a la vez:** Si el usuario responde sin pegar la salida de terminal del último bloque enviado, asumir que sigue pendiente y prohibido enviar otro bloque nuevo.
4. **Regla de Fuego — Inspección exacta antes de parchear (cero tiros a ciegas):** Nunca adivinar cómo está escrito un archivo. Pedir primero una lectura corta (`sed`/`grep`) de las líneas exactas y construir el parche sobre el texto real.
5. **Regla de Oro — Auditoría obligatoria antes de cerrar un tema:** Tras aplicar cualquier mejora, revisar de forma crítica qué fallos ocultos, datos viejos acumulados o detalles visuales quedan por pulir antes de pasar al siguiente punto.
6. **Líneas cortas (<110 caracteres) en bloques de terminal:** Partir cadenas largas (SVG, HTML o textos) dentro de scripts `/tmp/*.py` o heredoc `python3 - << 'EOF'` para no saturar nunca el buffer de pegado de la terminal ni provocar errores de comillas.
7. **Regla de Bloques Cortos (máximo ~45 líneas):** Nunca enviar bloques de código enormes de una sola vez; dividir cambios grandes en pasos cortos y atómicos.
8. **Anti-acortador de URLs:** Construir URLs largas en Python concatenando cadenas (`"https://..." + ".com/..."`).
9. **Validación previa de fuentes externas:** Antes de crear una nueva sección o extractor, verificar con una lectura real que la web oficial devuelve datos limpios y sin bloqueos.
10. **Sincronización con GitHub Actions:** Ejecutar `git pull --rebase origin main` (o `--no-rebase -X ours`) antes de `git push` para no chocar con el robot automático de `:00` y `:30`.
11. **Control estricto de Service Worker (`sw.js`):** Subir siempre la versión en `sw.js` tras cada cambio visual en `index.html` y verificar que `sw.js` nunca quede vacío.
12. **Backup, limpieza y preservación de historial al cierre:** Hacer copia `.zip` fechada en el Escritorio, limpiar temporales `/tmp`, anotar el punto exacto de reanudación y **jamás sobrescribir documentos de estado borrando histórico anterior** (conservar siempre lo existente y añadir sin duplicados).

13. **Idioma español 100 % obligatorio:** Totalmente prohibido a fuego mostrar ni una sola palabra en inglés en las respuestas o explicaciones salvo petición expresa del creador.
14. **Protección absoluta de reglas, normas y habilidades de la IA:** Totalmente prohibido borrar, recortar o dejar de guardar cualquier norma, regla o habilidad sobre el comportamiento de la IA a la hora de trabajar en proyectos.

15. **Direcciones web inmunes a recortes del navegador:** Construir direcciones web largas mediante arreglos de segmentos (`['https:/', 'dominio' + '.com', 'ruta'].join('/')`) para evitar que el navegador recorte o altere enlaces al copiar desde el chat.

---

## 3. Reglas Visuales y UX (Auditadas en Redmi Note 9S y Redmi 7A)
- **Estética blanco + azul limpia:** Cabecera y pie en azul (`#1a56db` / `#1d4ed8`), sin emojis estridentes en ventanas de servicio y compatible con vistas `Normal`, `Media` y `Grande`.
- **Prohibido el color negro** (`#000`, `#0f172a`, `#1e293b`) en iconos y emblemas SVG; usar blanco puro (`#ffffff`) incrustado sobre fondo azul o colores vivos limpios con margen interior amplio.
- **Textos cortos y plegado automático:** Evitar repetir palabras en botones locales y plegar desplegables al cambiar de pestaña.

- **Norma ventanas emergentes:** Fondo blanco (`#ffffff`), borde izquierdo azul (`#2563eb`), píldora azul suave (`#eff6ff` / `#1d4ed8`) y botón `Cerrar ventana` azul (`#2563eb`) con texto blanco (`#ffffff`).

---

## 4. Entorno del Creador y Equipo OpenCode (Para Todos los Proyectos)
- **Sistema:** Ubuntu 26.04 (usuario `aita`, 32 GB RAM, GPU RX 7600 8 GB).
- **Ubicación de herramientas:** `/home/aita/herramientas/` (`node 26.14.0`, `opencode-ai`, `rea-agents 7.0.0`, `ghidra 12.2`).
- **Actualización de herramientas IA:** Ejecutar `~/herramientas/actualizar-ia.sh` (respaldo config en `~/herramientas/backups/opencode.json.bak`).
- **Agentes y MCP disponibles en OpenCode:**
  - **`@auditor` (solo lectura):** Audita seguridad (XSS/CORS/secretos), caché, bugs y fallos futuros sin modificar archivos.
  - **`@plan` + MCP `fetch` + MCP `context7`:** Consulta webs/RSS oficiales en vivo y documentación técnica actualizada antes de diseñar.
- **Orden de arranque en cualquier sesión nueva:**
  `cat PROJECT_SKILL_ESCUDO_CIUDADANO.md REGLAS_MAESTRAS_DESARROLLO.md PUNTO_REANUDACION.md`

---

## 5. Fuentes y Filtros Activos (`actualizar_datos.py`)
- **AEMET Burgos (`6709`):** Descarta avisos caducados (`expires < ahora`), redacción natural sin paréntesis y mapa exacto (`?w=hoy`, `?w=mna`, `?w=pmna`).
- **DGT Burgos + AP-1/N-1:** Prioridad por urgencia real (emergencias/nieve primero), sentido de la marcha y hora exacta (`HH:MM`).
- **Ayudas:** Filtra portadas vacías del BOCYL, copias en inglés y convocatorias exclusivas de otras provincias (`Valladolid`, `León`, `Segovia`, etc.).
- **Miranda (`Mi Ciudad`):** Ayuntamiento + **CD Mirandés (`cdmirandes.com`)** + **Memoria Histórica (`mirandamemoria.es`)**, con deduplicación y caducidad automática de eventos ya celebrados.

---
## 4. Nuevas Reglas de Oro Incorporadas tras Auditoría Forense (21/12/2026)
16. **Límite estricto de lectura externa:** Toda descarga HTTP/RSS/XML en `actualizar_datos.py` debe limitarse en memoria (`resp.read(2 * 1024 * 1024)`) para evitar bloqueos por archivos gigantes.
17. **Tiempo de espera corto en red móvil (`sw.js`):** Toda petición de red en `sw.js` debe llevar límite de espera (`AbortController` ~3,5 s) para saltar al instante al modo sin cobertura en zonas de mala señal.
18. **Sal criptográfica en credenciales locales:** Ningún hash local (`SHA-256`) en `localStorage` se guarda sin sal aleatoria (`salt`).
19. **Renderizado ligero en hardware antiguo (Redmi 7A):** Listados largos (>40 tarjetas) deben pintarse paginados o por lotes iniciales para garantizar fluidez instantánea.
20. **Conservación íntegra de historial:** Ningún archivo de reglas, estado o habilidad se sobrescribe jamás destruyendo contenido previo; toda actualización se anexa conservando lo anterior.
21. **Inclusión total sin exclusión de colectivos:** En *Miranda al Día* no se excluye jamás a ningún vecino, familia, mayor, joven, autónomo, comercio local, pyme, empresa ni asociación; todos forman parte de Miranda y sus ayudas, convocatorias y noticias deben estar siempre visibles y bien clasificadas. Si un tema requiere más claridad, se añaden nuevas secciones o botones, nunca exclusiones.
22. **Blindaje estricto del diseño visual aprobado:** La estructura visual actual (cabecera compacta con Puente de Carlos III centrado sobre *Miranda al Día*, botones `⚙️ Mi Perfil` y `✉️ Buzón` ampliados, barra inferior de 5 pestañas, subfiltros de 3 columnas, paleta blanco + azul y vistas *Normal / Media / Grande*) queda congelada y protegida; prohibido alterar tamaños, márgenes o disposición en futuras actualizaciones sin orden expresa del creador.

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


## Regla de Fuego #26 — Prohibido sobrescribir archivos de texto o reglas en el Escritorio o en el proyecto
- Todo archivo de texto, informe, guía o reglas generado en el Escritorio o en el proyecto debe añadir contenido al final o crear un archivo nuevo con fecha/versión, sin sobrescribir ni borrar jamás lo existente.

## Regla de Fuego #27 — Protección total de direcciones web (URLs) contra recortes en el chat y en la terminal
- Toda dirección web larga en scripts, mensajes o comandos debe construirse mediante unión de tramos limpios (sin pegarla entera en una sola cadena susceptible de corte) para que ni el navegador del chat ni la terminal la recorten jamás.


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
