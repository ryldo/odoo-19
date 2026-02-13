import sys
import os
import shutil

server_path = os.path.abspath("server")
sys.path.append(server_path)

import odoo
from odoo.modules.registry import Registry

db_name = "upgrade"
config_file = os.path.join(server_path, "odoo.conf")

print("=== LIMPIEZA PROFUNDA DE ODOO ===\n")

try:
    # 1. Limpiar archivos de cache del sistema de archivos
    print("1. Limpiando archivos de cache del sistema...")
    cache_dirs = [
        os.path.join(server_path, "odoo", "__pycache__"),
        os.path.join(server_path, "addons", "__pycache__"),
        os.path.join(server_path, "custom_addons", "__pycache__"),
    ]
    
    for cache_dir in cache_dirs:
        if os.path.exists(cache_dir):
            try:
                shutil.rmtree(cache_dir)
                print(f"   - Eliminado: {cache_dir}")
            except:
                pass
    
    # 2. Limpiar base de datos
    print("\n2. Limpiando cache de base de datos...")
    odoo.tools.config.parse_config(['-c', config_file])
    registry = Registry.new(db_name)
    
    with registry.cursor() as cr:
        # Limpiar TODOS los assets
        print("   - Eliminando assets compilados...")
        cr.execute("DELETE FROM ir_attachment WHERE url LIKE '/web/content/%'")
        cr.execute("DELETE FROM ir_attachment WHERE name LIKE 'web_icon_data%'")
        cr.execute("DELETE FROM ir_attachment WHERE name LIKE '/web/assets/%'")
        
        # Forzar recompilacion de vistas
        print("   - Invalidando vistas...")
        cr.execute("UPDATE ir_ui_view SET write_date = NOW() WHERE type = 'qweb'")
        
        # Limpiar cache de modelos
        print("   - Limpiando cache de modelos...")
        cr.execute("DELETE FROM ir_model_data WHERE model = 'ir.ui.view.custom'")
        
        # Limpiar sesiones antiguas
        print("   - Limpiando sesiones antiguas...")
        cr.execute("DELETE FROM ir_http WHERE create_date < NOW() - INTERVAL '1 day'")
        
        cr.commit()
        print("\n¡Limpieza completada!")
        print("\nPasos siguientes:")
        print("1. Reinicia el servidor Odoo")
        print("2. Limpia la cache del navegador (Ctrl+Shift+Delete)")
        print("3. Recarga Odoo con Ctrl+F5")
        print("4. Activa modo desarrollador desde Ajustes")

except Exception as e:
    print(f"\nError durante limpieza: {e}")
    print("Algunas operaciones pueden haber fallado, pero continua con el reinicio.")
