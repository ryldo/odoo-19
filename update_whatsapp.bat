@echo off
set PATH=c:\Program Files\Odoo 19.0.20251210\thirdparty;%PATH%
echo ========================================
echo Actualizando modulo WhatsApp Community
echo ========================================
echo.

echo Actualizando modulo whatsapp_community en base de datos UPGRADE...
"c:\Program Files\Odoo 19.0.20251210\python\python.exe" "c:\Program Files\Odoo 19.0.20251210\server\odoo-bin" -c "c:\Program Files\Odoo 19.0.20251210\server\odoo.conf" -d UPGRADE -u whatsapp_community --stop-after-init

echo.
echo ========================================
echo Actualizacion completada!
echo ========================================
echo.
echo Presiona cualquier tecla para salir...
pause > nul
