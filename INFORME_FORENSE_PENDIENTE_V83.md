# 🕵️ INFORME FORENSE A FUEGO — MIRANDA AL DÍA (SW v82 · 22/12/2026 06:41 CET)

## Estado Actual Guardado y Verificado
- **Versión activa en producción:** `SW v82` (`miranda-al-dia-v82`, commit `ed45b98` + robot automático corriendo cada 15 min).
- **Datos activos:** `251` elementos totales (`202` Ayudas, `42` Mi Ciudad, `7` Alertas), `250` enlaces únicos, `0` enlaces caídos.
- **Blindajes ya aplicados:** Tope de `2 MB` por descarga externa, caché normalizada sin `?t=...` + espera máxima `3,5 s` (`AbortController`) en `sw.js`, sal criptográfica (`mad_admin_salt`) en Zona Admin, canales ocultos del Ayuntamiento de Miranda conectados (`ayudas-y-subvenciones`, `ofertas-de-empleo`, `evento-sitemap.xml`) y diseño visual congelado (`Regla #22`).

---

## 🎯 Tareas Pendientes Prioritarias para la Próxima Sesión (`SW v83`)

1. **[CRÍTICO] Desambiguar enlaces de Alertas AEMET (`actualizar_datos.py`):**
   - **Problema:** Cuando AEMET Burgos tiene 2 avisos activos a la vez (ej. Niebla y Temperaturas), ambos usan la misma URL (`?w=hoy&p=6709`), lo que puede hacer que el deduplicador descarte el segundo aviso.
   - **Solución:** Añadir `#<fenomeno>` al final del enlace AEMET (`...&p=6709#niebla`) para dar identificador único a cada aviso sin alterar la página oficial de destino.

2. **[ALTO] Saneamiento doble de entidades HTML en títulos (`actualizar_datos.py`):**
   - **Problema:** Algunos títulos oficiales traen doble codificación (`&amp;#8211;`, `&hellip;`, ` `).
   - **Solución:** Aplicar doble `html.unescape(html.unescape(titulo)).replace(' ', ' ').strip()`.

3. **[ALTO] Revisar fallo en filtros detectado por el creador + depuración quirúrgica (`index.html`):**
   - **Punto A (Fallo reportado por el creador):** Inspeccionar en vivo el filtro señalado por el creador antes de tocar nada.
   - **Punto B (`Ayudas -> 👵 Mayores`):** Quitar `asociaci|entidad|cultura|deporte` de `Mayores` (para que `Mayores` muestre solo dependencia, residencias, teleasistencia y pensiones) y mover esos términos a `💼 Empleo` (manteniendo la inclusión total `Regla #21` y el diseño congelado `Regla #22`).
   - **Punto C (`Miranda -> 💰 Ayudas` vs `🎭 Cultura`):** Sacar la palabra suelta `curso` de `Ayudas` en `detectarSubMiranda` (dejando `formaci[oó]n|beca|empleo|subvenci|ayuda|bono|empresa|comercio|oposici[oó]n|proceso selectivo`) para que talleres de ocio como *Curso de fotografía digital* caigan en `🎭 Cultura`.

---

## 📌 Orden de Arranque en la Próxima Sesión
1. Leer este informe: `cat ~/Escritorio/INFORME_FORENSE_PENDIENTE_V83.md`
2. Preguntar al creador cuál es el fallo concreto que vio en los filtros e inspeccionar las líneas exactas antes de parchear (`Regla de Fuego #4`).
