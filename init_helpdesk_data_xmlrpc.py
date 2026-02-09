import xmlrpc.client
import sys

url = "http://localhost:8069"
db = "UPGRADE"
username = "admin"
password = "admin"

print("=== INICIALIZANDO DATOS DE SOPORTE (XML-RPC) ===\n")

try:
    # 1. Autenticación
    common = xmlrpc.client.ServerProxy('{}/xmlrpc/2/common'.format(url))
    uid = common.authenticate(db, username, password, {})
    
    if not uid:
        print("Error: No se pudo autenticar")
        sys.exit(1)
        
    print(f"✓ Conectado como usuario ID: {uid}")
    
    models = xmlrpc.client.ServerProxy('{}/xmlrpc/2/object'.format(url))

    # 2. Crear Equipo
    team_ids = models.execute_kw(db, uid, password, 'helpdesk.team', 'search', [[['name', '=', 'Soporte al Cliente']]])
    
    if not team_ids:
        models.execute_kw(db, uid, password, 'helpdesk.team', 'create', [{
            'name': 'Soporte al Cliente', 
            'sequence': 1,
            'member_ids': [[6, 0, [uid]]]  # Asignar al admin
        }])
        print("✓ Equipo 'Soporte al Cliente' creado")
    else:
        print("✓ Equipo 'Soporte al Cliente' ya existe")

    # 3. Crear Etapas
    stages = [
        {'name': 'Nuevo', 'sequence': 1, 'is_new': True, 'is_close': False},
        {'name': 'En Proceso', 'sequence': 10, 'is_new': False, 'is_close': False},
        {'name': 'Resuelto', 'sequence': 90, 'is_new': False, 'is_close': True},
        {'name': 'Cancelado', 'sequence': 100, 'is_new': False, 'is_close': True},
    ]

    for s in stages:
        stage_ids = models.execute_kw(db, uid, password, 'helpdesk.stage', 'search', [[['name', '=', s['name']]]])
        
        if not stage_ids:
            models.execute_kw(db, uid, password, 'helpdesk.stage', 'create', [s])
            print(f"✓ Etapa '{s['name']}' creada")
        else:
            models.execute_kw(db, uid, password, 'helpdesk.stage', 'write', [stage_ids, s])
            print(f"✓ Etapa '{s['name']}' verificada/actualizada")

    print("\n=== CONFIGURACIÓN COMPLETADA ===")

except Exception as e:
    print(f"Error: {e}")
