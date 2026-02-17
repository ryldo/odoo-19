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
    
    view = env.ref('base.res_config_settings_view_form')
    arch = view.get_combined_arch()
    
    import xml.etree.ElementTree as ET
    root = ET.fromstring(arch)
    
    company = env.company
    print(f"Brute-forcing values for required UI fields in {company.name}...")
    
    config_model = env['res.config.settings']
    # We'll use a dummy config record to see the field metadata
    dummy_config = config_model.new({})
    
    for field_node in root.findall(".//field"):
        name = field_node.get('name')
        req = field_node.get('required')
        if req and req != "0":
            if name in dummy_config._fields:
                field_obj = dummy_config._fields[name]
                # If it's a related field to company_id, we fix the company
                if hasattr(field_obj, 'related') and field_obj.related and field_obj.related[0] == 'company_id':
                    company_field = field_obj.related[1]
                    val = getattr(company, company_field)
                    if not val and val != 0:
                        print(f"  Fixing company field: {company_field} (Req by UI: {name})")
                        # Set default based on type
                        if field_obj.type == 'many2one':
                             # Find ANY record of that model
                             target_model = field_obj.comodel_name or env[company._name]._fields[company_field].comodel_name
                             res = env[target_model].search([], limit=1)
                             if res:
                                 company.write({company_field: res.id})
                                 print(f"    Set to {res.id}")
                        elif field_obj.type == 'char':
                             company.write({company_field: 'Default'})
                        elif field_obj.type == 'selection':
                             # Get first selection value
                             selection = env[company._name]._fields[company_field].selection
                             if selection:
                                 company.write({company_field: selection[0][0]})

    cr.commit()
    print("\n--- Brute Force End ---")
