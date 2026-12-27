# 🧭 ÓRDENES DE ARRANQUE RÁPIDO (PARA IA Y OPENCODE)

1. **Al iniciar cualquier sesión nueva con tu IA:**
   * Pega este comando corto en terminal y comparte su salida (o dime *"lee los manuales del repo"*):
     `cat PROJECT_SKILL_ESCUDO_CIUDADANO.md REGLAS_MAESTRAS_DESARROLLO.md PUNTO_REANUDACION.md`
2. **Para auditar en solo lectura con OpenCode (`@auditor`):**
   * Abre OpenCode en `/home/aita/proyecto-app-ayuda`, selecciona `@auditor` (`Tab`) y pídele:
     *"Audita en modo solo lectura todo el repositorio (`index.html`, `actualizar_datos.py`, `sw.js`, `manifest.json`, `.github/workflows/actualizar.yml`, `buzon_ideas.json`) buscando bugs, seguridad XSS/CORS, caché y fallos futuros sin editar archivos."*
3. **Para consultar webs reales o librerías en OpenCode:**
   * Usa `@plan` con MCP `fetch` (leer HTML/RSS oficial) y MCP `context7` (documentación técnica).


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
