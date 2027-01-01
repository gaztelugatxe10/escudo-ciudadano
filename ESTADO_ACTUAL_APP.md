# BIBLIA MIRANDA AL DÍA — PUNTO CERTIFICADO v204
**Repo:** `gaztelugatxe10/escudo-ciudadano` (`main`) | **Ruta:** `/home/aita/proyecto-app-ayuda` | **Versión:** `v204`

## 1. Identidad, Diseño y Diccionario Interno (INTOCABLES)
- **Inclusión total y veracidad gratuita:** Cero exclusión de colectivos y cero prensa privada con muro de pago (*Paywall-Free*).
- **Estética blanco + azul congelada:** Prohibido el color negro (`#000`, `#0f172a`, `#1e293b`) en iconos y emblemas SVG; 5 emblemas blancos en cabecera (Puente de Carlos III centrado), 19 centros educativos reales y `016` primero en Urgencias.
- **Diccionario obligatorio:** **`Miranda`** *(pantalla)* = **`'Mi Ciudad'`** *(interno)* · **`Trámites`** = **`'Guías'`**.
- **Botones actuales (`2x3` sobrios sin emojis por pestaña):**
  - `Ayudas`: `Continuas` (`todo_el_ano`), `Vivienda` (`vivienda`), `Familia` (`familia`, incluye Mayores), `Becas` (`becas`, incluye Educación), `Empleo` (`empleo`), `Energía` (`energia`).
  - `Miranda` (`'Mi Ciudad'`): `Local` (`info_local`, incluye Obras), `Educación` (`educacion`), `Cultura` (`cultura`), `Ayudas` (`ayudas`), `Empleo` (`empleo`, antes llamado `Bandos`), `Mirandés` (`mirandes`).

## 2. Estado Blindado y Pulido en Producción (`v204`)
- **Cadena de 3 Robots en verde (`actualizar.yml`):** `actualizar_datos.py` (`contenido_candidato.json`) -> `escudo_seguridad.py` (auto-cuarentena de tarjetas con enlaces no `https://` sin tumbar el lote, anti-XSS, *Prompt Injection*, `aviso_urgente.json` y teléfonos `016`/`112`/`061`) -> `centinela_check.py` (Juez con promoción atómica `os.replace` y doble búfer `bak1`/`bak2`).
- **Interfaz y UX (`index.html`, `sw.js`, `centros_educacion.js`):**
  - Semáforo limpio de gravedad con círculo de color para AEMET (rojo/naranja/amarillo) y DGT (rojo/amarillo), sin moneda azul en Ayudas ni logos decorativos repetitivos en Miranda.
  - Sello institucional (`🛡️ Información ciudadana verificada...`) al final de TODAS las pantallas (tras buscador) y dentro del Buzón, seguido del pie en 1 sola línea con punto verde (`🟢`) o amarillo (`🟡`) de actualización disponible.
  - En `Educación`: etiquetas `Público`/`Concertado`/`Privado` como texto limpio azul (sin estilo botón) y botón compacto `Atrás · Listado de centros`.
  - Zona Admin (5 toques Puente Carlos III) con bloqueo 15 min tras 3 fallos, Aviso Urgente en Vivo (`aviso_urgente.json` con caducidad 6/24/48h + botón `Entendido`) y 12 interruptores de avisos por botón en `Mi Perfil`.

- **Alertas técnicas automáticas por email (`v204`):** Caja negra conectada a `formsubmit.co` con antispam de 24h y funciones globales `escHtml`, `urlSegura`, `etiquetaOrigenTarjeta` y `render` blindadas desde el arranque.

## 3. Punto de Reanudación Exacto (`v236+` · 01/01/2027 Noche)
- **Rematado hoy:** Borrado archivo vacío `pill,`, limpiada coma rara (`\u201a`) en farmacia de guardia y blindada en `actualizar_datos.py`, y verificado que `Miranda -> Educación` conecta bien las 152 fichas de los 19 centros.
- **Recordatorio nº 1 al arrancar mañana:** Comprobar si se están duplicando tarjetas en `contenido.json` / `actualizar_datos.py`.
- **Recordatorio nº 2 (en debate):** Decidir si arropamos con 2-3 fichas oficiales reales los 4 botones con 1 sola tarjeta (`Ayudas -> Energía`, `Ayudas -> Vivienda`, `Miranda -> Empleo`, `Trámites -> Tráfico`).
- **Recordatorio nº 3:** Trabajar con las fotos reales de Miranda elegidas por Aita para montar el vídeo del Ayuntamiento (`presentacion_ayuntamiento/`).
