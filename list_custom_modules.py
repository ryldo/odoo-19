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
    modules = env['ir.module.module'].search([('state','=','installed')])
    
    print("INSTALLED MODULES (Custom/Migrated):")
    for m in modules:
        # Filter Odoo SA modules mostly
        if 'Odoo S.A.' not in (m.author or '') and 'OPeru' in (m.author or ''):
             print(f"  - {m.name} (Author: {m.author})")
        elif 'OPeru' not in (m.author or '') and 'Odoo S.A.' not in (m.author or ''):
             print(f"  - {m.name} (Author: {m.author})")

    # Specifically check modules related to 'account' or 'purchase' that are custom
    print("\nRELEVANT MODULES (Account/Purchase):")
    relevant = env['ir.module.module'].search([('state','=','installed'), '|', ('name', 'ilike', 'account'), ('name', 'ilike', 'purchase')])
    for m in relevant:
        if 'Odoo S.A.' not in (m.author or ''):
            print(f"  - {m.name} (Author: {m.author})")

    print("\n--- Check complete ---")
