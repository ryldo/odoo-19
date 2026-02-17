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
    
    print(f"Inspecting Peruvian fields for company {company.name}:")
    pe_fields = [f for f in company._fields if 'l10n_pe' in f]
    for f in pe_fields:
        try:
            val = getattr(company, f)
            if val is None:
                print(f"  - {f}: NULL")
        except:
            pass

    # Inspect other common modules fields
    print("\nInspecting other potentially required fields:")
    suspicious = ['account_sale_tax_id', 'account_purchase_tax_id', 'chart_template', 'country_id', 'currency_id']
    for s in suspicious:
        if s in company._fields:
            print(f"  - {s}: {getattr(company, s)}")

    print("\n--- End ---")
