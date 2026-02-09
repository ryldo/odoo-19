
print("\n=== INICIANDO ASIGNACIÓN DE PERMISOS ===")
try:
    # 1. Buscar tu usuario
    user = env['res.users'].search([('login', '=', 'jheydenryldo@gmail.com')], limit=1)
    if not user:
        print("--> No encontré al usuario por correo, buscando al 'admin'...")
        user = env.ref('base.user_admin')
    
    print(f"--> Usuario objetivo: {user.name} (ID: {user.id})")

    # 2. Buscar los grupos de seguridad de WhatsApp
    group_user = env.ref('whatsapp_community.group_whatsapp_community_user', raise_if_not_found=False)
    group_admin = env.ref('whatsapp_community.group_whatsapp_community_admin', raise_if_not_found=False)

    if not group_admin:
        print("--> ERROR: No encuentro el grupo 'Administrator'. ¿Está instalado el módulo?")
    else:
        # 3. Asignar permisos via SQL Directo (Infalible)
        env.cr.execute("INSERT INTO res_groups_users_rel (gid, uid) VALUES (%s, %s) ON CONFLICT DO NOTHING", (group_user.id, user.id))
        env.cr.execute("INSERT INTO res_groups_users_rel (gid, uid) VALUES (%s, %s) ON CONFLICT DO NOTHING", (group_admin.id, user.id))
        
        # Invalidamos caché para que Odoo se entere
        user.invalidate_recordset()
        
        print(f"--> ¡ÉXITO! Se han inyectado permisos SQL para: {user.name}")

    env.cr.commit()
    print("========================================\n")

except Exception as e:
    print(f"ERROR: {e}")
