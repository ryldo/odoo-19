# Script para actualizar lista de módulos e instalar account_accountant
# Ejecutar desde la consola de Python de Odoo

import odoo
from odoo import api, SUPERUSER_ID

# Conectar a la base de datos
db_name = 'prueba'

with odoo.api.Environment.manage():
    registry = odoo.registry(db_name)
    with registry.cursor() as cr:
        env = api.Environment(cr, SUPERUSER_ID, {})
        
        # Actualizar lista de módulos
        print("Actualizando lista de módulos...")
        env['ir.module.module'].update_list()
        
        # Buscar el módulo account_accountant
        module = env['ir.module.module'].search([('name', '=', 'account_accountant')])
        
        if module:
            print(f"Módulo encontrado: {module.name}")
            print(f"Estado actual: {module.state}")
            
            if module.state == 'uninstalled':
                print("Instalando módulo account_accountant...")
                module.button_immediate_install()
                print("¡Módulo instalado exitosamente!")
            elif module.state == 'installed':
                print("El módulo ya está instalado")
            else:
                print(f"Estado del módulo: {module.state}")
        else:
            print("ERROR: Módulo account_accountant no encontrado")
        
        # Buscar el módulo account_statement_reports
        module2 = env['ir.module.module'].search([('name', '=', 'account_statement_reports')])
        
        if module2:
            print(f"\nMódulo encontrado: {module2.name}")
            print(f"Estado actual: {module2.state}")
            
            if module2.state == 'uninstalled':
                print("Instalando módulo account_statement_reports...")
                module2.button_immediate_install()
                print("¡Módulo instalado exitosamente!")
            elif module2.state == 'installed':
                print("El módulo ya está instalado")
        
        cr.commit()

print("\n¡Proceso completado!")
