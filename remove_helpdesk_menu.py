import sys
import os
import json

server_path = os.path.abspath("server")
sys.path.append(server_path)

import odoo
from odoo.modules.registry import Registry

db_name = "upgrade"
config_file = os.path.join(server_path, "odoo.conf")

print("=== BUSCANDO MENU 'HELPDESK' PARA ELIMINAR ===\n")

try:
    odoo.tools.config.parse_config(['-c', config_file])
    registry = Registry.new(db_name)
    
    with registry.cursor() as cr:
        # Buscar en la columna 'name' (jsonb) o tabla de traducciones
        # Odoo 19: ir_ui_menu.name es JSONB { "en_US": "..." }
        
        # Opcion 1: Buscar en JSONB
        query = """
            SELECT id, name::text, web_icon 
            FROM ir_ui_menu 
            WHERE parent_id IS NULL 
            AND (name::text ILIKE '%Helpdesk%' OR web_icon ILIKE '%helpdesk%')
        """
        cr.execute(query)
        menus = cr.fetchall()
        
        if menus:
            print(f"¡ENCONTRADOS {len(menus)} MENUS CANDIDATOS!")
            for mid, name, icon in menus:
                # Verificamos si es el que queremos (Purple Icon usually has 'helpdesk' in path)
                print(f"  - ID: {mid} | Name: {name} | Icon: {icon}")
                
                # PREGUNTA SEGURIDAD: ¿Es 'Soporte al cliente' (nuestro) o 'Helpdesk' (nativo)?
                # Nuestro modulo se llama 'support_tickets'.
                # El nativo se llama 'helpdesk' o 'helpdesk_mgmt'.
                
                if "support_tickets" in str(icon):
                    print(f"    [SKIP] Este es TU modulo (Soporte al Cliente). NO SE TOCA.")
                else: 
                    print(f"    [DELETE] Eliminando menu nativo/fantasma...")
                    try:
                        # Borrar acciones vinculadas primero para evitar FK errors
                        cr.execute("UPDATE ir_ui_menu SET action = NULL WHERE id = %s", (mid,))
                        # Borrar menu
                        cr.execute("DELETE FROM ir_ui_menu WHERE id = %s", (mid,))
                        print("    -> ¡Menu Eliminado!")
                        cr.commit()
                    except Exception as e:
                        print(f"    Error al borrar: {e}")
                        cr.rollback()
        else:
            print("No se encontraron menús con nombre 'Helpdesk'.")
            
        print("\nOperación finalizada. Reinicia Odoo.")

except Exception as e:
    print(f"Error critico: {e}")
