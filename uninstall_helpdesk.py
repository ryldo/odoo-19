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

print("=== DESINSTALANDO MÓDULO HELPDESK ===\n")

# Cambiar el estado del módulo a 'uninstalled'
cur.execute("""
    UPDATE ir_module_module 
    SET state = 'uninstalled' 
    WHERE name = 'helpdesk_community'
""")

# Eliminar todos los datos del módulo
cur.execute("""
    DELETE FROM ir_model_data 
    WHERE module = 'helpdesk_community'
""")

conn.commit()
print("✓ Módulo desinstalado correctamente")
print("\nAhora puedes instalarlo nuevamente desde la interfaz de Odoo")

cur.close()
conn.close()
