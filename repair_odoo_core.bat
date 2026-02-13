@echo off
set PATH=c:\Program Files\Odoo 19.0.20251210\thirdparty;%PATH%
echo ========================================
echo REPARANDO NUCLEO DE ODOO (MODULO WEB)
echo ========================================
echo.
echo Esto va a forzar la reinstalacion del modulo 'web' y 'base'.
echo Esto suele arreglar los errores 500 en assets.js/css.
echo.
echo Por favor ESPERA a que termine.
echo.
"c:\Program Files\Odoo 19.0.20251210\python\python.exe" "c:\Program Files\Odoo 19.0.20251210\server\odoo-bin" -c "c:\Program Files\Odoo 19.0.20251210\server\odoo.conf" -d upgrade --update=web,base --stop-after-init
echo.
echo ========================================
echo Reparacion finalizada. Iniciando Odoo...
echo ========================================
echo.
"c:\Program Files\Odoo 19.0.20251210\python\python.exe" "c:\Program Files\Odoo 19.0.20251210\server\odoo-bin" -c "c:\Program Files\Odoo 19.0.20251210\server\odoo.conf"
