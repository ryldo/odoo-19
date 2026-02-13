import sys
import os

# Rutas para importar el framework
server_path = os.path.abspath("server")
sys.path.append(server_path)

import odoo
from odoo.modules.registry import Registry

db_name = "upgrade"
config_file = os.path.join(server_path, "odoo.conf")

print(f"INICIANDO LIMPIEZA FORZADA EN DB: {db_name}")

try:
    # Cargar configuracion y conectar a DB como ROOT
    odoo.tools.config.parse_config(['-c', config_file])
    registry = Registry.new(db_name)
    
    with registry.cursor() as cr:
        # 1. Identificar al culpable (helpdesk_community o helpdesk)
        target = 'helpdesk_community' # Probable culpable segun captura
        
        cr.execute("SELECT id, state FROM ir_module_module WHERE name = %s", (target,))
        res = cr.fetchone()
        
        if not res:
            # Intentar con 'helpdesk' nativo si no encuentra el community
            target = 'helpdesk'
            cr.execute("SELECT id, state FROM ir_module_module WHERE name = %s", (target,))
            res = cr.fetchone()
        
        if res:
            mod_id, state = res
            print(f"Modulo detectado: '{target}' (ID: {mod_id}, Estado: {state})")
            
            # 2. BORRAR REFERENCIAS DE DATOS (ir_model_data)
            # Esto evita el KeyError: helpdesk.team al intentar cargar cosas que no existen
            print("Eliminando referencias XML (ir_model_data)...")
            cr.execute("DELETE FROM ir_model_data WHERE module = %s", (target,))
            print(f" -> {cr.rowcount} registros limpiados.")
            
            # 3. FORZAR ESTADO A 'UNINSTALLED'
            # Esto hace que Odoo deje de cargarlo y quite el icono
            print("Forzando estado a 'uninstalled'...")
            cr.execute("UPDATE ir_module_module SET state = 'uninstalled' WHERE id = %s", (mod_id,))
            
            # 4. ELIMINAR TABLAS RESIDUALES (Limpieza profunda)
            # Solo si existen, borramos las tablas para liberar espacio
            tables_to_drop = ['helpdesk_ticket', 'helpdesk_team', 'helpdesk_stage', 'helpdesk_tag']
            for table in tables_to_drop:
                cr.execute(f"DROP TABLE IF EXISTS {table} CASCADE")
                print(f" -> Tabla '{table}' eliminada (si existia).")

            # Confirmar cambios
            cr.commit()
            print("\n¡EXITO! El modulo ha sido eliminado de la base de datos.")
            print("Reinicia Odoo y el icono habra desaparecido.")
            
        else:
            print("ERROR: No se encontro el modulo 'helpdesk' ni 'helpdesk_community' en la base de datos.")

except Exception as e:
    print(f"ERROR CRITICO: {e}")
