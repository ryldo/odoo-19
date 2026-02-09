import odoorpc
import sys

try:
    # Conexión
    odoo = odoorpc.ODOO('localhost', port=8069)
    # Login
    odoo.login('UPGRADE', 'admin', 'admin')
    
    print("=== INICIALIZANDO DATOS DE SOPORTE ===\n")

    # Obtener modelos
    Team = odoo.env['helpdesk.team']
    Stage = odoo.env['helpdesk.stage']
    User = odoo.env['res.users']
    
    # Obtener ID de admin
    admin_ids = User.search([('login', '=', 'admin')])
    if not admin_ids:
        print("Error: No se encontró el usuario admin")
        sys.exit(1)
    admin_id = admin_ids[0]

    # 1. Crear Equipo por defecto
    team_ids = Team.search([('name', '=', 'Soporte al Cliente')])
    if not team_ids:
        Team.create({
            'name': 'Soporte al Cliente',
            'sequence': 1,
            'member_ids': [(6, 0, [admin_id])]
        })
        print("✓ Equipo 'Soporte al Cliente' creado")
    else:
        print("✓ Equipo 'Soporte al Cliente' ya existe")

    # 2. Crear Etapas
    stages = [
        {'name': 'Nuevo', 'sequence': 1, 'is_new': True, 'is_close': False},
        {'name': 'En Proceso', 'sequence': 10, 'is_new': False, 'is_close': False},
        {'name': 'Resuelto', 'sequence': 90, 'is_new': False, 'is_close': True},
        {'name': 'Cancelado', 'sequence': 100, 'is_new': False, 'is_close': True},
    ]
    
    for s in stages:
        stage_ids = Stage.search([('name', '=', s['name'])])
        if not stage_ids:
            Stage.create(s)
            print(f"✓ Etapa '{s['name']}' creada")
        else:
            # Actualizar flags por si acaso
            Stage.write(stage_ids, s)
            print(f"✓ Etapa '{s['name']}' verificada/actualizada")

    print("\n=== CONFIGURACIÓN COMPLETADA ===")

except Exception as e:
    print(f"Error: {e}")
