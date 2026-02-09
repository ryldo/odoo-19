import odoo
from odoo import api, SUPERUSER_ID

# Configuración
db_name = 'odoo_19_upgrade'
registry = odoo.registry(db_name)

with registry.cursor() as cr:
    env = api.Environment(cr, SUPERUSER_ID, {})
    
    print("\n--- FACTURAS PENDIENTES (out_invoice, posted) ---")
    invoices = env['account.move'].search([
        ('move_type', '=', 'out_invoice'),
        ('state', '=', 'posted'),
        ('payment_state', 'in', ['not_paid', 'partial'])
    ])
    if not invoices:
        print("No se encontraron facturas pendientes.")
    for inv in invoices:
        print(f"ID: {inv.id} | Name: {inv.name} | Partner: {inv.partner_id.name} | Amount: {inv.amount_total} | Residual: {inv.amount_residual} | State: {inv.payment_state}")

    print("\n--- LINEAS DE BANCO PENDIENTES ---")
    st_lines = env['account.bank.statement.line'].search([
        ('is_reconciled', '=', False)
    ])
    if not st_lines:
         print("No se encontraron líneas de banco pendientes.")
    for line in st_lines:
        print(f"ID: {line.id} | Date: {line.date} | Ref: {line.payment_ref} | Amount: {line.amount}")

    print("\n--- BUSCANDO POSIBLES ERRORES DE FILTRO ---")
    # Verificar si hay facturas de hoy que no estén en los estados esperados
    all_today = env['account.move'].search([('move_type', '=', 'out_invoice'), ('create_date', '>=', odoo.fields.Datetime.now().replace(hour=0, minute=0, second=0))])
    print(f"Total facturas creadas hoy: {len(all_today)}")
    for inv in all_today:
        print(f"ID: {inv.id} | Name: {inv.name} | State: {inv.state} | Payment State: {inv.payment_state}")
