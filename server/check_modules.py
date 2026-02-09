
import os
import sys

# Add Odoo server to path
sys.path.append(r"C:\Program Files\Odoo 19.0.20251210\server")
import odoo
from odoo.tools import config

def check_modules():
    config.parse_config(['--config', r"C:\Program Files\Odoo 19.0.20251210\server\odoo.conf"])
    db_name = "upgrade"
    registry = odoo.modules.registry.Registry(db_name)
    with registry.cursor() as cr:
        env = odoo.api.Environment(cr, odoo.SUPERUSER_ID, {})
        modules = env['ir.module.module'].search([('name', 'like', 'l10n_pe_edi'), ('state', '=', 'installed')])
        print("Installed Localization Modules:")
        for m in modules:
            print(f"- {m.name} ({m.state})")
        
        # Check for account_accountant
        acc = env['ir.module.module'].search([('name', '=', 'account_accountant')])
        if acc:
            print(f"Module account_accountant state: {acc.state}")
        else:
            print("Module account_accountant not found in database.")

if __name__ == "__main__":
    check_modules()
