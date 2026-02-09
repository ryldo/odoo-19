from odoo import models, fields

class ProductBrand(models.Model):
    _name = 'product.brand'
    _description = 'Marca de Producto'
    _order = 'name'

    name = fields.Char(string='Nombre de la Marca', required=True)
    logo = fields.Image(string='Logo')
    active = fields.Boolean(default=True)

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    brand_id = fields.Many2one('product.brand', string='Marca', help="Seleccione la marca de este producto")
