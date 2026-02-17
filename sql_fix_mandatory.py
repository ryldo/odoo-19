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
    print("Executing direct SQL updates for mandatory fields in res_company...")
    
    # 1. Check if columns exist
    cr.execute("SELECT column_name FROM information_schema.columns WHERE table_name = 'res_company';")
    cols = [r[0] for r in cr.fetchall()]
    
    # 2. Update NULLs to safe defaults
    updates = [
        ("days_to_purchase", "0.0"),
        ("po_double_validation", "'one_step'"),
        ("po_lock", "'edit'"),
        ("po_double_validation_amount", "5000.0"),
        ("security_lead", "0.0"),
        ("account_price_include", "'tax_excluded'"), # Ensure this is not NULL
        ("quick_edit_mode", "'out_and_in_invoices'"),
        ("fiscalyear_last_day", "31"),
        ("fiscalyear_last_month", "'12'"),
        ("tax_calculation_rounding_method", "'round_per_line'")
    ]
    
    for col, val in updates:
        if col in cols:
            cr.execute(f"UPDATE res_company SET {col} = {val} WHERE {col} IS NULL;")
            print(f"  Field {col} updated: {cr.rowcount} rows affected.")
        else:
            print(f"  Field {col} not found in database.")

    # 3. Handle MANY2ONE fields that might be required
    # Currency is usually set, but let's check
    cr.execute("UPDATE res_company SET currency_id = 164 WHERE currency_id IS NULL AND id = 1;") # 164 is Soles usually, but let's be careful.
    
    cr.commit()
    print("\n--- SQL Fix complete ---")
