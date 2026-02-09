import xmlrpc.client

# Configuración de Odoo
url = 'http://localhost:8069'
db = 'odoo_19_upgrade'
username = 'admin'
password = 'admin'

common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
uid = common.authenticate(db, username, password, {})
models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

def check_reconciliation_data():
    print(f"--- Buscando Facturas de Cliente (out_invoice) en DB: {db} ---")
    invoices = models.execute_kw(db, uid, password, 'account.move', 'search_read', [
        [('move_type', '=', 'out_invoice'), ('state', '=', 'posted')]
    ], {'fields': ['name', 'partner_id', 'amount_total', 'amount_residual', 'payment_state', 'date'], 'limit': 10})
    
    if not invoices:
        print("No se encontraron facturas publicadas.")
    for inv in invoices:
        print(f"Factura: {inv['name']} | Cliente: {inv['partner_id'][1]} | Total: {inv['amount_total']} | Pendiente: {inv['amount_residual']} | Estado: {inv['payment_state']} | Fecha: {inv['date']}")

    print("\n--- Buscando Lineas de Banco pendientes ---")
    st_lines = models.execute_kw(db, uid, password, 'account.bank.statement.line', 'search_read', [
        [('is_reconciled', '=', False)]
    ], {'fields': ['date', 'payment_ref', 'amount', 'partner_id'], 'limit': 10})
    
    if not st_lines:
        print("No se encontraron líneas de banco pendientes.")
    for line in st_lines:
        print(f"Linea: {line['date']} | Ref: {line['payment_ref']} | Monto: {line['amount']} | Cliente: {line['partner_id'][1] if line['partner_id'] else 'N/A'}")

if __name__ == "__main__":
    check_reconciliation_data()
