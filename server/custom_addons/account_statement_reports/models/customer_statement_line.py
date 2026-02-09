from odoo import models, fields


class CustomerStatementLine(models.Model):
    _name = "customer.statement.line"
    _description = "Customer Statement Line"
    _order = "date, id"

    statement_id = fields.Many2one(
        "customer.statement",
        ondelete="cascade",
        required=True,
    )

    date = fields.Date()
    move = fields.Char()
    reference = fields.Char()
    due_date = fields.Date()

    debit = fields.Float()
    credit = fields.Float()
    balance = fields.Float()
    # more fields
    document_type = fields.Char()
    invoice_serie = fields.Char()
    invoice_number = fields.Char()
    partner_document_type = fields.Char()
    partner_document_number = fields.Char()
    partner_name = fields.Char()
    # amounts
    amount_base = fields.Float()
    amount_exportation = fields.Float()
    amount_igv = fields.Float()
    amount_exonerated = fields.Float()
    amount_unaffected = fields.Float()
    amount_isc = fields.Float()
    amount_icbper = fields.Float()
    amount_others = fields.Float()
    amount_total = fields.Float()
    currency_rate = fields.Float()
    currency_name = fields.Char()
    # reversal
    reversed_type = fields.Char()
    reversed_date = fields.Date()
    reversed_serie = fields.Char()
    reversed_number = fields.Char()
    # Other
    usd_equivalent = fields.Float()
    pay_condition = fields.Char()
    account_base = fields.Char()
    account_icbper = fields.Char()
    account_others = fields.Char()
    account_total = fields.Char()
    igv_percent = fields.Float()
    glosa = fields.Char()
    