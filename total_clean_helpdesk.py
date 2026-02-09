import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="UPGRADE",
    user="openpg",
    password="openpgpwd"
)

cur = conn.cursor()

print("=== LIMPIEZA TOTAL DE HELPDESK ===\n")

# 1. Eliminar TODAS las vistas relacionadas con helpdesk.ticket
print("1. Eliminando vistas de helpdesk.ticket...")
cur.execute("""
    DELETE FROM ir_ui_view 
    WHERE model = 'helpdesk.ticket'
""")
print(f"   ✓ {cur.rowcount} vistas eliminadas")

# 2. Eliminar todas las acciones
print("\n2. Eliminando acciones...")
cur.execute("""
    DELETE FROM ir_act_window 
    WHERE res_model = 'helpdesk.ticket'
""")
print(f"   ✓ {cur.rowcount} acciones eliminadas")

# 3. Eliminar TODOS los datos del módulo
print("\n3. Eliminando datos del módulo...")
cur.execute("""
    DELETE FROM ir_model_data 
    WHERE module = 'helpdesk_community'
""")
print(f"   ✓ {cur.rowcount} registros eliminados")

# 4. Marcar módulo como no instalado
print("\n4. Marcando módulo como no instalado...")
cur.execute("""
    UPDATE ir_module_module 
    SET state = 'uninstalled' 
    WHERE name = 'helpdesk_community'
""")
print(f"   ✓ Módulo marcado como no instalado")

conn.commit()
print("\n=== LIMPIEZA COMPLETADA ===")
print("\nCierra COMPLETAMENTE tu navegador y vuelve a abrirlo")
print("Luego instala el módulo nuevamente")

cur.close()
conn.close()
