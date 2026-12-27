# ESPECIFICACIÓN DE MEJORAS DEL ROBOT — AUDITORÍA DE URLs (MIRANDA AL DÍA)

## 1. AYUNTAMIENTO DE MIRANDA DE EBRO
### 1.1 Ofertas de Empleo Municipal — CERRADO
- **Rutas:** `/tipo-documentacion/ofertas-de-empleo/` y `/tipo-documentacion/ofertas-de-empleo/page/2/`
- **Lectura profunda:** Entrar en cada ficha `/documentacion/...` para leer texto y fechas completas.
- **Descartar automático:**
  - Procesos internos/judiciales: `ejecución de sentencia`, `promoción interna` (cuando no haya plazas de turno libre), `comisión de servicios`, `jefaturas de negociado`, `cabo`.
  - Procesos cerrados/antiguos: `listado definitivo`, `nombramiento`, `adjudicación`, o bases anteriores a `2026` sin plazo abierto vigente.
- **Dejar pasar y etiquetar:**
  - Si hay rango de fechas vigente (`Del DD/MM/AAAA al DD/MM/AAAA`): etiquetar **`Plazo abierto hasta DD/MM/AAAA`**.
  - Si dice `No abierto plazo de presentación de instancias` (bases 2026): **NO marcar como caducada**; etiquetar **`Bases publicadas · Pendiente apertura plazo BOE`**.
- **Destino en app:** `Miranda -> Ayudas` y proyectar en `Ayudas -> Empleo`.

### 1.2 Ayudas y Subvenciones Municipales — CERRADO
- **Rutas:** `/tipo-documentacion/ayudas-y-subvenciones/` y `/tipo-documentacion/subvenciones/` (incluye libros/material escolar, clubes, vivero empresas, centro histórico y cooperación).
- **Lectura profunda:** Entrar dentro de cada ficha y leer su plazo real.
- **Filtro:** Si el plazo ya venció (`f_fin < hoy` o dice *Cerrado/Finalizado plazo*), descartar. Si está vigente o es continua, publicar con su fecha límite.
- **Destino en app:** `Miranda -> Ayudas` y proyectar en `Ayudas` (`Becas`, `Vivienda` o `Continuas` según temática).

### 1.3 Contratos Públicos 2026 — DESCARTADA CARPETA DE ADJUDICACIONES
- **Decisión:** NO rastrear `/tipo-documentacion/contratos-publicos-2026/` porque solo contiene contratos ya adjudicados y cerrados.
- **Cobertura:** Las licitaciones con plazo abierto para presentar ofertas/presupuestos ya entran por el `/feed/` oficial de noticias del Ayuntamiento en `Miranda -> Local`.

### 1.4 Actividades y Eventos — CERRADO
- **Rutas:** `/evento-sitemap.xml` (cubre `/eventos-miranda/`, `Actividades`, `Talleres`, `Casa de Igualdad`, `Centro Cívico`, `Centro Mayores`, `Ludoteca`).
- **Lectura profunda:** Entrar en cada `/evento/` y leer el rango de fechas (`DD/MM/AAAA - DD/MM/AAAA`). Si la fecha fin ya pasó, descartar; si es vigente, publicar con su fecha.
- **Destino en app:** `Miranda -> Cultura` + tarjeta fija directa a la cartelera en vivo (`citylok.com` Miranda de Ebro).

### 1.5 Impresos Oficiales — CERRADO
- **Ruta:** `/tipo-documentacion/impresos-oficiales/` (y `/page/2/`).
- **Decisión:** No meter 19 tarjetas sueltas en el feed diario. Agrupar los impresos útiles del vecino (Autorización Empadronamiento, Bonificación IBI Familia Numerosa, Pliego Descargo Policía Local, Instancia General, Obras/Vía Pública, Quema Huerta, Certificados, Catastro y Modelo 030 Hacienda C/ Concepción Arenal 46 · Tel. 947 347 042) como recurso fijo en `Trámites` / `Miranda` (o futuro botón `Trámites` si pasamos a `2x4`).
- **Arquitectura acordada:** Noticias/Avisos limitados a últimos 3 días en paginación (con rescate a 4–5 días si está vacío; 30 días en buscador). Ayudas/Empleo con plazo abierto se mantienen mientras dure el plazo. Posibilidad de ampliar `2x3` a `2x4` al terminar la auditoría de fuentes.

### 1.6 Calendario Fiscal, Padrón y Sede Electrónica — GUARDADO
- **Carácter:** Guía anual recurrente (mismos meses cada año).
- **Datos clave:** Agua/Basuras 4T (1 ene–5 mar), Vados (1 mar–5 may), Vehículos (1 abr–5 jun), IBI (4 may–6 jul y 1 oct–7 dic), pago tarjeta/Bizum, Tel. Recaudación `947 34 91 12`, Cita Previa `947 497 497` y Volante Padrón.
- **Contenidos verificados dentro de portales `jcyl.es`:**
  - **Dependencia (`IAPA 1454`):** Ayuda domicilio, teleasistencia, centros día, prestación cuidador familiar y descanso cuidador. Tels: `983 415 194` / `983 412 251` / `012` y CEAS Miranda.
  - **Renta Garantizada de Ciudadanía + Club de los 60:** Prestación económica continua familias vulnerables + viajes/programas mayores.
  - **ECYL (`empleo.jcyl.es`):** Ofertas empleo, cursos gratuitos y Cita Previa ECYL (aclarar en ficha que para inscribirse exige alta como demandante ECYL y acceso con Cl@ve, certificado o usuario).
  - **Juventud (`juventud.jcyl.es`):** Carné Joven, Cursos Monitor Tiempo Libre en Burgos, Campos Voluntariado (hasta 17/01/2027) e Instalaciones Verano (hasta 04/01/2027).
  - **Consumo (`consumo.jcyl.es`):** Reclamaciones, arbitraje gratuito y red de alerta.

## 3. BOCYL (Boletín Oficial de Castilla y León — `bocyl.jcyl.es/rss.do`)
- **Filtro estricto obligatorio:** Descartar nombramientos universitarios, libre designación, promoción interna, extravío de certificados, recursos judiciales, impacto ambiental y Administración Local ajena a `Miranda de Ebro` / `Burgos`.
- **Dejar pasar solo:** Ayudas, subvenciones, becas y oferta de empleo público libre de ámbito `Castilla y León`, `Burgos` o `Miranda de Ebro`.

## 4. INCIBE (`incibe.es/ciudadania/avisos/feed` y `/ciudadania`)
- **Hallazgo crítico WAF:** Exige cabeceras completas de navegador (`Chrome` + `Accept` + `Accept-Language`); con `Mozilla/5.0` simple devuelve `Request Rejected`.
- **Contenido útil:** Avisos de estafas/smishing en tiempo real (`Alertas`) + guías prácticas de seguridad digital y línea gratuita `017` (`Trámites` / `Guías`).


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
