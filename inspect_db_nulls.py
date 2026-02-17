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
    
    # Query database directly for nulls in res_company
    cr.execute("SELECT column_name FROM information_schema.columns WHERE table_name = 'res_company';")
    cols = [r[0] for r in cr.fetchall()]
    
    company_id = 1 # Grupo Upgrade
    cr.execute(f"SELECT * FROM res_company WHERE id = {company_id}")
    row = cr.fetchone()
    company_data = dict(zip(cols, row))
    
    print(f"Checking Company ID {company_id} for NULL values in suspicious fields:")
    suspicious = [
        'po_lock', 'po_double_validation', 'account_price_include', 
        'tax_calculation_rounding_method', 'quick_edit_mode',
        'fiscalyear_last_day', 'fiscalyear_last_month'
    ]
    
    for s in suspicious:
        if s in company_data:
            print(f"  {s}: {company_data[s]}")
        else:
            print(f"  {s}: NOT FOUND IN DB")

    # Look for ANY nulls that might be important
    # We filter out known technical fields
    ignore = ['create_uid', 'write_uid', 'create_date', 'write_date', 'logo_web', 'favicon']
    print("\nOther NULL fields in res_company:")
    for col, val in company_data.items():
        if val is None and col not in ignore and not col.endswith('_id'):
            print(f"  {col} is NULL")

    print("\n--- Check complete ---")
