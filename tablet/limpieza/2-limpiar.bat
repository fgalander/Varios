@echo off
setlocal enabledelayedexpansion
cd /d "%~dp0"
set ADB=adb
if exist platform-tools\adb.exe set ADB=platform-tools\adb.exe
%ADB% start-server
%ADB% wait-for-device
echo.
echo === Sacando apps de paquetes.txt ===
for /f "usebackq eol=# tokens=1" %%p in ("paquetes.txt") do (
  %ADB% shell pm path %%p >nul 2>&1 && (
    echo  - %%p
    %ADB% shell pm uninstall -k --user 0 %%p >> limpieza.log 2>&1
  )
)
echo.
echo === Animaciones a 0.5x ===
%ADB% shell settings put global window_animation_scale 0.5
%ADB% shell settings put global transition_animation_scale 0.5
%ADB% shell settings put global animator_duration_scale 0.5
echo.
echo === Borrando cache de todas las apps ===
%ADB% shell pm trim-caches 999G
echo.
echo === Optimizando apps (puede tardar 5 a 15 minutos, no desconectar) ===
%ADB% shell cmd package bg-dexopt-job
echo.
echo === Reiniciando la tablet ===
%ADB% reboot
echo Listo. Detalle en limpieza.log
pause
