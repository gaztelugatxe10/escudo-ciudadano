# SKILL DEL PROYECTO: MIRANDA AL DÍA (SW v67)

## Identidad y Propósito
PWA ciudadana gratuita de utilidad pública para vecinos de **Miranda de Ebro (Burgos)** con alertas oficiales (AEMET, DGT, 112), ayudas/subvenciones (BOE, BOCYL, Diputación Burgos) y actualidad local (Ayuntamiento de Miranda y CD Mirandés).

## Reglas Operativas Inquebrantables
- **Leer antes de editar:** Nunca asumir contenido de `index.html` o `actualizar_datos.py`; inspeccionar primero.
- **Una sola fuente de verdad:** `actualizar_datos.py` genera `contenido.json`, `contenido.bak1.json`, `contenido.bak2.json` y `estado_robot.json`.
- **Sin dependencias externas pesadas:** Todo en HTML/CSS/JS vanilla y Python estándar (`urllib`, `re`, `xml.etree.ElementTree`, `zoneinfo`).
- **Mobile-first real:** Probado en pantallas estrechas (`360px`) y modos de vista `Normal`, `Media` y `Grande`.
