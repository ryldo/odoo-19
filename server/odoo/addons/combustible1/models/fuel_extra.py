from odoo import models, fields, api
from odoo.exceptions import UserError

class FuelExtra(models.Model):
    _name = 'fuel.extra'
    _description = 'Entidad Extra (Persona o Maquina)'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Nombre / Descripción', required=True, tracking=True)
    identifier = fields.Char(string='Identificador / Placa', required=True, tracking=True)
    activity = fields.Char(string='Actividad', required=True, tracking=True)
    fuel_type_id = fields.Many2one('product.product', string='Combustible', 
                                    help="Producto de inventario (ej. Diesel o Gasolina).", required=True)
    active = fields.Boolean(default=True)

    def name_get(self):
        result = []
        for record in self:
            name = f"[{record.identifier}] {record.name}"
            result.append((record.id, name))
        return result

class FuelExtraLog(models.Model):
    _name = 'fuel.extra.log'
    _description = 'Abastecimiento de Extras'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'date desc, id desc'

    name = fields.Char(string='Folio', required=True, copy=False, readonly=True, default='Nuevo')
    date = fields.Date(string='Fecha', default=fields.Date.context_today, required=True, tracking=True)
    
    # Campos de la imagen enviada por el usuario
    employee_id = fields.Many2one('hr.employee', string='Operador', required=True, tracking=True)
    extra_id = fields.Many2one('fuel.extra', string='Extra (Entidad)', required=True, tracking=True)
    
    # Campo para la cantidad de galones y tipo de producto
    fuel_type_id = fields.Many2one('product.product', string='Combustible', 
                                    help="Producto de inventario (ej. Diesel o Gasolina).",
                                    required=True, tracking=True)
    qty_delivered = fields.Float(string='Abastecimiento (GL)', required=True, tracking=True)
    
    # Ubicación para el descuento de stock
    location_id = fields.Many2one('stock.location', string='Almacén de Origen', required=True, 
                                   domain=[('usage', '=', 'internal')], tracking=True,
                                   default=lambda self: self.env['stock.location'].search([('complete_name', 'ilike', 'WH/Existencias')], limit=1) or self.env['stock.location'].search([('barcode', '=', 'WH-STOCK')], limit=1))
    
    state = fields.Selection([
        ('draft', 'Borrador'),
        ('done', 'Entregado')
    ], string='Estado', default='draft', tracking=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'Nuevo') == 'Nuevo':
                vals['name'] = self.env['ir.sequence'].next_by_code('fuel.extra.log') or 'EXTRA/' + fields.Date.today().strftime('%Y/%m/%d')
        return super(FuelExtraLog, self).create(vals_list)

    @api.onchange('extra_id')
    def _onchange_extra_id(self):
        if self.extra_id:
            self.fuel_type_id = self.extra_id.fuel_type_id

    def action_confirm_delivery(self):
        """ Confirma la entrega y descuenta del stock """
        for record in self:
            if record.qty_delivered <= 0:
                raise UserError("La cantidad de abastecimiento debe ser mayor a cero.")
            
            # Crear el movimiento de salida (Scrap) usando el producto seleccionado en el vale
            scrap_vals = {
                'product_id': record.fuel_type_id.id,
                'scrap_qty': record.qty_delivered,
                'location_id': record.location_id.id,
                'product_uom_id': record.fuel_type_id.uom_id.id,
                'origin': f"ABAST. EXTRA: {record.extra_id.identifier} - {record.name}",
            }
            
            try:
                scrap = self.env['stock.scrap'].sudo().create(scrap_vals)
                scrap.action_validate()
            except Exception as e:
                raise UserError(f"Error al descontar stock: {str(e)}")
            
            record.state = 'done'
