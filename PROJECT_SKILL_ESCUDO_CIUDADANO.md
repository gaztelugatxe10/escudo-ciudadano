# SKILL Y ARQUITECTURA: PWA "ESCUDO CIUDADANO"

## 1. Filosofía y Reglas de Colaboración
* **Objetivo:** Servicio público gratuito, autoactualizable y sin mantenimiento diario para ayudar a los ciudadanos (especialmente en Miranda de Ebro, Burgos y Castilla y León).
* **Regla de Oro UX:** Nunca excluir a ningún ciudadano (usar subfiltros/botones en lugar de borrar ayudas), evitar scroll infinito (máximo 10 novedades recientes por vista + buscador global) y prioridad absoluta a emergencias (`016` primero, `112`, `061`, `017`, `091`, `062`, Farmacias).
* **Formato de trabajo con el desarrollador:** Bloques de código cortos, probados, directos y sin rodeos.

## 2. Arquitectura Técnica (Raíz del repositorio)
* `index.html`: SPA/PWA completa (HTML + CSS + JS vanilla). Encuadrada en móvil al 100% y centrada a 100% alto con ancho proporcional (`clamp(360px, 54vh, 520px)`) en PC/Tablet (`>= 520px`).
* `actualizar_datos.py`: Robot en Python ejecutado cada 30 min por GitHub Actions. Descarga feeds RSS (INCIBE, BOCyL, Datos Abiertos CyL, Ayto. Miranda), avisos meteorológicos de **AEMET** (Burgos/Treviño) e incidencias de tráfico en tiempo real de **DGT DATEX2 v3.7** (Burgos, AP-1, N-1). Guarda fecha/hora de Madrid (`Europe/Madrid`) y fechas individuales `YYYY-MM-DD`.
* `contenido.json`: Base de datos estática generada por el robot (`ultima_actualizacion` + array `contenido`).
* `sw.js` (`escudo-ciudadano-v3`): Service Worker con estrategia *Network-First* para `/`, `index.html` y `contenido.json`, y respaldo offline.
* `manifest.json` e `icono.svg`: Configuración PWA instalable en Android, iOS, Windows, Mac y Linux.

## 3. Próximas Implementaciones Acordadas (Backlog)
1. **Modo Admin protegido con `?admin=1` + contraseña:** Panel oculto con semáforo de salud de cada fuente (`fuentes_ok` en JSON) y botón **"Copiar informe de fallo para IA"** que exporta error técnico + contexto para diagnóstico inmediato.
2. **Clasificación automática por sección en `actualizar_datos.py`:** Enrutar noticias a `Alertas`, `Ayudas` o `Ciudad` según palabras clave del título (ej. cortes de calle/agua -> `Alertas`; subvenciones/becas -> `Ayudas`).
3. **Subfiltros por perfil en `Ayudas` (sin borrar nada):** Píldoras rápidas (`Todas`, `Hogar y Familia`, `Empleo y Autónomos`, `Campo y Empresas`).
4. **Etiqueta `⏳ Plazo abierto` con fecha límite** en ayudas que indiquen fecha de cierre.
5. **Botón `📲 Compartir` (WhatsApp/Nativo)** en cada tarjeta + botón **`📲 Instalar App`** dentro de *Mi Perfil*.

## 4. Precisión de Enlaces Geográficos (Detectado en pruebas)
* **Regla de detalle:** Ninguna alerta local debe enlazar a un mapa nacional genérico.
  * **AEMET:** Usar parámetros de zona exacta de Burgos (`l=670901`, `670902`, `670904`, `670905`) o provincia (`p=6709`).
  * **DGT:** Extraer `latitude` / `longitude` de cada incidencia en `datex2_v37.xml` para abrir la vista centrada en el punto exacto de la carretera.

## 5. Regla Anti-Recorte de URLs al Copiar Comandos
* **Prohibido escribir URLs largas enteras de una pieza** dentro de bloques bash/Python que el usuario vaya a copiar desde el chat, porque el navegador las recorta al dominio raíz.
* **Solución obligatoria:** Concatenar siempre el dominio y la ruta en Python (ejemplo: `'https://www.' + 'aemet.es/es/eltiempo/prediccion/avisos'`).

