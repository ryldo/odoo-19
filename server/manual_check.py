import xmlrpc.client

# Configuración
url = 'http://localhost:8069'
db = 'odoo_19_upgrade'
username = 'admin'
password = 'admin'

def run():
    try:
        common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
        uid = common.authenticate(db, username, password, {})
        models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

        print("\n--- FACTURAS PENDIENTES ---")
        invoices = models.execute_kw(db, uid, password, 'account.move', 'search_read', [
            [('move_type', '=', 'out_invoice'), ('state', '=', 'posted'), ('payment_state', 'in', ['not_paid', 'partial'])]
        ], {'fields': ['name', 'partner_id', 'amount_total', 'amount_residual', 'date']})
        
        for inv in (invoices or []):
            print(f"INV: {inv['name']} | Partner: {inv['partner_id'][1]} | Total: {inv['amount_total']} | Pendiente: {inv['amount_residual']}")
        if not invoices: print("No hay facturas pendientes.")

        print("\n--- LINEAS BANCO PENDIENTES ---")
        st_lines = models.execute_kw(db, uid, password, 'account.bank.statement.line', 'search_read', [
            [('is_reconciled', '=', False)]
        ], {'fields': ['payment_ref', 'amount', 'date', 'partner_id']})
        
        for line in (st_lines or []):
            print(f"BANK: {line['date']} | Ref: {line['payment_ref']} | Amount: {line['amount']} | Partner: {line['partner_id'][1] if line['partner_id'] else 'None'}")
        if not st_lines: print("No hay líneas de banco pendientes.")

    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    run()
