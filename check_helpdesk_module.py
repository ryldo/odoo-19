import psycopg2

# Conectar a PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="UPGRADE",
    user="openpg",
    password="openpgpwd"
)

cur = conn.cursor()

print("=== VERIFICANDO ESTADO DEL MÓDULO HELPDESK ===\n")

# Verificar si el módulo está instalado
cur.execute("""
    SELECT name, state 
    FROM ir_module_module 
    WHERE name = 'helpdesk_community'
""")

result = cur.fetchone()
if result:
    print(f"Módulo encontrado: {result[0]}")
    print(f"Estado: {result[1]}")
else:
    print("⚠ El módulo helpdesk_community NO está en la base de datos")
    print("Necesitas instalarlo primero desde la interfaz de Odoo")

cur.close()
conn.close()
