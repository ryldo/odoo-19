import sys
import os

server_path = os.path.abspath("server")
sys.path.append(server_path)

import odoo
from odoo.modules.registry import Registry

db_name = "upgrade"
config_file = os.path.join(server_path, "odoo.conf")

def fix_all_required():
    print("=== EMPEZANDO REPARACION GLOBAL DE CAMPOS OBLIGATORIOS ===\n")
    try:
        odoo.tools.config.parse_config(['-c', config_file])
        registry = Registry.new(db_name)
        
        with registry.cursor() as cr:
            env = odoo.api.Environment(cr, odoo.SUPERUSER_ID, {})
            company = env.company
            print(f"Compania: {company.name} (ID: {company.id})")
            
            updates = {}
            
            # Campos base de account
            if not company.fiscalyear_last_day:
                updates['fiscalyear_last_day'] = 31
            if not company.fiscalyear_last_month:
                updates['fiscalyear_last_month'] = '12'
            if not company.account_price_include:
                updates['account_price_include'] = 'tax_excluded'
                
            # Campos de account_accountant (migrados)
            # Usamos getattr por si el modulo no esta cargado o el campo no existe
            for field in [
                'generate_deferred_expense_entries_method',
                'deferred_expense_amount_computation_method',
                'generate_deferred_revenue_entries_method',
                'deferred_revenue_amount_computation_method'
            ]:
                if hasattr(company, field) and not getattr(company, field):
                    if 'deferred' in field and 'method' in field:
                        if 'computation' in field:
                            updates[field] = 'day'
                        else:
                            updates[field] = 'on_validation'

            if updates:
                print(f"Actualizando campos: {updates}")
                company.write(updates)
                cr.commit()
                print("¡Cambios guardados exitosamente!")
            else:
                print("No se encontraron campos obligatorios vacíos en los sospechosos habituales.")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    fix_all_required()