## 6. Reglas Operativas de Seguridad y Despliegue
* **Sincronización previa obligatoria:** Ejecutar siempre `git pull` antes de empezar a modificar archivos en local, ya que GitHub Actions actualiza `contenido.json` cada 30 minutos.
* **Versionado de caché PWA:** Incrementar `CACHE_NAME` en `sw.js` (`v3` -> `v4`...) cada vez que se realicen cambios estructurales en `index.html`.
* **Copia temporal de seguridad:** Antes de modificar `index.html` o `actualizar_datos.py`, respaldar en `/tmp/` para poder revertir al instante si se corta el pegado.

## 7. Rol de Socio Crítico y Mejora Continua (Mandato del Creador)
* **Cuestionar siempre:** No dar la razón por defecto. Evaluar críticamente cada idea del creador, señalar posibles fallos o efectos secundarios y proponer siempre una alternativa mejor o más robusta.
* **Corrección transparente:** Reparar cualquier error cometido (propio o del usuario) explicando claramente qué falló y por qué.
* **Proactividad técnica:** Recomendar herramientas o automatismos que aporten valor real al proyecto sin añadir trabajo diario al creador (ej. `estado_robot.json` para autodiagnóstico en Modo Admin).

## 8. Protocolo de Arranque Inmediato (Cero Preguntas)
* Cuando el creador pegue el archivo de estado al inicio de una sesión, la IA **no debe pedir permiso ni hacer listas de opciones**: debe asumir inmediatamente el rol de socio crítico, comprobar el estado con un único comando inicial y lanzar el primer paso pendiente de la hoja de ruta.

### Refuerzo Regla 5 (Cero URLs literales en el chat)
* **Causa del recorte:** El navegador acorta automáticamente cualquier cadena que contenga `https://dominio.tld` dentro de un bloque de código.
* **Técnica obligatoria:** Separar siempre protocolo, nombre de dominio y extensión/ruta en variables distintas (`proto = "https" + "://"`, `dom = "www.google" + ".com/maps?q="`). Nunca escribir `https://dominio.com` seguido.

## 9. Agrupación Inteligente de Alertas (Anti-Saturación)
* **AEMET:** Agrupar siempre avisos activos por `(nivel, fenómeno)` dentro de la provincia para evitar repetir 4 o 5 tarjetas casi idénticas por comarca.
* **DGT:** Agrupar incidencias por carretera (`roadName`/`roadNumber`) listando dentro de una sola tarjeta todos los tramos afectados (cortes, obras, accidentes, nieve) con enlace directo a las coordenadas GPS del corredor.

## 10. Regla Anti-Bloqueo de Terminal (Líneas Cortas)
* Nunca incluir líneas de más de 110 caracteres seguidos en comandos bash/Python para evitar que el buffer de pegado trabe la terminal. Usar scripts temporales `/tmp/*.py` con cadenas partidas.

## 11. Reglas de Equipo y Ritmo de Trabajo (Mandato del Creador)
* **Proactividad máxima sin esperar preguntas:** Aportar siempre el 100 % del criterio técnico, cuestionar ideas y sugerir mejoras desde el primer mensaje.
* **Cero código durante el debate:** Mientras estemos hablando, diseñando o resolviendo dudas, NO enviar código. Solo cuando el tema esté cerrado, preguntar primero *"¿Te envío ya el código?"* y esperar confirmación.
* **Bloque único pendiente:** Mientras el creador no devuelva la salida de terminal del último bloque enviado, ese bloque sigue pendiente y prohibido enviar otro.

## 12. Regla de Oro: Auditoría Obligatoria Antes de Cerrar un Tema
* **Nunca pasar al siguiente punto sin auditar lo recién hecho:** Tras aplicar cualquier mejora, revisar de forma crítica qué puede fallar, qué datos antiguos quedaron arrastrando o qué queda por pulir en esa misma función antes de proponer nuevas tareas.

## 13. Regla de Fuego: Inspección Exacta Antes de Parchear (Cero Tiros a Ciegas)
* **Nunca adivinar HTML o código existente:** Antes de generar un script que modifique `index.html` o `actualizar_datos.py`, pedir siempre primero un comando corto (`sed` / `grep`) para leer las líneas exactas donde se va a insertar el cambio y garantizar que encaje a la primera.
