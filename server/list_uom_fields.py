import odoo
from odoo import api, SUPERUSER_ID
from odoo.modules.registry import Registry

def check_fields():
    odoo.tools.config.parse_config(['--config', r"C:\Program Files\Odoo 19.0.20251210\server\odoo.conf"])
    db_name = 'upgrade'
    registry = Registry(db_name)
    with registry.cursor() as cr:
        env = api.Environment(cr, SUPERUSER_ID, {})
        Uom = env['uom.uom']
        print("Fields in uom.uom:")
        for name, field in sorted(Uom._fields.items()):
            print(f"- {name}: {field.type}")

if __name__ == "__main__":
    check_fields()
