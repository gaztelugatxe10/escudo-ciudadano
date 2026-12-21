# 📋 Recordatorio Completo · Miranda al Día (SW v31)

## ✅ Tareas antes de desconectar
- [x] Terminal limpia y cambios subidos (`git push` completado).
- [ ] Esperar 1-2 min a GitHub Pages, cerrar la app en el móvil y volver a abrir para cargar `Miranda al Día` (`SW v31`).
- [ ] Probar en datos móviles reales durante el paseo con Ares: GPS Farmacias en calle, 6 sub-botones de `Miranda` (`⚽ Mirandés`, `🎭 Cultura/Mem.`), nuevo icono SVG de alerta y botones cortos.
- [ ] Apuntar en notas del móvil cualquier detalle visual para pulirlo a la vuelta.

## 💾 Protocolo de Copias de Seguridad (Antes de Cerrar Cada Sesión)
Siempre guardar copia fechada en `backups/YYYYMMDD_HHMM_*` de:
- **Código y PWA:** `index.html`, `actualizar_datos.py`, `sw.js`, `manifest.json`
- **Datos y respaldos activos:** `contenido.json`, `contenido.bak1.json`, `contenido.bak2.json`, `estado_robot.json`, `buzon_ideas.json`
- **Normas, Skills y Órdenes:** `REGLAS_PROYECTO.md`, `AGENTS.md`, `.opencode/skills/miranda-al-dia/SKILL.md`, `.github/workflows/actualizar.yml`, `RECORDATORIO_PENDIENTE.md`

## 1. Revisión de Campo en Móviles (Redmi Note 9S y Redmi 7A)
- Comprobar el nuevo **icono vectorial de alerta** (centrado y sin negro).
- Verificar textos cortos de botones (`V. de Género`, `Trenes Renfe`, `Bus Urbano`, `Farmacias de Guardia`) y el plegado automático de `Teléfonos y ayudas rápidas`.
- Revisar los **6 sub-botones en `🏙️ Miranda`**, noticias del **CD Mirandés**, ficha del **Centro de Interpretación del Campo de Concentración** y **`⬇️ Ver 10 más`** en todas las secciones.
- Probar **Hospital Santiago Apóstol + Miranda Este/Oeste + SUAP** en `112 / 061`, **Bomberos + Ayuntamiento** en `Policía / G.C.`, **Buzón Ciudadano** con email opcional y **`📤 Compartir`**.
- **Limpieza en `⚙️ Mi Perfil`:** Quitar las otras 8 provincias de Castilla y León que ya decidimos no mantener, dejando solo **Miranda de Ebro** (y opción *Burgos Provincia*).

## 2. Prioridad #1 al Volver: Tu Zona Admin Privada
- **Acceso discreto:** 5 toques en el escudo `🛡️` o `?admin=1` protegido con **PIN + Token GitHub guardado solo en `localStorage` del móvil** (nunca en código público).
- **Funciones:** Ver estado del robot (`estado_robot.json`), publicar/borrar en 10 segundos **avisos locales urgentes manuales** en `contenido.json` y revisar `buzon_ideas.json`.

## 3. Fase 2 Opcional (Último lugar del cajón)
- Envoltorio nativo Android (`.apk`) para arranque en segundo plano y notificaciones Push.
- Modo Voz en Ruta (`🔊 Escuchar`) para lectura de alertas críticas al volante.
