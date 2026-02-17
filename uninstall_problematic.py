import sys
import os

# Add odoo paths
odoo_path = r'c:\Program Files\Odoo 19.0.20251210\server'
sys.path.append(odoo_path)

import odoo
from odoo import api, SUPERUSER_ID
from odoo.modules.registry import Registry

config_file = r'c:\Program Files\Odoo 19.0.20251210\server\odoo.conf'
odoo.tools.config.parse_config(['-c', config_file])
db_name = 'upgrade'

registry = Registry.new(db_name)
with registry.cursor() as cr:
    env = api.Environment(cr, SUPERUSER_ID, {})
    
    # Modules to uninstall
    to_uninstall = ['account_statement_reports', 'whatsapp_community']
    
    modules = env['ir.module.module'].search([('name', 'in', to_uninstall), ('state', '=', 'installed')])
    if modules:
        print(f"Uninstalling modules: {[m.name for m in modules]}")
        modules.button_immediate_uninstall()
        cr.commit()
        print("Uninstall successful.")
    else:
        print("No modules found to uninstall or already uninstalled.")

    print("\n--- Process complete ---")
