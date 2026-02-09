
import odoo
from odoo import api, SUPERUSER_ID
from odoo.tools import config

def get_view_arch():
    config.parse_config(['-c', r'c:\Program Files\Odoo 19.0.20251210\server\odoo.conf'])
    try:
        registry = odoo.registry(config['db_name'])
        with registry.cursor() as cr:
            env = api.Environment(cr, SUPERUSER_ID, {})
            # Get the view for account.move form
            # We want to see how l10n_latam_document_number or similar fields are placed.
            move = env['account.move'].browse(32)
            view_info = move.get_view(context={'lang': 'es_PE'}, view_type='form')
            with open(r'c:\Program Files\Odoo 19.0.20251210\server\move_view_arch.xml', 'w', encoding='utf-8') as f:
                f.write(view_info['arch'])
            print("Architectural view exported to move_view_arch.xml")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    get_view_arch()
