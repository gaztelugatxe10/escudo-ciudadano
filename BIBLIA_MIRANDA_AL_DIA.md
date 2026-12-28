# BIBLIA MIRANDA AL DÍA — PUNTO CERTIFICADO v170
**Repo:** `gaztelugatxe10/escudo-ciudadano` (`main`) | **Ruta:** `/home/aita/proyecto-app-ayuda` | **Versión:** `v170`

## 1. Identidad, Diseño y Diccionario Interno (INTOCABLES)
- **Inclusión total y veracidad gratuita:** Cero exclusión de colectivos y cero prensa privada con muro de pago (*Paywall-Free*).
- **Estética blanco + azul congelada:** Prohibido el color negro (`#000`, `#0f172a`, `#1e293b`) en iconos y emblemas SVG; 5 emblemas blancos en cabecera (Puente de Carlos III centrado), 19 centros educativos reales y `016` primero en Urgencias.
- **Diccionario obligatorio:** **`Miranda`** *(pantalla)* = **`'Mi Ciudad'`** *(interno)* · **`Trámites`** = **`'Guías'`**.
- **Botones actuales (`2x3` sobrios sin emojis por pestaña):**
  - `Ayudas`: `Continuas` (`todo_el_ano`), `Vivienda` (`vivienda`), `Familia` (`familia`, incluye Mayores), `Becas` (`becas`, incluye Educación), `Empleo` (`empleo`), `Energía` (`energia`).
  - `Miranda` (`'Mi Ciudad'`): `Local` (`info_local`, incluye Obras), `Educación` (`educacion`), `Cultura` (`cultura`), `Ayudas` (`ayudas`), `Bandos` (`bandos`), `Mirandés` (`mirandes`).

## 2. Estado Blindado y Pulido en Producción (`v170`)
- **Cadena de 3 Robots en verde (`actualizar.yml`):** `actualizar_datos.py` (`contenido_candidato.json`) -> `escudo_seguridad.py` (auto-cuarentena de tarjetas con enlaces no `https://` sin tumbar el lote, anti-XSS, *Prompt Injection*, `aviso_urgente.json` y teléfonos `016`/`112`/`061`) -> `centinela_check.py` (Juez con promoción atómica `os.replace` y doble búfer `bak1`/`bak2`).
- **Interfaz y UX (`index.html`, `sw.js`, `centros_educacion.js`):**
  - Semáforo limpio de gravedad con círculo de color para AEMET (rojo/naranja/amarillo) y DGT (rojo/amarillo), sin moneda azul en Ayudas ni logos decorativos repetitivos en Miranda.
  - Sello institucional (`🛡️ Información ciudadana verificada...`) al final de TODAS las pantallas (tras buscador) y dentro del Buzón, seguido del pie en 1 sola línea con punto verde (`🟢`) o amarillo (`🟡`) de actualización disponible.
  - En `Educación`: etiquetas `Público`/`Concertado`/`Privado` como texto limpio azul (sin estilo botón) y botón compacto `Atrás · Listado de centros`.
  - Zona Admin (5 toques Puente Carlos III) con bloqueo 15 min tras 3 fallos, Aviso Urgente en Vivo (`aviso_urgente.json` con caducidad 6/24/48h + botón `Entendido`) y 12 interruptores de avisos por botón en `Mi Perfil`.

- **Alertas técnicas automáticas por email (`v170`):** Caja negra conectada a `formsubmit.co` con antispam de 24h y funciones globales `escHtml`, `urlSegura`, `etiquetaOrigenTarjeta` y `render` blindadas desde el arranque.

## 3. Tareas Pendientes para la Próxima Sesión (`v170`)
1. **Botones `Llamar` en PC / Escritorio:** En lugar de abrir ventana o mostrar `alert()` al pulsar `tel:`, ocultar directamente el botón `Llamar` en PC (porque el teléfono ya aparece escrito en la ficha) y mantenerlo táctil solo en móvil.
2. **Rediseño completo de `Mi Perfil`:** Revisar y reorganizar toda la ventana de `Mi Perfil` para hacerla aún más clara, intuitiva y cómoda.
3. **Evolución futura:** Estudiar fuentes oficiales gratuitas verificadas antes de ampliar la cuadrícula a `2x4` sin emojis y activar *Secret Scanning + Push Protection* en GitHub web.

- **Perfil v170 certificado (`ceb2757`):** Cabecera azul encajada, cero emojis/iconos, `Urgencias` y `Alertas` fijas con aviso de seguridad, cajas `Ayudas` y `Miranda` con borde azul y 6 botones de altura exacta (`32px`), frase *"Pulse sobre el botón del que no quiera recibir notificaciones"* y aviso flotante *"Notificaciones apagadas."*.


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


## 5. Punto Certificado Actualizado (`v205` — 28/12/2026)
- **Cabecera (`Puente de Carlos III`):** Eliminados los dos triángulos interiores, dejando los 3 arcos transparentes y su huella renovada en `zonas_protegidas.json`.
- **Etiquetas `NOVEDAD` y separadores:** Las tarjetas nuevas muestran insignia azul `NOVEDAD` arriba del todo bajo `— NOVEDADES (N) —` y `— AVISOS ANTERIORES —`, apagando el globo numérico al entrar.
- **Marcadores exactos en `zonas_protegidas.json`:** `urgencias_016` ajustado exactamente sobre `renderTarjetaViolencia()`.

## 6. Punto Certificado Actualizado (`v206` — 28/12/2026)
- **Teléfonos en PC vs. Móvil:** En escritorio (`>=900px`) ocultos los iconos `📞` y subrayados de llamada, neutralizando el clic sin copiar al portapapeles; Android/móvil intacto.
- **Sello de Propiedad Intelectual (`Gaztelugatxe10`):** Archivo `LICENSE` y cabeceras legales con huella SHA-256 (`523d389952ee13fe6ebcb44ce055bddf49046dc32a93c5d385b49c7d2820e8d8`) incrustadas en `index.html`, `sw.js`, `actualizar_datos.py` y `centros_educacion.js` (`commit 8004249`).
- **Respaldo físico y modo piloto automático:** Copia completa (proyecto + `~/.ssh` + certificado privado) guardada en USB `MIRANDA_USB` y en papel; app funcionando autónoma cada 15 min.
