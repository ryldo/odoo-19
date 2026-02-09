
print("\n=== FORZANDO CONFIGURACIÓN PROFESIONAL DE HELPDESK ===")
try:
    # 1. Crear Etapas si no existen (Estilo Enterprise)
    Stage = env['helpdesk.stage']
    s_new = Stage.search([('name', '=', 'Nuevo')], limit=1) or Stage.create({'name': 'Nuevo', 'sequence': 10, 'is_new': True})
    s_prog = Stage.search([('name', '=', 'En Proceso')], limit=1) or Stage.create({'name': 'En Proceso', 'sequence': 20})
    s_done = Stage.search([('name', '=', 'Resuelto')], limit=1) or Stage.create({'name': 'Resuelto', 'sequence': 30, 'is_close': True})
    
    print("--> Etapas configuradas.")

    # 2. Crear un Equipo de ejemplo
    Team = env['helpdesk.team']
    team = Team.search([], limit=1) or Team.create({'name': 'Soporte Técnico', 'color': 1})
    print(f"--> Equipo: {team.name}")

    # 3. Crear un Ticket para que el Kanban NO ESTÉ VACÍO
    Ticket = env['helpdesk.ticket']
    if not Ticket.search_count([]):
        Ticket.create({
            'name': 'Error en conexión de servidor',
            'partner_id': env['res.partner'].search([], limit=1).id,
            'team_id': team.id,
            'stage_id': s_new.id,
            'priority': '3', # URGENE
            'kanban_state': 'normal',
            'user_id': env.uid,
            'color': 2,
        })
        print("--> Ticket de prueba creado.")

    # 4. Asegurar que el Dashboard aparezca en el menú
    # Buscamos el menú y forzamos su acción
    menu = env['ir.ui.menu'].search([('name', '=', 'Información General')], limit=1)
    if menu:
        print(f"--> Menú Dashboard encontrado (ID: {menu.id})")
    else:
        print("--> ADVERTENCIA: Menú Dashboard no encontrado. Verifique la actualización del módulo.")

    env.cr.commit()
    print("=== CONFIGURACIÓN COMPLETADA CON ÉXITO ===\n")

except Exception as e:
    print(f"ERROR: {e}")
