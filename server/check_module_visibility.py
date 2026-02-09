import odoo
from odoo.modules.module import get_modules, get_module_path

odoo.tools.config.parse_config(['-c', r'C:\Program Files\Odoo 19.0.20251210\server\odoo.conf'])
print(f"Addons paths: {odoo.tools.config['addons_path']}")

mod_path = get_module_path('account_accountant')
print(f"Path for account_accountant: {mod_path}")

modules = get_modules()
if 'account_accountant' in modules:
    print("account_accountant found in modules list")
else:
    print("account_accountant NOT found in modules list")
