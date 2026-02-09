
# Script para listar bases de datos
try:
    env.cr.execute("SELECT datname FROM pg_database WHERE datistemplate = false;")
    rows = env.cr.fetchall()
    print("\n=== BASES DE DATOS ENCONTRADAS ===")
    for row in rows:
        print(f" - {row[0]}")
    print("==================================\n")
except Exception as e:
    print(f"ERROR: {e}")
