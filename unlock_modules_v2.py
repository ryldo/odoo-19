import sys
import os

server_path = os.path.abspath("server")
sys.path.append(server_path)

import odoo
from odoo import api, SUPERUSER_ID
# Importar registry explicitamente
from odoo.modules.registry import Registry

db_name = "upgrade"
# Usamos el path completo al config
config_file = os.path.join(server_path, "odoo.conf")

print(f"Desbloqueando DB: {db_name} con {config_file}...")

try:
    odoo.tools.config.parse_config(['-c', config_file])
    
    # Inicializar registro correctamente
    registry = Registry.new(db_name)
    
    with registry.cursor() as cr:
        env = api.Environment(cr, SUPERUSER_ID, {})
        
        # Buscar modulos 'to remove' o 'to upgrade'
        stuck_modules = env['ir.module.module'].search([('state', 'in', ['to remove', 'to upgrade', 'to install'])])
        
        if stuck_modules:
            print(f"Modulos Atascados: {stuck_modules.mapped('name')}")
            for mod in stuck_modules:
                mod.write({'state': 'installed'})
                print(f" -> {mod.name} reiniciado a 'installed'")
            cr.commit()
            print("¡EXITO! Modulos desbloqueados.")
        else:
            print("No se encontraron modulos en estado intermedio.")
            
            # Buscar el de helpdesk especificamente y forzarlo a 'installed' si esta 'uninstallable'
            helpdesk = env['ir.module.module'].search([('name', '=', 'helpdesk')])
            print(f"Estado de Helpdesk: {helpdesk.state}")
            print("Intenta desinstalar de nuevo desde la web.")

except Exception as e:
    print(f"Error: {e}")
