import sys
import os

# Configurar path
server_path = os.path.abspath("server")
sys.path.append(server_path)

import odoo
from odoo.modules.registry import Registry

db_name = "upgrade"
config_file = os.path.join(server_path, "odoo.conf")

print("=== REPARACION DE ERROR DE DESINSTALACION (KeyError) ===\n")

try:
    odoo.tools.config.parse_config(['-c', config_file])
    registry = Registry.new(db_name)
    
    with registry.cursor() as cr:
        # Lista de modelos fantasmas que estan causando el crash
        ghost_models = [
            'helpdesk.team', 
            'helpdesk.ticket', 
            'helpdesk.stage', 
            'helpdesk.tag', 
            'helpdesk.ticket.type',
            'helpdesk.sla'
        ]
        
        print("1. Eliminando referencias en ir_model_data (xml_id)...")
        # Esto soluciona el KeyError: 'helpdesk.team' al desinstalar
        for model in ghost_models:
            print(f"   - Buscando referencias a '{model}'...")
            cr.execute("DELETE FROM ir_model_data WHERE model = %s", (model,))
            cleaned = cr.rowcount
            if cleaned > 0:
                print(f"     -> {cleaned} referencias eliminadas.")
        
        print("\n2. Eliminando Menus y Vistas residuales...")
        # Borramos cualquier menu o vista que apunte a estos modelos
        # (Esto borra el icono zombie)
        for model in ghost_models:
            cr.execute("DELETE FROM ir_ui_menu WHERE action LIKE %s", (f'%{model}%',))
            cr.execute("DELETE FROM ir_act_window WHERE res_model = %s", (model,))
            cr.execute("DELETE FROM ir_ui_view WHERE model = %s", (model,))
        
        print("\n3. Forzando estado 'uninstalled'...")
        # Marcamos el modulo como desinstalado para que Odoo no lo intente cargar mas
        modules = ['helpdesk', 'helpdesk_community', 'helpdesk_mgmt', 'helpdesk_lite']
        for mod in modules:
            cr.execute("UPDATE ir_module_module SET state = 'uninstalled' WHERE name = %s", (mod,))
            if cr.rowcount > 0:
                print(f"   -> Modulo '{mod}' marcado como desinstalado.")

        print("\n4. Limpieza final de tablas (Drop Tables)...")
        # Borrar tablas fisicas si existen
        tables = [
            'helpdesk_ticket', 
            'helpdesk_team', 
            'helpdesk_stage', 
            'helpdesk_tag', 
            'helpdesk_ticket_type',
            'helpdesk_sla'
        ]
        for table in tables:
            cr.execute(f"DROP TABLE IF EXISTS {table} CASCADE")

        cr.commit()
        print("\n¡Reparación completada! Reinicia Odoo.")

except Exception as e:
    print(f"\nError: {e}")
