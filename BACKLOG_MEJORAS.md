# ESTADO DEL PROYECTO — MIRANDA AL DÍA (`SW v67`)
**Fecha de cierre:** 2026-12-21 15:25 CET

## Completado y en Producción
- **Cabecera:** Logo Puente de Carlos III blanco incrustado, título `Miranda al Día`, `⚙️ Mi Perfil`, ubicación `Miranda de Ebro · Burgos` alineada a la izquierda y desplegable `📞 Ayuda rápida ▾` en texto limpio a la derecha.
- **Pie de página:** Barra azul con 4 iconos SVG vectoriales blancos (`Alertas`, `Ayudas`, `Miranda`, `Buzón`) y botón activo en `#3b82f6` sin borde blanco.
- **Sub-filtros y Fechas Reales:** Botón `Nuevos` con icono SVG en `Ayudas` y `Miranda`; `extraer_fecha_web()` en `actualizar_datos.py` extrae la fecha real de publicación en Ayuntamiento de Miranda y CD Mirandés.
- **Farmacia de Guardia Nativa (`💊 Farmacias`):** `obtener_farmacia_miranda()` guarda el turno diario en `contenido.json` y lo muestra en letra legible dentro de la propia ventana de la app sin enlaces externos diminutos.
- **Mi Perfil Limpio:** Eliminada la selección de localidad/pueblos cercanos (fijado en Miranda de Ebro) y añadido botón `🔄 Buscar última versión de la app`.
- **Estado de Datos:** 235 tarjetas activas (`Ayudas: 202`, `Alertas: 11`, `Mi Ciudad: 22`), 47 enlaces auditados, 0 caídos.

## Próximo Paso al Reanudar (`SW v68`)
1. Crear **Fine-grained Personal Access Token** en GitHub (`Contents: Read and write` solo sobre `escudo-ciudadano`).
2. Instalar la **Zona Admin Privada** en `index.html` (acceso con 5 toques en el logo del Puente de Carlos III o `?admin=1`, token guardado solo en `localStorage` del dispositivo):
   - Panel de salud del robot (`estado_robot.json`).
   - Formulario para publicar avisos urgentes en Miranda directo en `contenido.json`.
   - Listado para borrar avisos manuales con 1 toque.
