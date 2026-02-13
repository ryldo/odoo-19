import sys
import os

server_path = os.path.abspath("server")
sys.path.append(server_path)

import odoo
from odoo.modules.registry import Registry

db_name = "upgrade"
config_file = os.path.join(server_path, "odoo.conf")

print("=== REPARACION DE FILESTORE PERDIDO ===\n")

try:
    odoo.tools.config.parse_config(['-c', config_file])
    registry = Registry.new(db_name)
    
    with registry.cursor() as cr:
        # 1. Buscar attachments de assets web
        print("Buscando assets compilados en DB...")
        cr.execute("SELECT id, name, store_fname FROM ir_attachment WHERE name LIKE '%/web/assets/%' OR url LIKE '%/web/assets/%'")
        assets = cr.fetchall()
        
        if assets:
            print(f"¡Encontrados {len(assets)} assets registrados!")
            # Borrarlos de la DB para obligar a regenerarlos
            print("Eliminando registros de assets corruptos...")
            cr.execute("DELETE FROM ir_attachment WHERE name LIKE '%/web/assets/%' OR url LIKE '%/web/assets/%'")
            cr.commit()
            print("Registros eliminados. Odoo regenerara los archivos al reiniciar.")
        else:
            print("No se encontraron registros de assets en ir_attachment. (Esto es raro si tienes error 500)")
            
        # 2. Limpiar sequencias de assets (importante en Odoo moderno)
        print("Limpiando ir_asset...")
        cr.execute("DELETE FROM ir_asset WHERE path LIKE '%/web/assets/%'")
        cr.commit()

        print("\n¡Listo! Reinicia Odoo.")

except Exception as e:
    print(f"\nError: {e}")
