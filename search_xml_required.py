import sys
import os
import re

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
    
    print("Searching for fields with required='1' in res.config.settings views...")
    
    # Get all views for res.config.settings
    views = env['ir.ui.view'].search([('model', '=', 'res.config.settings')])
    
    required_in_views = set()
    for view in views:
        try:
            arch = view.get_combined_arch()
            # Find fields with required="1" or similar
            # Pattern: matches <field name="field_name" ... required="1" ... />
            matches = re.findall(r'<field\s+[^>]*name=["\']([^"\']+)["\'][^>]*required=["\'](1|True|[\w\. =!]+)["\']', arch)
            for m_name, m_req in matches:
                required_in_views.add((m_name, m_req, view.xml_id or view.name))
        except Exception as e:
            continue

    print(f"Found {len(required_in_views)} required fields in views:")
    config = env['res.config.settings'].create({})
    
    for f_name, f_req, v_name in sorted(required_in_views):
        val = "N/A"
        try:
            val = getattr(config, f_name)
        except:
            pass
        print(f"  - Field: {f_name} | Required Cond: {f_req} | View: {v_name} | Current Value: {val}")

    print("\n--- End ---")
