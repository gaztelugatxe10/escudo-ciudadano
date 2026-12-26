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
