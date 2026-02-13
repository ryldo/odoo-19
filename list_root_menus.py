import sys
import os

# Configurar path
server_path = os.path.abspath("server")
sys.path.append(server_path)

import odoo
from odoo.modules.registry import Registry

db_name = "upgrade"
server_path = os.path.abspath("server")
config_file = os.path.join(server_path, "odoo.conf")

try:
    odoo.tools.config.parse_config(['-c', config_file])
    registry = Registry.new(db_name)
    
    with registry.cursor() as cr:
        # Consulta SQL directa para evitar seguridad de ir.rule (ver todo como root)
        query = """
            SELECT m.id, m.name, m.web_icon 
            FROM ir_ui_menu m 
            WHERE m.parent_id IS NULL
            ORDER BY m.sequence
        """
        cr.execute(query)
        menus = cr.fetchall()
        
        print("=== LISTA DE MENUS RAIZ (APP DASHBOARD) ===")
        for mid, name, icon in menus:
            print(f"ID: {mid} | Nombre: {name} | Icono: {icon}")

except Exception as e:
    print(f"Error: {e}")
