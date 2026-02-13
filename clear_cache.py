import sys
import os

server_path = os.path.abspath("server")
sys.path.append(server_path)

import odoo
from odoo.modules.registry import Registry

db_name = "upgrade"
config_file = os.path.join(server_path, "odoo.conf")

print("Limpiando cache de Odoo...")

try:
    odoo.tools.config.parse_config(['-c', config_file])
    registry = Registry.new(db_name)
    
    with registry.cursor() as cr:
        # Limpiar cache de assets (CSS/JS compilados)
        print("1. Limpiando assets compilados...")
        cr.execute("DELETE FROM ir_attachment WHERE name LIKE 'web_icon_data%'")
        cr.execute("DELETE FROM ir_attachment WHERE res_model = 'ir.ui.view' AND name LIKE '/web/content/%'")
        
        # Limpiar cache de vistas
        print("2. Invalidando cache de vistas...")
        cr.execute("UPDATE ir_ui_view SET write_date = NOW()")
        
        # Limpiar cache de traducciones
        print("3. Limpiando cache de traducciones...")
        cr.execute("DELETE FROM ir_translation WHERE type = 'code' AND module = 'web'")
        
        cr.commit()
        print("\n¡Cache limpiada exitosamente!")
        print("Reinicia el servidor y refresca el navegador (Ctrl+F5)")

except Exception as e:
    print(f"Error: {e}")
