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

print("=== FORZANDO RECARGA COMPLETA DEL MÓDULO HELPDESK ===\n")

# Eliminar TODOS los datos del módulo helpdesk_community
# Esto forzará a Odoo a recargar todo desde los archivos XML
print("Eliminando todos los datos del módulo helpdesk_community...")
cur.execute("""
    DELETE FROM ir_model_data 
    WHERE module = 'helpdesk_community'
""")
deleted_data = cur.rowcount
print(f"✓ {deleted_data} registros eliminados")

# Confirmar cambios
conn.commit()
print("\n=== LIMPIEZA COMPLETADA ===")
print("\nEl módulo se recargará completamente desde los archivos XML en el próximo upgrade.")
print("\nEjecuta ahora:")
print(".\\python\\python.exe .\\server\\odoo-bin -c .\\server\\odoo.conf -d UPGRADE -u helpdesk_community --stop-after-init")

cur.close()
conn.close()
