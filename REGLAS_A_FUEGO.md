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
