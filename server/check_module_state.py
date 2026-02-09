import sys
import os

server_path = r"c:\Program Files\Odoo 19.0.20251210\server"
if server_path not in sys.path:
    sys.path.append(server_path)

import odoo

def check_module():
    odoo.tools.config.parse_config(['-c', r'c:\Program Files\Odoo 19.0.20251210\server\odoo.conf'])
    registry = odoo.modules.registry.Registry.new('upgrade')
    with registry.cursor() as cr:
        env = odoo.api.Environment(cr, odoo.SUPERUSER_ID, {})
        module = env['ir.module.module'].search([('name', '=', 'l10n_pe_ple_sale_purchase')])
        if module:
            print(f"Module Status: {module.state}")
        else:
            print("Module not found")

if __name__ == "__main__":
    check_module()
