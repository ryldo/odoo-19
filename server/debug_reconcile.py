import odoo
import os

# Configuración de Odoo
common = odoo.xmlrpc.client.ServerProxy('http://localhost:8069/xmlrpc/2/common')
uid = common.authenticate('odoo_19_upgrade', 'admin', 'admin', {})
models = odoo.xmlrpc.client.ServerProxy('http://localhost:8069/xmlrpc/2/object')

def check_reconciliation_data():
    print("--- Buscando Facturas de Cliente (out_invoice) en estado 'Posted' y con saldo ---")
    invoices = models.execute_kw('odoo_19_upgrade', uid, 'admin', 'account.move', 'search_read', [
        [('move_type', '=', 'out_invoice'), ('state', '=', 'posted'), ('payment_state', 'in', ['not_paid', 'partial'])]
    ], {'fields': ['name', 'partner_id', 'amount_total', 'amount_residual', 'payment_state', 'l10n_latam_document_number']})
    
    for inv in invoices:
        print(f"Factura: {inv['name']} | Cliente: {inv['partner_id'][1]} | Total: {inv['amount_total']} | Pendiente: {inv['amount_residual']} | Estado: {inv['payment_state']}")

    print("\n--- Buscando Líneas de Extracto Bancario pendientes de conciliar ---")
    st_lines = models.execute_kw('odoo_19_upgrade', uid, 'admin', 'account.bank.statement.line', 'search_read', [
        [('is_reconciled', '=', False)]
    ], {'fields': ['date', 'payment_ref', 'amount', 'partner_id']})
    
    for line in st_lines:
        print(f"Línea: {line['date']} | Ref: {line['payment_ref']} | Monto: {line['amount']} | Cliente: {line['partner_id'][1] if line['partner_id'] else 'N/A'}")

if __name__ == "__main__":
    check_reconciliation_data()
