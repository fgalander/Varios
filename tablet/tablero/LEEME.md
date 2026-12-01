# Estación Claude (tablero de la tablet)

- **Publicado en:** https://claude.ai/artifact/VsVvA64ob27Kgo52aVhktq (privado: solo lo abre la cuenta dueña).
- **Fuente:** `index.html`. `maqueta.html` es la maqueta con datos de ejemplo.
- **Datos:**
  - Hora: Córdoba (America/Argentina/Cordoba).
  - Sesiones y tareas programadas: en vivo, del conector "Claude Code Remote", cada 1 minuto.
  - Clima: lo lee del documento `clima/cordoba` de la base del artifact. Formato:
    `{actual:{temp,desc,icono,max,min,viento}, horas:[{h,t,icono}], dias:[{d,min,max,icono}], actualizado}`;
    icono = sol | parcial | nube | lluvia | tormenta | luna.
