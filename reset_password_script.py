
# Script para restablecer contraseñas
try:
    # Buscar el usuario por su correo
    login_email = 'jheydenryldo@gmail.com'
    user = env['res.users'].search([('login', '=', login_email)])
    
    if user:
        user.write({'password': 'admin123'})
        print(f"--> EXITOSO: Contraseña de {login_email} cambiada a 'admin123'")
    else:
        print(f"--> AVISO: No se encontro el usuario {login_email}")

    # También asegurar que el admin tenga esa contraseña
    admin = env.ref('base.user_admin')
    if admin:
        admin.write({'password': 'admin123'})
        print("--> EXITOSO: Contraseña de admin cambiada a 'admin123'")

    env.cr.commit()
except Exception as e:
    print(f"--> ERROR: {e}")
