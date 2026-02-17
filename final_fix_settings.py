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
    companies = env['res.company'].search([])
    
    enterprise_fields = [
        'generate_deferred_expense_entries_method',
        'deferred_expense_amount_computation_method',
        'generate_deferred_revenue_entries_method',
        'deferred_revenue_amount_computation_method',
        'quick_edit_mode'
    ]
    
    for company in companies:
        print(f"Fixing company: {company.name}")
        vals = {}
        for field in enterprise_fields:
            if field in company._fields and not getattr(company, field):
                if 'computation' in field:
                    vals[field] = 'day'
                elif 'method' in field:
                    vals[field] = 'on_validation'
                elif field == 'quick_edit_mode':
                    vals[field] = 'out_and_in_invoices'
        
        if 'security_lead' in company._fields and not company.security_lead:
            vals['security_lead'] = 0.0
            
        if vals:
            print(f"  Updating: {vals}")
            company.write(vals)

    cr.commit()
    print("\n--- Fix complete ---")
