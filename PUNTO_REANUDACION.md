# 📋 HOJA DE RUTA Y MEJORAS PENDIENTES — ESCUDO CIUDADANO
*(Actualizado tras pruebas reales en móvil)*

1. **👁️ [PRIORIDAD 1] Ajuste de Vista / Tamaño (`Normal` · `Mediana +` · `Grande ++`):**
   * Ampliar ligeramente el botón **Mi Perfil** en cabecera.
   * Dentro de **Mi Perfil**, botón **`👁️ Ajustar vista / tamaño`** que abre una ventana modal fija y limpia (sin vista previa) con:
     - Barra deslizante horizontal moderna de 3 posiciones (`Normal`, `Mediana +`, `Grande ++`) construida sobre 3 zonas táctiles grandes (funciona tanto tocando directamente en cada opción como deslizando, con margen lateral `>=28px` para no activar el gesto "atrás" del móvil).
     - Botón grande **`✅ Aplicar y volver`** que guarda en `localStorage`, cierra los modales y devuelve directo a la pantalla principal ya adaptada.
   * Aplicar tope máximo seguro (`clamp(12px, 3.6vw, 14px)`) en los 4 botones inferiores (**Alertas**, **Ayudas**, **Miranda**, **Buzón**) para que en `320px` nunca se partan ni pisen el contador rojo.

2. **⚡ [PRIORIDAD 2] DGT y AEMET 100 % en Tiempo Real + Hora Exacta (`HH:MM`):**
   * Sustituir en cada ciclo de 30 min las alertas DGT/AEMET por la foto real en vivo (manteniendo las anteriores solo si falla la descarga oficial) para que los accidentes resueltos desaparezcan en <30 min.
   * Mostrar **Fecha + Hora** únicamente en alertas/avisos que traigan hora oficial real (no inventar hora en convocatorias sin hora).

3. **🏙️ [PRIORIDAD 3] Sub-botones de Miranda (Biblioteca, Cultura, Cine, Bandos):**
   * Desplegar los accesos directos municipales verificados dentro de la pestaña **Miranda**.

4. **📤 [PRIORIDAD 4] Compartir por WhatsApp / Menú Nativo + Sello `NUEVO` (<24h) + Filtro de Ámbito (`Miranda/Burgos` vs `Castilla y León`).**
