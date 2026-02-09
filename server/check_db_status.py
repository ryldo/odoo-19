
import os
import sys

# Add Odoo server to path
sys.path.append(r"C:\Program Files\Odoo 19.0.20251210\server")
import odoo
from odoo.tools import config

def check_config():
    config.parse_config(['--config', r"C:\Program Files\Odoo 19.0.20251210\server\odoo.conf"])
    db_name = "upgrade"
    registry = odoo.registry(db_name)
    with registry.cursor() as cr:
        env = odoo.api.Environment(cr, odoo.SUPERUSER_ID, {})
        account_count = env['account.account'].search_count([])
        print(f"Total accounts in {db_name}: {account_count}")
        
        journals = env['account.journal'].search([('type', '=', 'sale')])
        for j in journals:
            print(f"Journal: {j.name} (Code: {j.code})")

if __name__ == "__main__":
    check_config()
