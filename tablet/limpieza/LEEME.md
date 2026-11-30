# Limpieza profunda de la tablet onn 8" (sin root)

Saca las apps de fábrica que consumen memoria usando **ADB** desde la PC (Windows).
No hace falta rootear, no se pierde la garantía y **todo se puede deshacer** con `3-restaurar.bat`.

## Preparar (una sola vez)

1. **En la tablet:**
   - *Ajustes → Acerca de la tablet* → tocar 7 veces **Número de compilación**.
   - *Ajustes → Sistema → Opciones para desarrolladores* → activar **Depuración por USB**.
2. **En la PC:**
   - Bajar **SDK Platform-Tools para Windows** desde la página oficial de Android
     (developer.android.com/tools/releases/platform-tools).
   - Descomprimirlo **dentro de esta carpeta**: tiene que quedar `limpieza\platform-tools\adb.exe`.
3. **Conectar** la tablet por USB. En la tablet aparece *¿Permitir depuración por USB?*:
   tildar **Permitir siempre desde esta computadora** → **Permitir**.

## Correr

| Paso | Archivo | Qué hace |
|---|---|---|
| 1 | `1-diagnostico.bat` | Genera `informe-tablet.txt` con RAM, espacio, todas las apps y cuánta memoria usa cada una. **Mandárselo a Claude** para ajustar la lista. |
| 2 | `2-limpiar.bat` | Saca las apps de `paquetes.txt`, baja animaciones a 0.5x, borra caché, optimiza las apps y reinicia. |
| 3 | `3-restaurar.bat` | Solo si algo deja de andar: vuelve a poner todas las apps y las animaciones como venían. |

Para conservar una app de la lista, ponerle `#` adelante en `paquetes.txt` antes del paso 2.

## Qué NO se toca

Servicios de Google Play, Play Store, Chrome, teclado, configuración, cámara, galería,
launcher ni nada del sistema de onn. Esas quedan hasta ver el informe.
