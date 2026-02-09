
import os
import sys

# Add Odoo server to path
sys.path.append(r"C:\Program Files\Odoo 19.0.20251210\server")
import odoo
from odoo.tools import config

def list_all_modules():
    config.parse_config(['--config', r"C:\Program Files\Odoo 19.0.20251210\server\odoo.conf", '--addons-path', r"c:\program files\odoo 19.0.20251210\server\odoo\addons,c:\Program Files\Odoo 19.0.20251210\server\custom_addons"])
    db_name = "upgrade"
    registry = odoo.modules.registry.Registry(db_name)
    with registry.cursor() as cr:
        env = odoo.api.Environment(cr, odoo.SUPERUSER_ID, {})
        # Force a module list update
        env['ir.module.module'].update_list()
        
        modules = env['ir.module.module'].search([('name', 'like', 'l10n_pe_edi')])
        print(f"Modules found in DB '{db_name}':")
        for m in modules:
            print(f"- {m.name} (State: {m.state})")

if __name__ == "__main__":
    list_all_modules()
