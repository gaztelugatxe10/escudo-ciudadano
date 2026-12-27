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


---
## Cierre de Sesión (27/12/2026 · v184) y Protocolo Directo de Trabajo con el Creador

### 1. Cómo trabajar conmigo (Reglas de oro para arrancar al 100 % desde el primer mensaje)
- **Debate primero, código después:** Mientras estamos hablando o pidiendo opinión crítica, **NO dar bloques de código ni modificar archivos** hasta recibir luz verde explícita.
- **Modo Crítico Total 360°:** Cero complacencia. Analizar fallos reales, riesgos ocultos y proponer mejoras concretas antes de actuar.
- **Lectura completa obligatoria:** El Robot y el Juez deben leer **el texto completo** de cada ficha antes de decidir si es válida y en qué botón va; nunca juzgar solo por el título ni arrastrar etiquetas viejas del almacén.
- **Bloques cortos y blindados:** Máximo ~35–40 líneas por comando, siempre con respaldo en `/tmp/`, `assert` antes de reemplazar, y URLs construidas por trozos (`'/'.join()`) para que el editor no recorte el `www.`.
- **Equipo completo:** Apoyarse en **OpenCode (`Auditor · Fusion`, solo lectura)** para auditorías críticas de seguridad, arquitectura y compatibilidad cuando aporte valor.

### 2. Logros consolidados hoy (hasta v184)
- **Cabecera:** Icono blanco del tiempo + **temperatura actual en tiempo real** en Miranda de Ebro.
- **Pipeline Robot + Escudo + Juez (`v178`–`v180`):** Doble lectura completa del texto web real (`_texto_completo`), deduplicación semántica por entidades duras y bigramas, regeneración limpia de recursos fijos y `0` enlaces caídos.
- **Orden en pantalla:** 1º Novedades (últimos 3 días) -> 2º Continuas -> 3º Relleno día a día debajo de Continuas hasta llegar al **mínimo garantizado de 4 novedades**.
- **Interfaz y Compatibilidad (`v181`–`v184`):** Vuelta a **rejilla `2x3` 100 % uniforme** (6 botones en `Ayudas` y 6 en `Miranda`, misma letra y altura), Banco de España eliminado, y **`0` operadores modernos (`?.` / `??`)** para compatibilidad **100 % real desde Android 7.0 sin actualizar (Chrome 55+)**, iPhone/iPad (iOS 12.2+), Huawei/HarmonyOS y PC.
- **Guía Ciudadana:** Generada en PDF listo para descarga/impresión (`Guia_Miranda_al_Dia.pdf`).

### 3. Pendiente prioritario para la próxima sesión
1. **Globitos (`sbadge`) en los botones `2x3`:** Revisar por qué no se muestran los contadores/globitos en los botones `2x3` (`sb-*` / `sb-m-*`) y activarlos limpios.
2. **Integración en la app (`v185`):** Meter dentro de `index.html` la **Guía Ciudadana completa con ejemplos y pasos de instalación por dispositivo** + los botones directos **Compartir Miranda al Día** e **Instalar App**.
3. **Seguridad PC Ubuntu:** Revisar llaves SSH (`~/.ssh/`) y credenciales Git locales.
