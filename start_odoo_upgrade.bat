@echo off
set PATH=c:\Program Files\Odoo 19.0.20251210\thirdparty;%PATH%
echo ========================================
echo Iniciando Odoo 19 - Base de Datos UPGRADE
echo ========================================
echo.
echo Servidor iniciando en http://localhost:8069
echo Base de datos: UPGRADE
echo.
echo Presiona Ctrl+C para detener el servidor
echo ========================================
echo.
"c:\Program Files\Odoo 19.0.20251210\python\python.exe" "c:\Program Files\Odoo 19.0.20251210\server\odoo-bin" -c "c:\Program Files\Odoo 19.0.20251210\server\odoo.conf"
