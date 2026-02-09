from odoo import models, fields

class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    l10n_latam_document_type_id = fields.Many2one(
        'l10n_latam.document.type', 
        string='Tipo de Documento Proveedor',
        domain=[('country_id.code', '=', 'PE')]
    )
    l10n_latam_document_number = fields.Char(string='Nro. Comprobante Proveedor')
