import odoo
from odoo import api, SUPERUSER_ID
from odoo.tools import config

def check_admin_groups(db_name, config_path):
    config.parse_config(['-c', config_path])
    odoo.registry(db_name).check_signaling()
    registry = odoo.registry(db_name)
    with registry.cursor() as cr:
        env = api.Environment(cr, SUPERUSER_ID, {})
        admin = env['res.users'].search([('login', '=', 'admin')], limit=1)
        if not admin:
            print("Usuario 'admin' no encontrado.")
            return
        
        print(f"Usuario: {admin.name} (ID: {admin.id})")
        print("Grupos relevantes buscados:")
        group_ids = [
            'account.group_account_user',
            'account.group_account_manager',
            'base.group_no_one'
        ]
        
        for xml_id in group_ids:
            group = env.ref(xml_id, raise_if_not_found=False)
            if group:
                has_group = admin in group.users
                print(f"- {xml_id} ({group.name}): {'SÍ' if has_group else 'NO'}")
            else:
                print(f"- {xml_id}: No encontrado en la DB")

if __name__ == "__main__":
    db_name = 'upgrade'
    config_path = r'c:\Program Files\Odoo 19.0.20251210\server\odoo.conf'
    check_admin_groups(db_name, config_path)
