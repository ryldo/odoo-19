
import os
import sys

# Add Odoo server to path
sys.path.append(r"C:\Program Files\Odoo 19.0.20251210\server")
import odoo
from odoo.tools import config

def debug_uninstallable():
    config.parse_config(['--config', r"C:\Program Files\Odoo 19.0.20251210\server\odoo.conf", '--addons-path', r"c:\program files\odoo 19.0.20251210\server\odoo\addons,c:\Program Files\Odoo 19.0.20251210\server\custom_addons"])
    db_name = "upgrade"
    registry = odoo.modules.registry.Registry(db_name)
    with registry.cursor() as cr:
        env = odoo.api.Environment(cr, odoo.SUPERUSER_ID, {})
        
        # Try to load l10n_pe_edi_catalog
        module_name = 'l10n_pe_edi_catalog'
        print(f"Checking module: {module_name}")
        
        try:
            from odoo.modules.module import get_module_path, Manifest
            m_path = get_module_path(module_name)
            print(f"Module path: {m_path}")
            if not m_path:
                print("Module path NOT FOUND by Odoo")
                return
                
            manifest = Manifest.for_addon(module_name)
            print(f"Manifest found: {manifest}")
            
            # Check dependencies
            print(f"Dependencies: {manifest.get('depends')}")
            
            # Try to import the python package
            import importlib
            print(f"Attempting to import odoo.addons.{module_name}")
            importlib.import_module(f'odoo.addons.{module_name}')
            print("Import successful!")
            
        except Exception as e:
            import traceback
            print(f"Error during module check/import: {e}")
            traceback.print_exc()

if __name__ == "__main__":
    debug_uninstallable()
