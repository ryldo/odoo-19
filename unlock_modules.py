import sys
import os

# Configurar rutas para importar Odoo
server_path = os.path.abspath("server")
sys.path.append(server_path)

# Importar Odoo Framework
import odoo
from odoo import api, SUPERUSER_ID

# Configuracion
db_name = "upgrade"
config_file = os.path.join(server_path, "odoo.conf")

print(f"Iniciando desbloqueo en DB: {db_name}...")

try:
    # Cargar configuracion
    odoo.tools.config.parse_config(['-c', config_file, '-d', db_name])
    
    # Inicializar registro
    registry = odoo.registry(db_name)
    
    with registry.cursor() as cr:
        env = api.Environment(cr, SUPERUSER_ID, {})
        
        # Buscar modulos atascados (estado 'to upgrade', 'to remove', 'to install')
        stuck_modules = env['ir.module.module'].search([('state', 'in', ['to upgrade', 'to remove', 'to install'])])
        
        if stuck_modules:
            print(f"¡Modulos ATASCADOS encontrados!: {stuck_modules.mapped('name')}")
            print("Forzando estado a 'installed' para desbloquear...")
            
            # Resetear estado a 'installed' (como si nada hubiera pasado)
            for mod in stuck_modules:
                mod.write({'state': 'installed'})
                print(f" -> {mod.name} desbloqueado (ahora 'installed')")
            
            # Confirmar cambios en DB
            cr.commit()
            print("¡Base de datos DESBLOQUEADA exitosamente!")
            print("Ahora puedes intentar desinstalar nuevamente desde la web.")
        else:
            print("No se encontraron modulos atascados. El error 'Operation not valid' podria ser un bloqueo de PostgreSQL.")
            
            # Intentar limpiar bloqueos de instalacion genéricos
            # A veces queda basura en ir_module_module_dependency
            pass

except Exception as e:
    print(f"Error critico: {e}")
