@echo off
cd /d "%~dp0"
set ADB=adb
if exist platform-tools\adb.exe set ADB=platform-tools\adb.exe
%ADB% start-server
%ADB% wait-for-device
echo Generando informe... (tarda un minuto)
(
 echo ==== EQUIPO ====
 %ADB% shell getprop ro.product.model
 %ADB% shell getprop ro.build.version.release
 echo ==== MEMORIA ====
 %ADB% shell cat /proc/meminfo
 echo ==== ESPACIO ====
 %ADB% shell df -h /data
 echo ==== APPS DE SISTEMA ====
 %ADB% shell pm list packages -s
 echo ==== APPS INSTALADAS ====
 %ADB% shell pm list packages -3
 echo ==== APPS DESACTIVADAS ====
 %ADB% shell pm list packages -d
 echo ==== CONSUMO DE MEMORIA ====
 %ADB% shell dumpsys meminfo
) > informe-tablet.txt 2>&1
echo.
echo Listo: informe-tablet.txt  (mandaselo a Claude)
pause
