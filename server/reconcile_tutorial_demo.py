
import logging
from odoo import fields

def create_clean_demo():
    env = self.env
    print("\n\n" + "="*80)
    print("CREATING CLEAN RECONCILIATION DEMO CASE")
    print("="*80)

    # 1. Get or Create Customer
    customer = env['res.partner'].search([('name', '=', 'Demo Tutorial')], limit=1)
    if not customer:
        customer = env['res.partner'].create({'name': 'Demo Tutorial', 'is_company': True})
    
    # 2. Get Bank Journal and Doc Type
    journal = env['account.journal'].search([('type', '=', 'bank')], limit=1)
    factura_doc = env['l10n_latam.document.type'].search([('name', '=', 'Factura')], limit=1)

    # 3. Create a NEW Customer Invoice (S/ 350.00)
    invoice_vals = {
        'move_type': 'out_invoice',
        'partner_id': customer.id,
        'invoice_date': fields.Date.today(),
        'invoice_line_ids': [(0, 0, {
            'name': 'Tutorial de Conciliación',
            'quantity': 1,
            'price_unit': 350.0,
            'tax_ids': [], 
        })]
    }
    if factura_doc:
        invoice_vals['l10n_latam_document_type_id'] = factura_doc.id
        invoice_vals['l10n_latam_document_number'] = 'F001-888888'

    invoice = env['account.move'].create(invoice_vals)
    invoice.action_post()
    print(f" -> Invoice Created: {invoice.name} | Amount: {invoice.amount_total}")

    # 4. Create a matching Bank Statement Line in BCP
    st_line = env['account.bank.statement.line'].create({
        'journal_id': journal.id,
        'date': fields.Date.today(),
        'payment_ref': f"DEPOSITO TUTORIAL: {invoice.name}",
        'amount': 350.0,
    })
    print(f" -> Bank line created: {st_line.payment_ref} | Amount: {st_line.amount}")

    print("="*80)
    print("DEMO READY. User can now match ID {} with Invoice {}".format(st_line.id, invoice.name))
    print("="*80)
    env.cr.commit()

create_clean_demo()
