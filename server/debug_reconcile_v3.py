import xmlrpc.client

# Configuración de Odoo
url = 'http://localhost:8069'
db = 'odoo_19_upgrade'
username = 'admin'
password = 'admin'

def check_reconciliation_data():
    try:
        common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
        uid = common.authenticate(db, username, password, {})
        models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

        print(f"--- Facturas Publicadas Pendientes (out_invoice) ---")
        invoices = models.execute_kw(db, uid, password, 'account.move', 'search_read', [
            [('move_type', '=', 'out_invoice'), ('state', '=', 'posted'), ('payment_state', 'in', ['not_paid', 'partial'])]
        ], {'fields': ['name', 'partner_id', 'amount_total', 'amount_residual', 'date']})
        
        if not invoices: print("No hay facturas pendientes de pago.")
        for inv in invoices:
            print(f"FACTURA: {inv['name']} | CLIENTE: {inv['partner_id'][1]} | TOTAL: {inv['amount_total']} | PENDIENTE: {inv['amount_residual']}")

        print("\n--- Lineas de Banco Pendientes ---")
        st_lines = models.execute_kw(db, uid, password, 'account.bank.statement.line', 'search_read', [
            [('is_reconciled', '=', False)]
        ], {'fields': ['payment_ref', 'amount', 'date', 'partner_id']})
        
        if not st_lines: print("No hay líneas de banco por conciliar.")
        for line in st_lines:
            print(f"BANCO: {line['date']} | REF: {line['payment_ref']} | MONTO: {line['amount']} | SOCIO: {line['partner_id'][1] if line['partner_id'] else 'NUEVO'}")

    except Exception as e:
        print(f"ERROR: {e}")

if __name__ == "__main__":
    check_reconciliation_data()
