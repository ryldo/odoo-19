import sys
import os

# Configurar path
server_path = os.path.abspath("server")
sys.path.append(server_path)

import odoo
from odoo.modules.registry import Registry

db_name = "upgrade"
config_file = os.path.join(server_path, "odoo.conf")

print("=== REPARACION DE VISTAS ROTAS POR MODULO ELIMINADO ===\n")

try:
    odoo.tools.config.parse_config(['-c', config_file])
    registry = Registry.new(db_name)
    
    with registry.cursor() as cr:
        # 1. Buscar vistas que referencian al modulo eliminado 'helpdesk'
        print("Buscando vistas huerfanas de 'helpdesk'...")
        
        # Buscar vistas que contengan 'helpdesk' en su definicion
        query = """
            SELECT id, name, type, key 
            FROM ir_ui_view 
            WHERE arch_db LIKE '%helpdesk%' 
            OR key LIKE 'helpdesk%'
        """
        cr.execute(query)
        broken_views = cr.fetchall()
        
        if broken_views:
            print(f"¡Encontradas {len(broken_views)} vistas sospechosas!")
            for vid, name, vtype, key in broken_views:
                print(f" -> Eliminando vista: ID {vid} - {name} ({key})")
                try:
                    # Intentar borrar
                    cr.execute("DELETE FROM ir_ui_view WHERE id = %s", (vid,))
                except Exception as e:
                    print(f"    Error al borrar vista {vid}: {e}")
                    # Si falla borrar (por FK), intentar desactivar
                    cr.execute("ROLLBACK")
                    print(f"    Intentando desactivar vista {vid}...")
                    cr.execute("UPDATE ir_ui_view SET active=False WHERE id = %s", (vid,))
            
            print("\nVistas limpiadas. Confirmando cambios...")
            cr.commit()
        else:
            print("No se encontraron vistas con referencias a 'helpdesk'.")

        # 2. Buscar assets especificos en ir_asset (Odoo 19 usa ir_asset para bundles)
        print("\nBuscando assets web huerfanos...")
        query_assets = """
            SELECT id, name, path 
            FROM ir_asset 
            WHERE path LIKE '%helpdesk%' 
            OR name LIKE '%helpdesk%'
        """
        cr.execute(query_assets)
        broken_assets = cr.fetchall()
        
        if broken_assets:
            print(f"¡Encontrados {len(broken_assets)} assets rotos!")
            for aid, name, path in broken_assets:
                print(f" -> Eliminando asset: ID {aid} - {name} ({path})")
                cr.execute("DELETE FROM ir_asset WHERE id = %s", (aid,))
            
            cr.commit()
        else:
            print("No se encontraron assets huerfanos en ir_asset.")

        # 3. Limpiar attachaments huerfanos
        print("\nLimpiando attachments relacionados...")
        cr.execute("DELETE FROM ir_attachment WHERE url LIKE '%helpdesk%'")
        cr.commit()

        print("\n¡Reparación completada! Ahora reinicia Odoo.")

except Exception as e:
    print(f"\nError critico: {e}")
