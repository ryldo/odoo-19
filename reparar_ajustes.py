import sys
import os

server_path = os.path.abspath("server")
sys.path.append(server_path)

import odoo
from odoo.modules.registry import Registry

db_name = "upgrade"
config_file = os.path.join(server_path, "odoo.conf")

def fix_all_mandatory_settings():
    print("=== REPARACION INTEGRAL DE CAMPOS OBLIGATORIOS (ODOO 19) ===\n")
    try:
        odoo.tools.config.parse_config(['-c', config_file])
        registry = Registry.new(db_name)
        
        with registry.cursor() as cr:
            env = odoo.api.Environment(cr, odoo.SUPERUSER_ID, {})
            company = env.company
            print(f"Empresa: {company.name}")
            
            # 1. Campos Base (res.company)
            vals = {}
            if not company.fiscalyear_last_day:
                print(" -> Corrigiendo fiscalyear_last_day")
                vals['fiscalyear_last_day'] = 31
            if not company.fiscalyear_last_month:
                print(" -> Corrigiendo fiscalyear_last_month")
                vals['fiscalyear_last_month'] = '12'
            if not company.account_price_include:
                print(" -> Corrigiendo account_price_include")
                vals['account_price_include'] = 'tax_excluded'
            
            # 2. Campos de Enterprise/Accountant (si existen)
            # Estos campos son famosos por dar problemas en migraciones a v19
            enterprise_fields = [
                'generate_deferred_expense_entries_method',
                'deferred_expense_amount_computation_method',
                'generate_deferred_revenue_entries_method',
                'deferred_revenue_amount_computation_method'
            ]
            
            for field in enterprise_fields:
                if field in company._fields:
                    value = getattr(company, field)
                    if not value:
                        print(f" -> Corrigiendo {field}")
                        if 'computation' in field:
                            vals[field] = 'day'
                        else:
                            vals[field] = 'on_validation'
            
            if vals:
                print(f"Aplicando cambios: {vals}")
                company.write(vals)
                cr.commit()
                print("\n¡Reparación exitosa! Intenta guardar los ajustes en Odoo ahora.")
            else:
                print("\nNo se detectaron campos base vacíos. Si el error persiste, puede ser un campo de un módulo específico (ej: Localización Peruana).")

    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    fix_all_mandatory_settings()
