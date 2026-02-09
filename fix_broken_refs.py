import psycopg2

# Conexión Directa a la BD
try:
    conn = psycopg2.connect(
        host="localhost", 
        port=5432, 
        database="UPGRADE", 
        user="openpg", 
        password="openpgpwd"
    )
    cur = conn.cursor()

    print("=== LIMPIANDO REFERENCIAS ROTAS EN IR_MODEL_DATA ===")

    # 1. Eliminar referencias a modelos 'helpdesk.%' dentro del módulo 'support_tickets'
    # Esto soluciona el KeyError: 'helpdesk.stage' durante el upgrade
    cur.execute("""
        DELETE FROM ir_model_data 
        WHERE module = 'support_tickets' 
        AND model LIKE 'helpdesk.%';
    """)
    rows_deleted = cur.rowcount
    print(f"✓ Referencias eliminadas de support_tickets (helpdesk.*): {rows_deleted}")

    # 2. Eliminar referencias del módulo antiguo 'helpdesk_community' si quedaran
    cur.execute("""
        DELETE FROM ir_model_data 
        WHERE module = 'helpdesk_community';
    """)
    print(f"✓ Referencias eliminadas de helpdesk_community: {cur.rowcount}")

    conn.commit()
    print("\n=== LIMPIEZA COMPLETADA CON ÉXITO ===")
    
    cur.close()
    conn.close()

except Exception as e:
    print(f"Error: {e}")
