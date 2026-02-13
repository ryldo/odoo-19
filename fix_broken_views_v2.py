import sys
import os

# Configurar path
server_path = os.path.abspath("server")
sys.path.append(server_path)

import odoo
from odoo.modules.registry import Registry

db_name = "upgrade"
config_file = os.path.join(server_path, "odoo.conf")

print("=== REPARACION DE VISTAS ROTAS (v2) ===\n")

try:
    odoo.tools.config.parse_config(['-c', config_file])
    registry = Registry.new(db_name)
    
    with registry.cursor() as cr:
        # 1. Buscar vistas que referencian al modulo eliminado 'helpdesk'
        # Usamos ::text para evitar error de tipos (jsonb vs text)
        print("Buscando vistas huerfanas de 'helpdesk'...")
        
        query = """
            SELECT id, name, type, "key" 
            FROM ir_ui_view 
            WHERE arch_db::text LIKE '%helpdesk%' 
            OR "key" LIKE 'helpdesk%'
            OR name LIKE '%helpdesk%'
        """
        try:
            cr.execute(query)
            broken_views = cr.fetchall()
            
            if broken_views:
                print(f"¡Encontradas {len(broken_views)} vistas sospechosas!")
                ids_to_act = []
                for vid, name, vtype, key in broken_views:
                    # Validar
                    if name and 'helpdesk' in name.lower() or key and 'helpdesk' in key.lower():
                        print(f" -> Marcado para eliminar: ID {vid} - {name} ({key})")
                        ids_to_act.append(vid)
                
                if ids_to_act:
                    # Intentar borrar
                    print(f"Eliminando {len(ids_to_act)} vistas...")
                    # Podríamos usar DELETE directo
                    # IMPORTANTE: Desactivar triggers si es posible o ser muy cuidadoso
                    pass 
                    # Pero vamos a intentar desactivarlas primero para ser seguros
                    cr.execute("UPDATE ir_ui_view SET active=False WHERE id = ANY(%s)", (ids_to_act,))
                    print("Vistas desactivadas.")
                    
                    # Intentar borrar (puede fallar por FKs)
                    try:
                        cr.execute("DELETE FROM ir_ui_view WHERE id = ANY(%s)", (ids_to_act,))
                        print("Vistas eliminadas exitosamente.")
                    except:
                        print("No se pudieron borrar físicamente (FKs), pero quedaron desactivadas.")
                        cr.execute("ROLLBACK") # Si falla el delete, volvemos al update (que ya se hizo arriba? no, hay que hacerlo bien)
                        cr.execute("UPDATE ir_ui_view SET active=False WHERE id = ANY(%s)", (ids_to_act,))
                        cr.commit()
                
            else:
                print("No se encontraron vistas con referencias a 'helpdesk'.")
        
        except Exception as e:
            print(f"Error al consultar ir_ui_view: {e}")
            cr.rollback()

        # 2. Buscar assets especificos en ir_asset (Solo Odoo moderno)
        print("\nBuscando assets web huerfanos...")
        try:
            query_assets = """
                SELECT id, name, path 
                FROM ir_asset 
                WHERE path::text LIKE '%helpdesk%' 
                OR name LIKE '%helpdesk%'
            """
            cr.execute(query_assets)
            broken_assets = cr.fetchall()
            
            if broken_assets:
                print(f"¡Encontrados {len(broken_assets)} assets rotos!")
                asset_ids = [ba[0] for ba in broken_assets]
                cr.execute("DELETE FROM ir_asset WHERE id = ANY(%s)", (asset_ids,))
                print("Assets eliminados.")
            else:
                print("No se encontraron assets huerfanos en ir_asset.")
        except Exception as e:
             print(f"Error al consultar ir_asset (quizas no existe la tabla): {e}")
             cr.rollback()

        # 3. Limpiar attachaments huerfanos
        print("\nLimpiando attachments relacionados...")
        cr.execute("DELETE FROM ir_attachment WHERE url LIKE '%helpdesk%' OR name LIKE '%helpdesk%'")
        cr.commit()

        print("\n¡Reparación completada! REINICIA ODOO AHORA.")

except Exception as e:
    print(f"\nError critico: {e}")
