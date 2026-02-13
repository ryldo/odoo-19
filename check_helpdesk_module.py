import xmlrpc.client

url = "http://localhost:8069"
db = "upgrade"

# Lista de combinaciones
creds = [
    ("openpg", "openpgpwd"),
    ("admin", "admin"),
    ("admin", "openpgpwd"),
    ("admin", "123456"),
    ("admin", "master"),
]

common = xmlrpc.client.ServerProxy('{}/xmlrpc/2/common'.format(url))
models = xmlrpc.client.ServerProxy('{}/xmlrpc/2/object'.format(url))

success = False
for u, p in creds:
    print(f"Probando {u} / {p}...")
    try:
        uid = common.authenticate(db, u, p, {})
        if uid:
            print(f"¡CONECTADO! UID: {uid}")
            
            # Buscar modulo helpdesk NATIVO (el del icono morado)
            # Primero buscamos 'helpdesk'
            mod_ids = models.execute_kw(db, uid, p, 'ir.module.module', 'search', [[['name', '=', 'helpdesk'], ['state', '=', 'installed']]])
            if mod_ids:
                print(f"Modulo 'helpdesk' nativo encontrado (ID: {mod_ids}). Desinstalando...")
                models.execute_kw(db, uid, p, 'ir.module.module', 'button_immediate_uninstall', [mod_ids])
                print("¡Desinstalado!")
            else:
                print("'helpdesk' NO esta instalado.")
            
            # Buscar 'support_tickets' (nuestro custom)
            custom_ids = models.execute_kw(db, uid, p, 'ir.module.module', 'search', [[['name', '=', 'support_tickets'], ['state', '=', 'installed']]])
            if custom_ids:
                print(f"Modulo 'support_tickets' custom encontrado (ID: {custom_ids}). Desinstalando...")
                models.execute_kw(db, uid, p, 'ir.module.module', 'button_immediate_uninstall', [custom_ids])
                print("¡Desinstalado!")
            else:
                # Si no esta installed, quizas esta en 'to upgrade' o 'uninstallable'
                pass

            success = True
            break
    except Exception as e:
        print(f"Error al conectar: {e}")

if not success:
    print("No se pudo entrar a la DB 'upgrade'.")
