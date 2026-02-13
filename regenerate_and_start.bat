@echo off
set PATH=c:\Program Files\Odoo 19.0.20251210\thirdparty;%PATH%
echo ========================================
echo Regenerando Assets de Odoo 19
echo ========================================
echo.
echo IMPORTANTE: Este proceso puede tardar varios minutos
echo Espera a que aparezca "HTTP service (werkzeug) running"
echo.
echo ========================================
echo.
"c:\Program Files\Odoo 19.0.20251210\python\python.exe" "c:\Program Files\Odoo 19.0.20251210\server\odoo-bin" -c "c:\Program Files\Odoo 19.0.20251210\server\odoo.conf" -d upgrade --update=web,base --stop-after-init
echo.
echo ========================================
echo Assets regenerados. Iniciando servidor normal...
echo ========================================
echo.
"c:\Program Files\Odoo 19.0.20251210\python\python.exe" "c:\Program Files\Odoo 19.0.20251210\server\odoo-bin" -c "c:\Program Files\Odoo 19.0.20251210\server\odoo.conf"
