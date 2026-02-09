import psycopg2
# from odoo.tools import config

# Configuración de conexión (tomada de odoo.conf)
dsn = "host=localhost port=5432 user=openpg password=openpgpwd sslmode=prefer"

def check_database(db_name):
    try:
        conn = psycopg2.connect(dsn + f" dbname={db_name}")
        cr = conn.cursor()
        
        # 1. Buscar usuario
        cr.execute("SELECT id, login, active FROM res_users WHERE login = 'jheydenryldo@gmail.com'")
        user = cr.fetchone()
        
        # 2. Buscar usuario 'admin' para ver si tiene otro login
        cr.execute("SELECT login FROM res_users WHERE id = 2")
        admin_login = cr.fetchone()
        
        # 3. Contar módulos custom
        cr.execute("SELECT count(*) FROM ir_module_module WHERE state='installed' AND author NOT IN ('Odoo S.A.', 'Odoo')")
        custom_count = cr.fetchone()[0]

        # 4. Verificar versión (si existe tabla)
        version = "Desconocida"
        try:
            cr.execute("SELECT count(*) FROM ir_module_module WHERE name='base' AND state='installed'")
            if cr.fetchone()[0]:
                cr.execute("SELECT latest_version FROM ir_module_module WHERE name='base'")
                version = cr.fetchone()[0]
        except:
            pass

        print(f"[{db_name}]")
        print(f"   > Versión Base: {version}")
        if user:
            print(f"   > ¡USUARIO ENCONTRADO! ID: {user[0]} | Activo: {user[2]}")
        else:
            print(f"   > Usuario 'jheydenryldo@gmail.com' NO encontrado.")
        
        print(f"   > Admin Login: {admin_login[0] if admin_login else 'N/A'}")
        print(f"   > Módulos Custom Instalados: {custom_count}")
        print("---------------------------------------------------")
        
        conn.close()
    except Exception as e:
        print(f"[{db_name}] ERROR AL CONECTAR: {e}")
        print("---------------------------------------------------")

try:
    print("\n=== INICIANDO BÚSQUEDA DEL TESORO ===\n")
    # Conectar a postgres para listar todas las BDs
    conn = psycopg2.connect(dsn + " dbname=postgres")
    cr = conn.cursor()
    cr.execute("SELECT datname FROM pg_database WHERE datistemplate = false AND datname != 'postgres'")
    dbs = [row[0] for row in cr.fetchall()]
    conn.close()

    for db in dbs:
        check_database(db)

except Exception as e:
    print(f"Error fatal: {e}")
