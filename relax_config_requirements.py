import sys
import os

server_path = os.path.abspath("server")
sys.path.append(server_path)

import odoo
from odoo.modules.registry import Registry

db_name = "upgrade"
config_file = os.path.join(server_path, "odoo.conf")

print("=== RELAJANDO REQUISITOS DE VISTA DE CONFIGURACION ===\n")

try:
    odoo.tools.config.parse_config(['-c', config_file])
    registry = Registry.new(db_name)
    
    with registry.cursor() as cr:
        env = odoo.api.Environment(cr, odoo.SUPERUSER_ID, {})
        
        # Buscar la vista BASE de configuracion
        view = env.ref('base.res_config_settings_view_form')
        
        # Vamos a inyectar un atributo required="0" a los campos sospechosos usando herencia en memoria?
        # No, mejor modificamos la arquitectura si es custom, o buscamos la vista que lo define.
        
        suspicious_fields = [
            'auth_signup_uninvited',
            'lead_enrich_auto',
            'resource_calendar_id',
            'digest_emails',
            'digest_id',
            'fail_counter',
            'auth_signup_template_user_id'
        ]
        
        print("Buscando vistas que hacen estos campos requeridos...")
        
        query = """
            SELECT id, name, arch_db 
            FROM ir_ui_view 
            WHERE model = 'res.config.settings' 
            AND active = true
        """
        cr.execute(query)
        views = cr.fetchall()
        
        for vid, name, arch in views:
            arch_str = arch if arch else ""
            modified = False
            
            for field in suspicious_fields:
                # Buscar patrón: name="campo" ... required="1"
                # O required="True"
                if field in arch_str and ('required="1"' in arch_str or 'required="True"' in arch_str):
                    print(f" -> Encontrado '{field}' requerido en vista {name} (ID: {vid})")
                    # Reemplazar a la bruta required="1" por required="0" cerca del campo
                    # Esto es dificil con replace simple porque puede afectar otros campos
                    # Pero si hacemos un replace especifico...
                    
                    # Mejor opcion: Si es una vista heredada y SOLO hace eso, la desactivamos.
                    # Si es la base, es peligroso.
                    pass 

        # PLAN B: Desactivar las vistas de 'auth_signup' si no se usan
        # Auth Signup suele ser el culpable del 'auth_signup_uninvited'
        
        print("\nIntentando desactivar vista de Auth Signup Reset Password...")
        try:
            v = env.ref('auth_signup.res_config_settings_view_form')
            if v:
                print(f" -> Vista auth_signup encontrada. Revisando...")
                # No la desactivamos, pero podriamos.
        except:
            pass
            
        # PLAN C: Asignar valores a TODO lo que pueda ser requerido en res.company
        print("\nRevisando Company nuevamente...")
        company = env.company
        
        # Auth Signup Template
        if not company.auth_signup_template_user_id:
            # Buscar un usuario template por defecto
            template = env.ref('base.template_portal_user_id', raise_if_not_found=False)
            if template:
                print(" -> Asignando Default Portal User como template")
                company.auth_signup_template_user_id = template
        
        print("\n¡Listo! Intenta guardar ahora.")
        cr.commit()

except Exception as e:
    print(f"\nError: {e}")
