# Guía Completa de Miranda al Día (en lenguaje normal)

## 1. ¿Qué es Miranda al Día?
Es una aplicación gratuita y sin registro que reúne en un solo sitio toda la información oficial útil para vivir en Miranda de Ebro: emergencias, alertas del tiempo y carreteras, ayudas y becas, ofertas de empleo público, trámites del Ayuntamiento, colegios, cultura y el CD Mirandés.

## 2. La cabecera de arriba
- **Izquierda (`❓ Guía`):** Abre esta explicación completa en cualquier momento.
- **Derecha (`☀️ Máx/Mín`):** Muestra el tiempo actual en Miranda de Ebro (se actualiza solo cada 30 minutos). Si lo pulsas, abre la previsión de varios días de AEMET Miranda de Ebro.
- **Debajo del título:**
  - **`Buzón`:** Para enviar sugerencias, avisar si ves un enlace roto o proponer mejoras.
  - **`Perfil`:** Para elegir el tamaño de letra (**Normal**, **Media** o **Grande**) y encender o apagar los avisos de cada botón.

## 3. Los 4 botones principales de abajo
1. **Urgencias:** Teléfonos directos de 1 toque (112, Policía Local y Nacional, Bomberos, Hospital Santiago Apóstol, Farmacia de Guardia actualizada hoy en Miranda, Bus Urbano L1/L2, Renfe y Apoyo Confidencial 016).
2. **Alertas:** Avisos activos en tiempo real de AEMET (viento, nieve, lluvia, niebla, temperaturas en Burgos/Condado de Treviño), tráfico DGT (AP-1, N-I, A-1), cortes de calle o agua en Miranda y alertas de estafas de INCIBE (017).
3. **Ayudas (`2x4` — 8 apartados):**
   - **Continuas:** Ayudas que se pueden pedir todo el año (Bono Social Eléctrico, Dependencia, Renta Garantizada, cita Sacyl, etc.).
   - **Vivienda:** Alquiler, rehabilitación, eficiencia energética, hipotecas.
   - **Familia:** Natalidad, conciliación, comedores, familias numerosas, juventud.
   - **Mayores:** Dependencia (`983 415 194` / `012`), ayuda a domicilio, descanso del cuidador, Club de los 60 y jubilación.
   - **Becas:** Becas de estudio, libros RELEO PLUS, transporte escolar y universidad.
   - **Empleo:** Ofertas de empleo público del Ayuntamiento de Miranda y Junta CyL, ECYL y ayudas al autoempleo.
   - **Energía:** Bono Social Eléctrico y Térmico, placas solares y ahorro energético.
   - **Salud:** Cita previa Centro de Salud Miranda Este/Oeste (Sacyl), campañas de vacunación y reembolsos sanitarios.
4. **Miranda (`2x4` — 8 apartados):**
   - **Local:** Noticias del Ayuntamiento de Miranda, obras, transportes y Centro de Interpretación.
   - **Educación:** Avisos, admisiones y enlaces de los 13 colegios, institutos, FP y escuelas de Miranda.
   - **Cultura:** Agenda cultural, cine, teatro, biblioteca y talleres municipales vigentes.
   - **Ayudas:** Subvenciones municipales y plazas de empleo público del Ayuntamiento de Miranda.
   - **Bandos:** Bandos de Alcaldía, avisos de recogida de basuras y comunicaciones oficiales.
   - **Mirandés:** Actualidad oficial del CD Mirandés.
   - **Trámites:** Impresos oficiales agrupados (empadronamiento, IBI, Policía Local, obras), calendario fiscal de recibos, pago online y Hacienda Miranda.
   - **Empresas:** Miranda Empresas, vivero de empresas, suelo industrial y ayudas a autónomos/comercio.

## 4. ¿Cómo se ordenan las noticias y cómo usar el Buscador?
- En cada botón ves primero las novedades de los **últimos 3 días** (si un botón no tiene nada en 3 días, rescata automáticamente hasta 5 días para no dejar la pantalla vacía) y todas las ayudas que siguen con **plazo abierto**.
- Si buscas algo de hace más tiempo (hasta **30 días atrás**), escríbelo en la barra superior **`🔍 Buscar en toda la app...`**.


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
