
import os
import sys

# Add Odoo server to path
sys.path.append(r"C:\Program Files\Odoo 19.0.20251210\server")
import odoo
from odoo.tools import config

def force_install():
    config.parse_config(['--config', r"C:\Program Files\Odoo 19.0.20251210\server\odoo.conf", '--addons-path', r"c:\program files\odoo 19.0.20251210\server\odoo\addons,c:\Program Files\Odoo 19.0.20251210\server\custom_addons"])
    db_name = "upgrade"
    registry = odoo.modules.registry.Registry(db_name)
    with registry.cursor() as cr:
        env = odoo.api.Environment(cr, odoo.SUPERUSER_ID, {})
        
        # Update list
        print("Updating module list...")
        env['ir.module.module'].update_list()
        
        module_names = ['l10n_pe_edi_catalog', 'l10n_pe_edi_base', 'l10n_pe_edi_odoofact']
        
        for name in module_names:
            module = env['ir.module.module'].search([('name', '=', name)])
            print(f"Module {name} state: {module.state}")
            if module.state in ('uninstalled', 'uninstallable'):
                print(f"Marking {name} for installation...")
                module.button_install()
        
        cr.commit()
    
    # Now run the actual installation process
    print("Starting Odoo installation process...")
    # This might fail if run from within another script like this, but let's try
    # Alternatively, just stop here and run odoo-bin from outside
    print("Process marked. Now please run odoo-bin -u l10n_pe_edi_odoofact")

if __name__ == "__main__":
    force_install()
