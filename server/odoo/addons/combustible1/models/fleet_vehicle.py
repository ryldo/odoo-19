from odoo import models, fields, api

class FleetVehicle(models.Model):
    _inherit = 'fleet.vehicle'

    measurement_type = fields.Selection([
        ('hours', 'Por Horas (Horómetro)'),
        ('km', 'Por Kilómetros (Odómetro)')
    ], string='Tipo de Medición', default='km', required=True, 
    help="Define si el vehículo se mide por horas de uso o distancia recorrida.")

    consumption_rate_hours = fields.Float(
        string='Consumo Teórico (Gal/Hora)', 
        help="Galones consumidos por hora de trabajo (Estimado)."
    )
    
    consumption_rate_km = fields.Float(
        string='Consumo Teórico (Gal/100km)', 
        help="Galones consumidos cada 100 kilómetros (Estimado)."
    )

    current_hourmeter = fields.Float(
        string='Horómetro Actual',
        default=0.0,
        readonly=True,
        help="Último valor registrado del horómetro."
    )

    current_fuel_level = fields.Float(
        string='Nivel de Tanque Actual (Gal)',
        default=0.0,
        readonly=True,
        help="Combustible remanente reportado en el último cierre."
    )
