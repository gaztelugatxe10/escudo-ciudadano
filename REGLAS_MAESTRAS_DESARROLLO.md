# REGLAS MAESTRAS DE DESARROLLO — MIRANDA AL DÍA

1. **Investigación obligatoria antes de tocar código:** Jamás lanzar cambios ni reemplazos a ciegas sin leer antes las líneas exactas en disco (`grep` / `sed`).
2. **Validación previa de fuentes externas:** Antes de crear una nueva sección o extractor, verificar con una lectura real que la web oficial devuelve datos limpios y sin bloqueos.
3. **Bloques únicos, cortos y atómicos:** Entregar cambios en un único bloque limpio (`python3 - << 'EOF'`), siempre acompañado de `git add`, `git commit`, `git pull --rebase origin main` y `git push origin main`.
4. **Cero comillas escapadas en línea de comandos:** Usar siempre heredoc `python3 - << 'EOF'` para evitar errores de sintaxis en bash.
5. **Control estricto de Service Worker (`sw.js`):** Incrementar la versión (`v67` -> `v68`...) en cada cambio visual o funcional de `index.html` y verificar que `sw.js` nunca quede vacío.
6. **Coherencia visual y accesibilidad:** Estética limpia blanco + azul (`#1d4ed8` / `#2563eb`), iconos SVG vectoriales incrustados en blanco sobre fondo azul, sin emojis estridentes en ventanas de servicio y compatible con vistas Normal, Media y Grande.
