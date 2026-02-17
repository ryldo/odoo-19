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
    # Create a dummy record to trigger defaults and compute
    try:
        config = config_model.create({})
        print("Checking required fields on res.config.settings:")
        for name, field in config._fields.items():
            if field.required:
                val = getattr(config, name)
                related_info = f" (Related: {field.related})" if hasattr(field, 'related') and field.related else ""
                print(f"  - {name}: {val}{related_info}")
                if not val and field.type != 'boolean':
                    print(f"    !!! MISSING VALUE for required field: {name}")
    except Exception as e:
        print(f"Error during config.create: {e}")

    print("\n--- Deep check complete ---")
