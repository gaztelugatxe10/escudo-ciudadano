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
