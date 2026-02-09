from odoo import models, fields, api
from odoo.exceptions import UserError

class CombustibleVehicle(models.Model):
    _name = 'combustible.vehicle'
    _description = 'Vehículo'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'name asc'

    # --- Información General ---
    license_plate = fields.Char(string='Placa', required=True, tracking=True)
    name = fields.Char(string='Nombre', required=True, tracking=True)
    serial_number = fields.Char(string='Serie (Opcional)')
    brand = fields.Char(string='Marca (Opcional)')
    owner = fields.Char(string='Propietario (Opcional)')
    transit_type = fields.Selection([
        ('urbano', 'Urbano'),
        ('carretera', 'Carretera'),
        ('mixto', 'Mixto'),
        ('campo', 'Campo/Mina')
    ], string='Tipo de Tránsito', tracking=True)

    # --- Especificaciones Técnicas ---
    fuel_type_id = fields.Many2one('product.product', string='Combustible', help="Producto de inventario (ej. Diesel).")
    fuel_location_id = fields.Many2one('stock.location', string='Tanque/Almacén de Origen', domain=[('usage', '=', 'internal')], help="De aquí se descontará el stock al abastecer.",
                                       default=lambda self: self.env['stock.location'].search([('complete_name', 'ilike', 'WH/Existencias')], limit=1) or self.env['stock.location'].search([('barcode', '=', 'WH-STOCK')], limit=1))
    tank_capacity = fields.Float(string='Capacidad Tanque (GL)')
    consumption_rate = fields.Float(string='Factor Consumo (Gal/Hora o Gal/100km)', help="Ejemplo: 2.5 galones por cada hora.")
    min_alert = fields.Float(string='Alerta Mínimo')

    # --- Estado Inicial y Actual ---
    measurement_type = fields.Selection([
        ('hours', 'Horas (Horómetro)'),
        ('km', 'Kilómetros (Odómetro)')
    ], string='Tipo de Medición', default='hours', required=True)

    initial_reading = fields.Float(string='Lectura Inicial')
    
    current_reading = fields.Float(string='Lectura Actual', tracking=True)
    current_fuel = fields.Float(string='Combustible Actual (Gal)', tracking=True)
    fuel_percentage = fields.Float(string='Porcentaje de Combustible', compute='_compute_fuel_percentage')

    @api.depends('current_fuel', 'tank_capacity')
    def _compute_fuel_percentage(self):
        for record in self:
            if record.tank_capacity > 0:
                record.fuel_percentage = (record.current_fuel / record.tank_capacity) * 100
            else:
                record.fuel_percentage = 0

    @api.constrains('measurement_type')
    def _check_active_logs_on_change(self):
        for record in self:
            # Buscamos si hay alguna jornada abierta (draft) para este vehículo
            active_logs = self.env['fuel.log'].search_count([
                ('vehicle_id', '=', record.id),
                ('state', '=', 'draft')
            ])
            if active_logs > 0:
                raise UserError(f"BLOQUEO DE SEGURIDAD:\n"
                                f"No puede cambiar el tipo de medición del vehículo '{record.name}' "
                                f"porque tiene jornadas abiertas en curso. Debe cerrar o cancelar la jornada primero.")

    @api.model
    def create(self, vals):
        if 'initial_reading' in vals and 'current_reading' not in vals:
            vals['current_reading'] = vals['initial_reading']
        return super(CombustibleVehicle, self).create(vals)
