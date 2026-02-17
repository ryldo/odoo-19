import psycopg2

try:
    conn = psycopg2.connect(
        dbname="upgrade",
        user="openpg",
        password="openpgpwd",
        host="localhost",
        port="5432"
    )
    cur = conn.cursor()
    
    # Obtener todas las columnas y sus tipos
    cur.execute("""
        SELECT column_name, data_type 
        FROM information_schema.columns 
        WHERE table_name = 'res_company' 
        AND is_nullable = 'YES';
    """)
    columns = cur.fetchall()
    
    for col, dtype in columns:
        cur.execute(f"SELECT COUNT(*) FROM res_company WHERE \"{col}\" IS NULL;")
        count = cur.fetchone()[0]
        if count > 0:
            # Solo mostrar campos que parecen ser de configuración (no técnicos como create_uid)
            if not col.endswith('_uid') and not col.endswith('_id') or col == 'currency_id':
                # Si es un Many2one (_id), solo nos interesa si es algo crítico como currency o country
                # Pero la mayoría de campos de config son Selection o Booleans (que en DB pueden ser NULL si no tienen default)
                print(f"Campo: {col} ({dtype}) tiene {count} nulos")

    conn.close()
except Exception as e:
    print(f"Error: {e}")
