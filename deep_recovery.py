
try:
    print("\n=== DIAGNOSTICO DE RECUPERACION ===")
    
    # 1. Buscar usuario jheydenryldo (incluyendo archivados)
    target_email = 'jheydenryldo@gmail.com'
    # active_test=False permite encontrar usuarios desactivados
    user = env['res.users'].with_context(active_test=False).search([('login', '=', target_email)], limit=1)
    
    if user:
        print(f"--> USUARIO ENCONTRADO: {user.name} (ID: {user.id})")
        print(f"--> Estado actual: {'Activo' if user.active else 'Archivado/Inactivo'}")
        
        # Reactivar y resetear password
        vals = {'password': 'admin123'}
        if not user.active:
            vals['active'] = True
            print("--> ACCION: Reactivando usuario...")
            
        user.write(vals)
        print(f"--> EXITO: Contraseña restablecida a 'admin123' para {target_email}")
    else:
        print(f"--> ALERTA CRITICA: El usuario {target_email} NO EXISTE en la base de datos {env.cr.dbname}")
        
        # Mostrar todos los usuarios existentes (incluyendo inactivos)
        all_users = env['res.users'].with_context(active_test=False).search([])
        print("\n--> Usuarios disponibles en esta BD:")
        for u in all_users:
            print(f"    - ID {u.id}: {u.name} ({u.login})")

    # 2. Verificar Administrador
    admin = env.ref('base.user_admin')
    admin.write({'password': 'admin123'})
    print(f"\n--> Admin password asegurado: admin / admin123")

    # 3. Listar Módulos 'custom' instalados para verificar avance
    print("\n=== MODULOS CUSTOM INSTALADOS ===")
    # Módulos que no son 'base' ni 'web' y están instalados
    custom_modules = env['ir.module.module'].search([
        ('state', '=', 'installed'),
        ('author', '!=', 'Odoo S.A.'),
        ('author', '!=', 'Odoo')
    ])
    for m in custom_modules:
        print(f" [INSTALADO] {m.name} - {m.shortdesc}")

    env.cr.commit()
    print("\n===================================")

except Exception as e:
    print(f"ERROR CRITICO: {e}")
