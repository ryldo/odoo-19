from odoo import models, fields, api
from datetime import date

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    last_sale_date = fields.Date(string='Fecha de Última Venta', readonly=True, copy=False)
    days_since_last_sale = fields.Integer(string='Días sin Vender', compute='_compute_days_since_last_sale', store=False)

    def _compute_days_since_last_sale(self):
        today = date.today()
        for record in self:
            if record.last_sale_date:
                delta = today - record.last_sale_date
                record.days_since_last_sale = delta.days
            else:
                record.days_since_last_sale = 0
