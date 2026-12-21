# REGLAS MAESTRAS DE DESARROLLO — MIRANDA AL DÍA

1. **Investigación obligatoria antes de tocar código:** Jamás lanzar cambios ni reemplazos a ciegas sin leer antes las líneas exactas en disco (`grep` / `sed`).
2. **Validación previa de fuentes externas:** Antes de crear una nueva sección o extractor, verificar con una lectura real que la web oficial devuelve datos limpios y sin bloqueos.
3. **Bloques únicos, cortos y atómicos:** Entregar cambios en un único bloque limpio (`python3 - << 'EOF'`), siempre acompañado de `git add`, `git commit`, `git pull --rebase origin main` y `git push origin main`.
4. **Cero comillas escapadas en línea de comandos:** Usar siempre heredoc `python3 - << 'EOF'` para evitar errores de sintaxis en bash.
5. **Control estricto de Service Worker (`sw.js`):** Incrementar la versión (`v67` -> `v68`...) en cada cambio visual o funcional de `index.html` y verificar que `sw.js` nunca quede vacío.
6. **Coherencia visual y accesibilidad:** Estética limpia blanco + azul (`#1d4ed8` / `#2563eb`), iconos SVG vectoriales incrustados en blanco sobre fondo azul, sin emojis estridentes en ventanas de servicio y compatible con vistas Normal, Media y Grande.

## Arquitectura Actual (`SW v67`)
- **App:** Miranda al Día (`https://github.io`).
- **Cabecera:** Logo Puente de Carlos III blanco incrustado + `Miranda al Día` + `⚙️ Mi Perfil`, y fila inferior con `Miranda de Ebro · Burgos` a la izquierda y desplegable `📞 Ayuda rápida ▾` en texto limpio a la derecha.
- **Pie de página:** Barra azul con 4 iconos SVG blancos incrustados (`Alertas`, `Ayudas`, `Miranda`, `Buzón`) y pestaña activa en `#3b82f6` sin bordes.
- **Farmacia de Guardia:** Extraída diariamente por `obtener_farmacia_miranda()` en `actualizar_datos.py` y mostrada en letra legible sin salir de la app.
- **Saneamiento:** `auto_sanar_contenido()`, `extraer_fecha_web()` y auditoría automática de enlaces (`0` caídos).
