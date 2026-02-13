import xmlrpc.client

url = "http://localhost:8069"
db = "upgrade"  # Corregido a minusculas
username = "admin"
password = "admin" # Probaremos admin/admin primero, si falla probaremos openpgpwd

try:
    print(f"Conectando a {url} DB: {db}...")
    common = xmlrpc.client.ServerProxy('{}/xmlrpc/2/common'.format(url))
    
    # Intentar autenticar con admin/admin
    uid = common.authenticate(db, username, password, {})
    
    # Si falla, intentar con admin/openpgpwd
    if not uid:
        print("Fallo admin/admin. Probando admin/openpgpwd...")
        password = "openpgpwd"
        uid = common.authenticate(db, username, password, {})

    if uid:
        print(f"¡Conectado exitosamente con UID {uid}!")
        models = xmlrpc.client.ServerProxy('{}/xmlrpc/2/object'.format(url))
        
        # Lista de modulos a buscar y eliminar
        target_modules = ['support_tickets', 'helpdesk']
        
        for mod_name in target_modules:
            print(f"Buscando modulo: {mod_name}...")
            # Buscar si esta instalado
            module_ids = models.execute_kw(db, uid, password, 'ir.module.module', 'search', [[['name', '=', mod_name], ['state', '=', 'installed']]])
            
            if module_ids:
                print(f"Encontrado {mod_name} (ID: {module_ids}). Desinstalando...")
                try:
                    models.execute_kw(db, uid, password, 'ir.module.module', 'button_immediate_uninstall', [module_ids])
                    print(f"¡{mod_name} desinstalado correctamente!")
                except Exception as e:
                     print(f"Error al desinstalar {mod_name}: {e}")
            else:
                print(f"El modulo '{mod_name}' no aparece como 'instalado'.")

    else:
        print("Error de autenticacion: No se pudo conectar con admin/admin ni admin/openpgpwd.")

except Exception as e:
    print(f"Error critico: {e}")
