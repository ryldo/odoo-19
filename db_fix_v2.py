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
    
    # Obtener todas las columnas de res_company
    cur.execute("SELECT column_name FROM information_schema.columns WHERE table_name = 'res_company';")
    columns = [r[0] for r in cur.fetchall()]
    
    print(f"Total columnas en res_company: {len(columns)}")
    
    # Buscar campos NULL que podrían ser requeridos
    # Especialmente los que terminan en _id o son de tipo selection/boolean que Odoo 19 espera
    suspicious_substrings = ['method', 'type', 'mode', 'computation', 'include', 'last_day', 'last_month']
    
    for col in columns:
        if any(sub in col for sub in suspicious_substrings):
            cur.execute(f"SELECT COUNT(*) FROM res_company WHERE {col} IS NULL;")
            count = cur.fetchone()[0]
            if count > 0:
                print(f"ALERTA: Columna '{col}' tiene {count} valores NULL.")
                # Intentar poner un default seguro si sabemos qué es
                if 'fiscalyear_last_day' in col:
                    cur.execute(f"UPDATE res_company SET {col} = 31 WHERE {col} IS NULL;")
                elif 'fiscalyear_last_month' in col:
                    cur.execute(f"UPDATE res_company SET {col} = '12' WHERE {col} IS NULL;")
                elif 'account_price_include' in col:
                    cur.execute(f"UPDATE res_company SET {col} = 'tax_excluded' WHERE {col} IS NULL;")
                elif 'method' in col and 'deferred' in col:
                    val = 'day' if 'computation' in col else 'on_validation'
                    cur.execute(f"UPDATE res_company SET {col} = '{val}' WHERE {col} IS NULL;")
    
    conn.commit()
    cur.close()
    conn.close()
    print("\nCheck finalizado.")

except Exception as e:
    print(f"Error: {e}")
