# REGLAS Y ESTADO DEL PROYECTO: MIRANDA AL DÍA
Actualizado: 2026-12-21 09:13 (SW v31)

## 1. Identidad y Alcance
- Nombre oficial visible: **Miranda al Día** (URL repo intacta para no romper accesos directos).
- Alcance cerrado: **100% enfocado en Miranda de Ebro** (y provincia de Burgos para AEMET, DGT y Farmacias de Guardia). No escalar a otras provincias.

## 2. Reglas de Oro de Código y Flujo
- **Bloques cortos (<38 líneas)** y un solo cambio por turno; debates y análisis siempre en modo conversación sin código.
- **Anti-acortador de URLs:** Construir URLs largas en Python concatenando cadenas (`"https://..." + ".com/..."`).
- **Sincronización Git:** Ejecutar `git pull --rebase origin main` antes de `git push` para no chocar con GitHub Actions (:00 y :30).
- **Caché PWA:** Subir siempre la versión en `sw.js` (`v31` actual) tras cada cambio visual en `index.html`.

## 3. Reglas Visuales y UX (Auditadas en Redmi Note 9S y Redmi 7A)
- **Prohibido el color negro** (`#000`, `#0f172a`, `#1e293b`) en iconos y emblemas SVG; usar colores vivos limpios (azul tráfico, ámbar/naranja vial, verde, rojo emergencia) con margen interior amplio.
- **Textos cortos en botones:** Evitar repetir "Miranda" dentro de botones locales para no engordar cuadrículas.
- **Plegado automático:** `Teléfonos y ayudas rápidas` se pliega solo al cambiar de pestaña.
- **Fechas limpias:** Ordenar por fecha real y mostrar solo la fecha (`📅 21 dic 2026`), sin separadores `Hoy`/`Ayer`.
- **Paginación global:** `⬇️ Ver 10 más` activo en todas las secciones (`Alertas`, `Ayudas`, `Miranda`).

## 4. Fuentes y Filtros Activos (`actualizar_datos.py`)
- **AEMET Burgos (`6709`):** Descarta avisos caducados (`expires < ahora`), redacción natural sin paréntesis y mapa exacto (`?w=hoy`, `?w=mna`, `?w=pmna`).
- **DGT Burgos + AP-1/N-1:** Prioridad por urgencia real (emergencias/nieve primero), sentido de la marcha y hora exacta (`HH:MM`).
- **Ayudas:** Filtra portadas vacías del BOCYL, copias en inglés y convocatorias exclusivas de otras provincias (`Valladolid`, `León`, `Segovia`, etc.).
- **Miranda (`Mi Ciudad`):** Ayuntamiento + **CD Mirandés (`cdmirandes.com`)** + **Memoria Histórica (`mirandamemoria.es`)**, con deduplicación y caducidad automática de eventos ya celebrados.

## 5. Backlog Pendiente (Próxima Sesión)
1. **Zona Admin privada** (acceso discreto con PIN + Token GitHub en `localStorage` del móvil para revisar Buzón, estado del robot y publicar/borrar avisos locales urgentes).
2. *(Fase futura opcional):* Envoltorio `.apk` nativo para arranque en segundo plano/notificaciones Push + Modo Voz en ruta (`🔊 Escuchar`).

- **Norma ventanas emergentes:** Fondo blanco (`#ffffff`), borde izquierdo azul (`#2563eb`), píldora azul suave (`#eff6ff` / `#1d4ed8`) y botón `Cerrar ventana` azul (`#2563eb`) con texto blanco (`#ffffff`).
