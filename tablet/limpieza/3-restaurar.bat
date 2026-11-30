@echo off
cd /d "%~dp0"
set ADB=adb
if exist platform-tools\adb.exe set ADB=platform-tools\adb.exe
%ADB% wait-for-device
echo Reinstalando todo lo de paquetes.txt...
for /f "usebackq eol=# tokens=1" %%p in ("paquetes.txt") do %ADB% shell cmd package install-existing %%p
%ADB% shell settings put global window_animation_scale 1
%ADB% shell settings put global transition_animation_scale 1
%ADB% shell settings put global animator_duration_scale 1
echo Listo.
pause
