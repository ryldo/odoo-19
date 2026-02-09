from odoo import models, fields, api

class PosOrder(models.Model):
    _inherit = 'pos.order'

    def _process_order(self, order, draft, existing_order):
        res = super(PosOrder, self)._process_order(order, draft, existing_order)
        # El res es el ID del pedido creado/procesado
        if res:
            order_obj = self.browse(res)
            for line in order_obj.lines:
                if line.product_id:
                    line.product_id.product_tmpl_id.last_sale_date = fields.Date.today()
        return res
