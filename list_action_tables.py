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

print("=== CONSULTANDO TABLAS DE ACCIONES ===\n")

# Listar todas las tablas que contienen 'action' en su nombre
cur.execute("""
    SELECT table_name 
    FROM information_schema.tables 
    WHERE table_schema = 'public' 
    AND table_name LIKE '%action%'
    ORDER BY table_name
""")

tables = cur.fetchall()
print("Tablas encontradas:")
for table in tables:
    print(f"  - {table[0]}")

cur.close()
conn.close()
