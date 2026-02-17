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
    
    # Lista de campos críticos que Odoo suele marcar como requeridos pero que en la BD pueden estar NULL tras migración
    fixes = [
        ("po_lock", "'edit'"),
        ("po_double_validation", "'one_step'"),
        ("account_price_include", "'tax_excluded'"),
        ("quick_edit_mode", "'out_and_in_invoices'"),
        ("fiscalyear_last_day", "31"),
        ("fiscalyear_last_month", "'12'"),
        ("tax_calculation_rounding_method", "'round_globally'"),
        ("generate_deferred_expense_entries_method", "'on_validation'"),
        ("deferred_expense_amount_computation_method", "'day'"),
        ("generate_deferred_revenue_entries_method", "'on_validation'"),
        ("deferred_revenue_amount_computation_method", "'day'")
    ]
    
    for field, default_val in fixes:
        # Verificar si la columna existe antes de intentar el update
        cur.execute("SELECT 1 FROM information_schema.columns WHERE table_name = 'res_company' AND column_name = %s", (field,))
        if cur.fetchone():
            cur.execute(f"UPDATE res_company SET \"{field}\" = {default_val} WHERE \"{field}\" IS NULL;")
            print(f"Campo '{field}' actualizado con valor por defecto {default_val} donde era NULL.")

    conn.commit()
    cur.close()
    conn.close()
    print("\nReparación de BD finalizada. Por favor, intenta guardar los ajustes nuevamente.")

except Exception as e:
    print(f"Error: {e}")
