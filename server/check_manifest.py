
import os
import sys

# Add Odoo server to path
sys.path.append(r"C:\Program Files\Odoo 19.0.20251210\server")
import odoo
from odoo.tools import config

def check_uninstallable_reason():
    config.parse_config(['--config', r"C:\Program Files\Odoo 19.0.20251210\server\odoo.conf", '--addons-path', r"c:\program files\odoo 19.0.20251210\server\odoo\addons,c:\Program Files\Odoo 19.0.20251210\server\custom_addons"])
    db_name = "upgrade"
    registry = odoo.modules.registry.Registry(db_name)
    with registry.cursor() as cr:
        env = odoo.api.Environment(cr, odoo.SUPERUSER_ID, {})
        
        module_name = 'l10n_pe_edi_catalog'
        module = env['ir.module.module'].search([('name', '=', module_name)])
        print(f"Module: {module_name}")
        print(f"State in DB: {module.state}")
        
        from odoo.modules.module import get_manifest
        manifest = get_manifest(module_name)
        print(f"Manifest found by get_manifest: {bool(manifest)}")
        
        if not manifest:
            print("Odoo CANNOT FIND the manifest in any addons path.")

if __name__ == "__main__":
    check_uninstallable_reason()
