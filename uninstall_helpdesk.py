import xmlrpc.client

url = "http://localhost:8069"
db = "UPGRADE"
username = "admin"
password = "admin"

try:
    common = xmlrpc.client.ServerProxy('{}/xmlrpc/2/common'.format(url))
    uid = common.authenticate(db, username, password, {})
    
    if uid:
        models = xmlrpc.client.ServerProxy('{}/xmlrpc/2/object'.format(url))
        
        # Buscar el modulo instalado
        module_ids = models.execute_kw(db, uid, password, 'ir.module.module', 'search', [[['name', '=', 'support_tickets'], ['state', '=', 'installed']]])
        
        if module_ids:
            print(f"Desinstalando modulo support_tickets (ID: {module_ids})...")
            models.execute_kw(db, uid, password, 'ir.module.module', 'button_immediate_uninstall', [module_ids])
            print("Modulo desinstalado exitosamente.")
        else:
            print("El modulo 'support_tickets' no esta instalado o ya fue eliminado.")
            
            # Buscar si existe helpdesk nativo por si acaso
            helpdesk_ids = models.execute_kw(db, uid, password, 'ir.module.module', 'search', [[['name', '=', 'helpdesk'], ['state', '=', 'installed']]])
            if helpdesk_ids:
                 print("AVISO: Tienes instalado el modulo 'helpdesk' nativo (ID: {}). No lo borrare automaticamente para no perder datos oficiales.".format(helpdesk_ids))

    else:
        print("Error de autenticacion.")

except Exception as e:
    print(f"Error: {e}")
