import odoo
from odoo import api, SUPERUSER_ID
from odoo.modules.registry import Registry

def get_view_arch():
    odoo.tools.config.parse_config(['--config', r"C:\Program Files\Odoo 19.0.20251210\server\odoo.conf"])
    db_name = 'upgrade'
    registry = Registry(db_name)
    with registry.cursor() as cr:
        env = api.Environment(cr, SUPERUSER_ID, {})
        view = env.ref('uom.product_uom_form_view')
        # Use a file to avoid terminal truncation
        with open('uom_arch.xml', 'w', encoding='utf-8') as f:
            f.write(view.arch)
        print("Arch written to uom_arch.xml")

if __name__ == "__main__":
    get_view_arch()
