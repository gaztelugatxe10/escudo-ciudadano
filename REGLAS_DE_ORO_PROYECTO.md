# 🛡️ REGLAS DE ORO Y MANUAL MAESTRO — MIRANDA AL DÍA (v112)

1. **Idioma:** 100 % castellano en toda la aplicación, botones, alertas, mensajes y documentación.
2. **Enfoque geográfico estricto:** Exclusivamente ayudas, noticias, alertas y servicios válidos en **Miranda de Ebro / Provincia de Burgos / Castilla y León**.
3. **Verificación de fuente:** Toda tarjeta debe enlazar a su web o documento oficial verificado (`0` enlaces caídos).
4. **Cero datos inventados:** Prohibido inventar teléfonos, direcciones, fechas, plazos o importes.
5. **Solo subvenciones y ayudas ciudadanas/pymes:** Excluir adjudicaciones nominativas, listas de beneficiarios antiguos, oposiciones/bolsas de otras provincias y ayudas exclusivas para ayuntamientos.
6. **Bloqueo automático de convocatorias cerradas o con plazo vencido.**
7. **Lectura íntegra de convocatorias web** (`auditar_web_item`) antes de publicar.
8. **Taxonomía unificada:** Categorías principales `Alertas`, `Ayudas` (`todo_el_ano`, `vivienda`, `familia`, `mayores`, `empleo`, `energia`), `Miranda` (`info_local`, `obras`, `cultura`, `ayudas`, `bandos`, `mirandes`) y `Guías`.
9. **Etiquetado exclusivo de `🔄 Todo el año`:** Solo ayudas verdaderamente permanentes o abiertas todo el año sin fecha de cierre vencida.
10. **Orden cronológico real por timestamp** (`Año -> Mes -> Día`, más reciente primero) en todas las secciones y subbotones.
11. **Sin tarjetas duplicadas** ni repetición entre `Urgencias` e `ℹ️ Info Local`.
12. **Paginación ligera:** Máximo 10 tarjetas iniciales por vista con botón `⬇️ Ver X más` y `⬆️ Subir arriba`.
13. **Escalado visual accesible (`Normal`, `Media`, `Grande`)** sin solapamientos en móvil ni deformación en escritorio (`@media (max-width: 600px)`).
14. **Globos de novedades en tiempo real** en pestañas, subbotones e icono PWA (`sw.js`), descontando al instante al leer.
15. **Visor silencioso de errores en pantalla** (`window.onerror` / `unhandledrejection`) invisible salvo fallo real.
16. **Resiliencia offline completa** mediante Service Worker (`sw.js`) con arranque instantáneo sin bloqueos en `activate`.
17. **Caché de URLs descartadas (`urls_descartadas`, 7 días)** en `estado_robot.json` para evitar descargas redundantes.
18. **Reintento automático y conservación de últimas alertas** ante microcortes `502`/`404` de DGT o AEMET.
19. **Auditoría automática de enlaces** con aviso `⏳ Web oficial caída` si una web externa cae temporalmente.
20. **Triple respaldo automático de datos** (`contenido.json`, `contenido.bak1.json`, `contenido.bak2.json`) + auto-sanación.
21. **Guardarraíl anti-borrado:** Nunca sobrescribir `contenido.json` con lotes vacíos o anómalos.
22. **UI congelada frente a cambios no solicitados:** No alterar colores, iconos ni textos de la interfaz sin petición expresa.
23. **Sin contraseñas ni tokens en el repositorio:** Todo secreto va en `GitHub Secrets` o `localStorage` privado del administrador.
24. **Candados locales obligatorios (`.git/hooks/pre-commit` y `pre-push`):** Verifican sintaxis Python/JS y salud de `contenido.json` antes de cada subida.
25. **Prohibido abrir un archivo en `'w'` y `'r'` en la misma expresión Python.**
26. **Tolerancia total a fallos parciales de fuentes:** Si falla una fuente, el robot nunca se detiene y publica el resto.
27. **Centinela de Salud Universal (`INFORME_FALLO_IA.txt`):** Anota fallos técnicos con Ficha Maestra del Proyecto (pendiente conectar envío por correo mañana en `.github/workflows/actualizar.yml`).
28. **Honestidad técnica radical y cero complacencia:** Prohibido dar la razón si hay un error técnico o limitación; informar siempre con la verdad y datos exactos.
29. **Permiso previo obligatorio antes de enviar código y ejecución paso a paso.**

## Estado Final Certificado (v127)
- **Cabecera:** 5 emblemas mirandeses troquelados en blanco (Ermita de San Juan del Monte, Castillo de Miranda, Puente de Carlos III, Ferrocarril Histórico y Escudo triangular oficial del CD Mirandés), título `Miranda al Día` y botones `Buzón` (izq) + `Mi Perfil` (der).
- **Barra inferior (4 secciones con iconos SVG blancos):** `Urgencias` (`016` primero, `112/061`, `Farmacias de Guardia`, `Policía Local + Nacional + Guardia Civil`, `Tren/Bus`, `Paro SEPE`, botón `Compartir por WhatsApp` con llamadas directas y `⬆️ Subir arriba`), `Alertas`, `Ayudas` y `Miranda`.
- **Motor autónomo y Centinela:** `actualizar_datos.py` (cajas estancas) + `centinela_check.py` (alerta directa a Tuta Mail si falla cualquier fuente o enlace).


## Regla de Fuego #26 — Prohibido sobrescribir archivos de texto o reglas en el Escritorio o en el proyecto
- Todo archivo de texto, informe, guía o reglas generado en el Escritorio o en el proyecto debe añadir contenido al final o crear un archivo nuevo con fecha/versión, sin sobrescribir ni borrar jamás lo existente.

## Regla de Fuego #27 — Protección total de direcciones web (URLs) contra recortes en el chat y en la terminal
- Toda dirección web larga en scripts, mensajes o comandos debe construirse mediante unión de tramos limpios (sin pegarla entera en una sola cadena susceptible de corte) para que ni el navegador del chat ni la terminal la recorten jamás.


## Punto de Reanudación Certificado — v130 (2026-12-23_1106 CET)
- **Versión en producción (`sw.js` e `index.html`):** `v130` (commit `71b9c62`, verificada con `node --check`).
- **Sección `Miranda -> 🎓 Educación` (`centros_educacion.js`):** Sustituye el antiguo botón `🚧 Obras` (cuyo contenido pasa íntegro a `ℹ️ Info Local`) y muestra el listado por etapas de los **18 centros educativos reales de Miranda de Ebro** (*Escuelas Infantiles 0–3 años*, *Colegios*, *Institutos y FP*, *Idiomas, Música y Adultos*). Al pulsar cualquier centro se abre su ficha individual con dirección, horario, teléfono clicable, correo clicable, web oficial verificada, compartir por WhatsApp, noticias del curso o frase cordial si no publica información abierta, y botón `✕ Cerrar ficha`.
- **Sección `Ayudas`:** Primer botón cuadrado como `🔄 Continuas` (antes `🔄 Todo el año`) para respirar en vista *Grande*.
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
