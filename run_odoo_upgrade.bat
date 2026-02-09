@echo off
set PATH=c:\Program Files\Odoo 19.0.20251210\thirdparty;%PATH%
echo Prepending wkhtmltopdf to PATH...
"c:\Program Files\Odoo 19.0.20251210\python\python.exe" "c:\Program Files\Odoo 19.0.20251210\server\odoo-bin" -c "c:\Program Files\Odoo 19.0.20251210\server\odoo.conf" -d upgrade
