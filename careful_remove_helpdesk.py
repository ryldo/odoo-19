import sys
import os

# Configurar path
server_path = os.path.abspath("server")
sys.path.append(server_path)

import odoo
from odoo.modules.registry import Registry

db_name = "upgrade"
config_file = os.path.join(server_path, "odoo.conf")

print("=== OPERACION DE LIMPIEZA CUIDADOSA: HELPDESK ===\n")

try:
    odoo.tools.config.parse_config(['-c', config_file])
    registry = Registry.new(db_name)
    
    with registry.cursor() as cr:
        env = odoo.api.Environment(cr, odoo.SUPERUSER_ID, {})
        
        # 1. Identificar el modulo
        modules_to_remove = env['ir.module.module'].search([
            ('name', 'in', ['helpdesk', 'helpdesk_community', 'helpdesk_mgmt']),
            ('state', '=', 'installed')
        ])
        
        if modules_to_remove:
            print(f"Modulos instalados encontrados: {modules_to_remove.mapped('name')}")
            print("Ejecutando desinstalacion ESTANDAR (Segura)...")
            # Esto dispara el proceso oficial de Odoo que limpia vistas y assets
            modules_to_remove.button_immediate_uninstall()
            print(" -> Desinstalacion completada por Odoo.")
        else:
            print("El modulo parece NO estar instalado en el sistema (es un fantasma).")

        # 2. Limpieza de Menus Zombies (Esto es lo que quita el icono si el modulo ya se fue)
        print("\nBuscando menus residuales 'Helpdesk'...")
        # Buscamos menus que se llamen Helpdesk y no tengan padre (Nivel raiz)
        menus = env['ir.ui.menu'].search([
            ('name', 'ilike', 'Helpdesk'),
            ('parent_id', '=', False) 
        ])
        
        if menus:
            print(f"Encontrados {len(menus)} menus raiz 'Helpdesk'. Eliminando...")
            for menu in menus:
                print(f" -> Borrando Menu: {menu.name} (ID: {menu.id})")
                menu.unlink()
            cr.commit()
            print("Iconos eliminados.")
        else:
            print("No se encontraron menús raiz llamados 'Helpdesk'.")

        print("\n¡Operacion Finalizada! Reinicia Odoo y refresca el navegador.")

except Exception as e:
    print(f"\nError: {e}")
