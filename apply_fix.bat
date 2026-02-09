@echo off
"c:\Program Files\Odoo 19.0.20251210\python\python.exe" "c:\Program Files\Odoo 19.0.20251210\server\odoo-bin" shell -c "c:\Program Files\Odoo 19.0.20251210\server\odoo.conf" -d upgrade < "c:\Program Files\Odoo 19.0.20251210\fix_permissions.py"
