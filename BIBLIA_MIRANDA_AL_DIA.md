# BIBLIA MIRANDA AL DÍA — PUNTO CERTIFICADO v163
**Repo:** `gaztelugatxe10/escudo-ciudadano` (`main`) | **Ruta:** `/home/aita/proyecto-app-ayuda` | **Versión:** `v163`

## 1. Identidad, Diseño y Diccionario Interno (INTOCABLES)
- **Inclusión total y veracidad gratuita:** Cero exclusión de colectivos y cero prensa privada con muro de pago (*Paywall-Free*).
- **Estética blanco + azul congelada:** Prohibido el color negro (`#000`, `#0f172a`, `#1e293b`) en iconos y emblemas SVG; 5 emblemas blancos en cabecera (Puente de Carlos III centrado), 19 centros educativos reales y `016` primero en Urgencias.
- **Diccionario obligatorio:** **`Miranda`** *(pantalla)* = **`'Mi Ciudad'`** *(interno)* · **`Trámites`** = **`'Guías'`**.
- **Botones actuales (`2x3` por pestaña):**
  - `Ayudas`: `Continuas` (`todo_el_ano`), `Vivienda` (`vivienda`), `Familia` (`familia`, incluye Mayores), `Becas` (`becas`, incluye Educación), `Empleo` (`empleo`), `Energía` (`energia`).
  - `Miranda` (`'Mi Ciudad'`): `Local` (`info_local`, incluye Obras), `Educación` (`educacion`), `Cultura` (`cultura`), `Ayudas` (`ayudas`), `Bandos` (`bandos`), `Mirandés` (`mirandes`).

## 2. Arquitectura Blindada Activa (`v163`)
- **Cadena de 3 Robots (`actualizar.yml`):** `actualizar_datos.py` (`contenido_candidato.json`) -> `escudo_seguridad.py` (anti-XSS, entidades HTML, *Prompt Injection*, URLs `https://` limpias, `aviso_urgente.json` y teléfonos `016`/`112`/`061`) -> `centinela_check.py` (Juez con promoción atómica `os.replace` y doble búfer `bak1`/`bak2`).
- **Cliente y Admin (`index.html` + `sw.js`):** Anti-clickjacking, `CSP` con `form-action`, `meta referrer="no-referrer"`, Compartir y Buzón saneados, Zona Admin (5 toques Puente Carlos III, bloqueo 15 min tras 3 fallos, token en `sessionStorage` 15 min, `📋 Informe completo IA`), **Aviso Urgente en Vivo (`aviso_urgente.json` con caducidad 6/24/48h + botón `Entendido`)** y **12 interruptores de avisos por botón en `Mi Perfil`**.

## 3. Próximos Pasos (Reanudación desde `v163`)
1. Probar en móvil real `v163` (interruptores en `Mi Perfil`, Aviso Urgente en Vivo y Zona Admin).
2. Estudiar fuentes oficiales gratuitas verificadas antes de ampliar botones (`2x4` sin emojis) y activar *Secret Scanning / Push Protection* en GitHub web.
## 4. Comprobaciones Pendientes antes de Ampliar Botones (Cierre 2026-12-25)
- **Móvil real (`sw.js v163`):** Probar los 12 interruptores en `Mi Perfil`, publicar y retirar un Aviso Urgente en Vivo desde Zona Admin, probar `📋 Copiar informe completo IA`, Compartir y Buzón.
- **GitHub Web:** Verificar en `Actions` la ejecución verde de `actualizar_datos.py -> escudo_seguridad.py -> centinela_check.py` y activar *Secret scanning + Push protection* en `Settings -> Code security`.
- **Siguiente paso técnico (`v164`):** Investigar fuentes oficiales gratuitas verificadas (vehículos/MOVES, convenios colectivos de Burgos/sindicatos, transporte Miranda y peticiones vecinales) antes de pasar la cuadrícula de `2x3` con emojis a `2x4` sin emojis.
