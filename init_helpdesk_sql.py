import psycopg2
from datetime import datetime

# Conexión Directa a la BD
conn = psycopg2.connect(
    host="localhost", 
    port=5432, 
    database="UPGRADE", 
    user="openpg", 
    password="openpgpwd"
)
cur = conn.cursor()

print("=== INICIALIZANDO DATOS DE HELPDESK (SQL DIRECTO) ===\n")

# 1. Crear usuario Admin (ID 2) si no está en helpdesk_team (Solo para referencia)
# No necesitamos hacer nada aquí, solo usaremos ID 2 para assigned_to

# 2. Insertar Equipo 'Soporte al Cliente'
cur.execute("SELECT id FROM helpdesk_team WHERE name = 'Soporte al Cliente'")
if not cur.fetchone():
    print("Creando equipo 'Soporte al Cliente'...")
    cur.execute("""
        INSERT INTO helpdesk_team (name, sequence, active, create_uid, create_date, write_uid, write_date)
        VALUES ('Soporte al Cliente', 1, true, 2, NOW(), 2, NOW())
    """)
    conn.commit()
    print("✓ Equipo creado.")
else:
    print("✓ Equipo 'Soporte al Cliente' ya existe.")

# 3. Insertar Etapas
stages = [
    (1, 'Nuevo', True, False, 10),
    (2, 'En Proceso', False, False, 20),
    (3, 'Resuelto', False, True, 90),
    (4, 'Cancelado', False, True, 100)
]

for s_id, name, is_new, is_close, seq in stages:
    cur.execute("SELECT id FROM helpdesk_stage WHERE name = %s", (name,))
    if not cur.fetchone():
        print(f"Creando etapa '{name}'...")
        cur.execute("""
            INSERT INTO helpdesk_stage (name, is_new, is_close, sequence, create_uid, create_date, write_uid, write_date)
            VALUES (%s, %s, %s, %s, 2, NOW(), 2, NOW())
        """, (name, is_new, is_close, seq))
        conn.commit()
        print(f"✓ Etapa '{name}' creada.")
    else:
        print(f"✓ Etapa '{name}' ya existe.")

print("\n=== DATOS INICIALIZADOS CORRECTAMENTE ===")
cur.close()
conn.close()
