import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="UPGRADE",
    user="openpg",
    password="openpgpwd"
)

cur = conn.cursor()

print("=== MÓDULOS RELACIONADOS CON HELPDESK ===\n")

# Buscar todos los módulos que contengan 'helpdesk' en su nombre
cur.execute("""
    SELECT name, state, author 
    FROM ir_module_module 
    WHERE name LIKE '%helpdesk%'
    ORDER BY name
""")

modules = cur.fetchall()
if modules:
    print("Módulos encontrados:")
    for mod in modules:
        print(f"  - {mod[0]}: {mod[1]} (by {mod[2]})")
else:
    print("No se encontraron módulos de helpdesk")

print("\n=== MODELOS HELPDESK ===\n")

# Buscar todos los modelos que contengan 'helpdesk'
cur.execute("""
    SELECT model, name 
    FROM ir_model 
    WHERE model LIKE '%helpdesk%'
    ORDER BY model
""")

models = cur.fetchall()
if models:
    print("Modelos encontrados:")
    for model in models:
        print(f"  - {model[0]}: {model[1]}")
else:
    print("No se encontraron modelos de helpdesk")

cur.close()
conn.close()
