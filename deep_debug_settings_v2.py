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
    
    config_model = env['res.config.settings']
    try:
        config = config_model.create({})
        missing = []
        all_required = []
        for name, field in config._fields.items():
            if field.required:
                val = getattr(config, name)
                all_required.append(f"{name}: {val}")
                if not val and field.type != 'boolean' and val != 0:
                    missing.append(f"FIELD: {name} | TYPE: {field.type} | RELATED: {getattr(field, 'related', 'None')}")
        
        with open('required_fields_report.txt', 'w') as f:
            f.write("--- MISSING REQUIRED FIELDS ---\n")
            f.writelines("\n".join(missing))
            f.write("\n\n--- ALL REQUIRED FIELDS ---\n")
            f.writelines("\n".join(all_required))
            
        print(f"Report generated. Found {len(missing)} missing required fields.")
        for m in missing:
            print(m)
            
    except Exception as e:
        print(f"Error during check: {e}")
