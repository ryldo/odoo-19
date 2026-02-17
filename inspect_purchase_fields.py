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
    company = env.company
    
    print(f"Purchase related fields for {company.name}:")
    fields = [f for f in company._fields if 'purchase' in f or 'po_' in f or 'receipt' in f]
    for f in fields:
        print(f"  - {f}: {getattr(company, f)}")

    print("\n--- End ---")
