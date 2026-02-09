
# Script para listar usuarios
try:
    users = env['res.users'].search([])
    print("\n=== LISTA DE USUARIOS ENCONTRADOS ===")
    for u in users:
        print(f"Nombre: {u.name} | Login (Email): {u.login} | Estado: {u.active}")
    print("=====================================\n")
except Exception as e:
    print(f"ERROR: {e}")
