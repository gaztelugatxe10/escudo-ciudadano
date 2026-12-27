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
