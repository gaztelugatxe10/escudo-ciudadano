# 2. PARA PROYECTOS (ENTORNO, SEGURIDAD E INGENIERÍA)
8. **Sincronización Git completa:** Incluir siempre `contenido.bak1.json` y `contenido.bak2.json` en `git add` antes de `git pull` / `git push`.
- **Estado actual:** Versión `v137` sincronizada en `index.html`, `sw.js`, `centros_educacion.js` y `actualizar_datos.py`. `159` elementos únicos en `contenido.json` (`0` duplicados, `0` enlaces caídos).
  - Respaldo universal `item.accion || 'Ver en fuente oficial ↗'` en `renderTarjeta` (`index.html`) para que todas las tarjetas de centros muestren siempre su botón de enlace oficial.
- **Versión en producción (`sw.js` e `index.html`):** `v145` (commit `fe4914f`).
- **Versión en producción (`sw.js` e `index.html`):** `v148` (commit `6b3680e`).
- **Auditoría OpenCode completada y aplicada:**
  2. Añadido tope de `2 MB` en `auditar_web_item`, umbral Jaccard `0.78` y sincronización exacta de `total_items` (`267`) en `estado_robot.json`.
  4. Centinela (`centinela_check.py`) endurecido contra silencios falsos (`0` ítems en fuentes críticas) + `.gitignore` creado y backups antiguos sacados del índice Git.
* **Service Worker (`sw.js`):** Subir siempre versión de caché (`v9`, `v10`...) tras tocar `index.html`.
7. **Sincronización con GitHub Actions:** Ejecutar siempre `git pull --no-rebase -X ours origin main` antes de `git push` para evitar rechazos `fetch first` por el robot automático cada 30 minutos.
- **Pendientes opcionales para siguiente sesión:** Límite `2 MB` en `resp.read()` de `actualizar_datos.py`, `AbortController` de `3,5 s` en `sw.js v74`, sal aleatoria en contraseña Admin y paginación inicial de `35` tarjetas en `Ayudas`.
- **Motor autónomo y Centinela:** `actualizar_datos.py` (cajas estancas) + `centinela_check.py` (alerta directa a Tuta Mail si falla cualquier fuente o enlace).
- **Versión en producción (`sw.js` e `index.html`):** `v130` (commit `71b9c62`, verificada con `node --check`).
- **Pendiente para la próxima sesión:** 1) Revisar en vivo `Miranda -> 🎓 Educación` y ajustar cualquier detalle visual si hace falta; 2) Realizar el **simulacro de alerta del Centinela de Salud** (`centinela_check.py` + Tuta Mail).
