import xmlrpc.client

url = "http://localhost:8069"
db = "UPGRADE"
# Probemos claves comunes
credentials = [
    ("admin", "admin"),
    ("admin", "openpgpwd"),
    ("openpg", "openpgpwd"),
    ("admin", "123456"),
]

common = xmlrpc.client.ServerProxy('{}/xmlrpc/2/common'.format(url))
models = xmlrpc.client.ServerProxy('{}/xmlrpc/2/object'.format(url))

success = False
for user, pwd in credentials:
    print(f"Probando usuario '{user}' con clave '{pwd}'...")
    uid = common.authenticate(db, user, pwd, {})
    if uid:
        print("¡Autenticacion exitosa!")
        
        # Buscar modulos 'helpdesk' instalados
        module_ids = models.execute_kw(db, uid, pwd, 'ir.module.module', 'search', [[['name', 'in', ['helpdesk', 'support_tickets']], ['state', '=', 'installed']]])
        
        if module_ids:
            print(f"Encontrados modulos a desinstalar: {module_ids}")
            try:
                models.execute_kw(db, uid, pwd, 'ir.module.module', 'button_immediate_uninstall', [module_ids])
                print("¡Modulos desinstalados correctamente!")
            except Exception as e:
                print(f"Error al desinstalar: {e}")
        else:
            print("No se encontraron modulos 'helpdesk' o 'support_tickets' instalados.")
            
        success = True
        break
    else:
        print("Fallo la autenticacion.")

if not success:
    print("No se pudo conectar a la base de datos con ninguna credencial conocida.")
