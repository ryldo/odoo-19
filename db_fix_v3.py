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
    
    # 1. Corregir Booleanos NULL a False
    cur.execute("""
        SELECT column_name 
        FROM information_schema.columns 
        WHERE table_name = 'res_company' 
        AND data_type = 'boolean' AND is_nullable = 'YES';
    """)
    bool_cols = [r[0] for r in cur.fetchall()]
    for col in bool_cols:
        cur.execute(f"UPDATE res_company SET \"{col}\" = False WHERE \"{col}\" IS NULL;")
    
    # 2. Corregir el campo account_price_include (Odoo 19 insiste mucho en este)
    cur.execute("UPDATE res_company SET account_price_include = 'tax_excluded' WHERE account_price_include IS NULL;")
    
    # 3. Corregir campos de diferidos (account_accountant)
    cur.execute("""
        UPDATE res_company SET 
        generate_deferred_expense_entries_method = 'on_validation' 
        WHERE generate_deferred_expense_entries_method IS NULL AND EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name='res_company' AND column_name='generate_deferred_expense_entries_method');
    """)
    cur.execute("""
        UPDATE res_company SET 
        deferred_expense_amount_computation_method = 'day' 
        WHERE deferred_expense_amount_computation_method IS NULL AND EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name='res_company' AND column_name='deferred_expense_amount_computation_method');
    """)
    cur.execute("""
        UPDATE res_company SET 
        generate_deferred_revenue_entries_method = 'on_validation' 
        WHERE generate_deferred_revenue_entries_method IS NULL AND EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name='res_company' AND column_name='generate_deferred_revenue_entries_method');
    """)
    cur.execute("""
        UPDATE res_company SET 
        deferred_revenue_amount_computation_method = 'day' 
        WHERE deferred_revenue_amount_computation_method IS NULL AND EXISTS (SELECT 1 FROM information_schema.columns WHERE table_name='res_company' AND column_name='deferred_revenue_amount_computation_method');
    """)

    # 4. Corregir Quick Edit Mode
    cur.execute("UPDATE res_company SET quick_edit_mode = 'out_and_in_invoices' WHERE quick_edit_mode IS NULL;")

    conn.commit()
    cur.close()
    conn.close()
    print("Correcciones de base de datos aplicadas.")

except Exception as e:
    print(f"Error: {e}")
